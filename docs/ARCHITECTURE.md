# Architecture

This document is self-contained — it does not depend on `PROJECT_HANDOFF.md` (that file is a disposable per-session context dump the user maintains separately and may rewrite at any time; nothing here should assume it exists or is current). For the project's *why* (papers, novelty, dataset plan, timeline), see `docs/PROJECT_SPEC.md`.

## 1. Pipeline overview
Five stages, run per user question. During evaluation, run the pipeline **twice per question** — once with stage 4 skipped (baseline) and once with stage 4 active (treatment) — to produce the baseline-vs-pruned comparison that is the project's core experiment.

1. **Chunking** — split source documents into overlapping text chunks (~200–400 words each). Tools: LangChain text splitters (`langchain-text-splitters`) or custom Python.
2. **Embedding + Indexing** — convert chunks to vectors, store in a searchable index. Tools: `sentence-transformers` (`all-MiniLM-L6-v2`, 384-dim), FAISS (`faiss-cpu`).
3. **Retrieval** — given a question, retrieve top-N candidate chunks by similarity (FAISS similarity search, cosine via normalized vectors + inner-product index).
4. **Evidence Pruning (novel step, Paper A)** — score each of the N candidates by generator-utility, keep only high-utility chunks, prune the rest before they reach the generator. See §2 for the exact scoring method.
5. **Generation + Confidence Scoring (novel step, Paper B adapted)** — generate the answer from pruned evidence using a local quantized LLM; compute an uncertainty score (entropy + consistency) on the output; flag low-confidence answers using a threshold calibrated in advance. See §3.

**Baseline for comparison:** same pipeline but stage 4 is skipped — plain top-k retrieval passed straight to generation.

## 2. Evidence Pruning — Information Gain Pruning (IGP), compute-adapted
Paper A's original method scores generator-utility richly; the full version is too expensive to reproduce exactly on 4GB VRAM (would require running the generator on many passage subsets). This is the adapted, cheaper version — document it explicitly as an adaptation in the report, same as the Paper B proxy signal in §3.

**Method: single-chunk marginal confidence, via next-token entropy (revised 2026-09-16)**

For each question, after FAISS retrieves the top-N candidates (e.g. N=10):
1. **Baseline confidence** — with the prompt `"Question: {question}\nAnswer:"` (no context), run one forward pass (no generation) and take the model's predicted probability distribution over the very next token. Record `conf_none = -entropy(that distribution)` — negative Shannon entropy, so a more decisive (peaked) distribution scores higher.
2. **Per-chunk confidence** — for each of the N candidates individually, build the prompt `"Context: {chunk}\n\nQuestion: {question}\nAnswer:"`, run the same single forward pass, record `conf_chunk_i = -entropy(...)`.
3. **Information gain score:** `info_gain_i = conf_chunk_i - conf_none`. This is literally "how much more decisive does this one passage make the model about how it's about to start answering" — the spirit of Paper A's generator-utility framing, at single-passage, single-forward-pass granularity instead of full-subset search.
4. Rank candidates by `info_gain_i` descending; keep the top-K (e.g. K=3–4) or everything with positive gain; discard the rest.
5. Feed only the surviving chunks — concatenated — into the real final-answer generation (stage 5).

**Why next-token entropy and not a generated draft's average log-probability (original 2026-09-12 version, since replaced):** the original version of this method generated a short (~20 token) greedy draft answer per condition and averaged the per-token log-probability across it. Averaging over a *variable-length* generation structurally rewards short, generic completions over long, specific ones, independent of correctness — a short, fluent refusal like "I don't have enough information" hits a natural, high-probability stopping point fast, while correctly enumerating several specific, less-common phrases (e.g. a benefits list with terms like "Culture Ambassador Group") forces 20 tokens of harder, lower-probability predictions with no early out. On a real run, this caused IGP to prune away the single chunk actually relevant to a "list the benefits and perks" question, in favor of keeping chunks that let the model produce a confident non-answer. Scoring the entropy of a single next-token prediction instead removes the length confound entirely — it's blind to how long or jargon-heavy the eventual full answer will be, testing only whether the evidence gives the model a genuinely stronger pull toward a specific first word versus feeling directionless. Full incident and reasoning: `docs/CHANGELOG.md` 2026-09-16.

**Trade-off to be upfront about:** this narrows the signal to the *first* token only, rather than the whole draft answer — in principle a passage could nudge a confident first word and the model could still wander off-topic afterward. This is a deliberate trade of "richer but systematically biased" for "narrower but unbiased," reasonable given the single-forward-pass compute budget; a middle ground (e.g. scoring the first few tokens with length normalization) is a candidate refinement, not yet implemented.

**Implementation notes:**
- Each chunk's score is now one forward pass (`model(**inputs)`, no `generate()` call), not a 20-token generation loop — cheaper than the original version, so there's no VRAM-driven need to batch the N candidates together (unlike the original draft-generation version, which suggested batching for speed).
- Get the next-token distribution via `outputs.logits[0, -1, :]`, softmax, then Shannon entropy `-(probs * log(probs)).sum()`.
- Cost estimate on a 4-bit 1.5B model: N≈10 single forward passes per question is faster than the original ~20-token-generation version — comfortably tractable across a 250–350-question eval set.

## 3. Confidence / Hallucination Signal
Cost-adapted substitute for Paper B's full attention-divergence probe (see `docs/PROJECT_SPEC.md` §3, Paper B implementation note, for why).

**Revised 2026-10-12 — read this first.** The score is now `confidence = 0.7 * normalized(answer-start entropy) + 0.3 * consistency`, flagged Not Confident when below 0.85, with `normalized(H) = clamp(1 - H / (2 * 3.3))`. Component (a) below is no longer the entropy in the score. It has been replaced by the **answer-start entropy** (`generator.answer_start_entropy()`): one forward pass on the kept evidence and the question (the pruner's bare `Context: ... Question: ... Answer:` wording), entropy of the prediction for the first answer token, on raw logits. This is the measurement §2 makes per chunk, applied to the whole kept context.

- **Why it changed.** On the four-article news evaluation, mean token entropy over the generated answer fell under pruning and barely tracked correctness. It is measured after the 0.3 sampling temperature has pushed most tokens to zero entropy (83% of recorded values were exactly zero) and is averaged over about 100 tokens of mostly boilerplate.
- **What the new score does.** It rises slightly under pruning (0.781 to 0.788 on the news set, t = +1.8, higher on 58% of questions; 0.763 to 0.774 on the synthetic set) and tracks correctness a little better (AUC 0.61 against 0.57). On the synthetic set it separates answerable from unanswerable questions with AUC 0.92.
- **What it does not do.** It is not a reliable detector: at the calibrated threshold it flags more than half of the correct answers. Its weight and prompt wording were tuned on the news evaluation set and are not independently validated, and it is partly built in that pruning raises it, since pruning selects chunks by the same quantity.
- **The scale (3.3)** only sets how the numbers read. It is twice the median answer-start entropy of incorrect answers, which puts typical scores near 0.8.
- The CLI and Streamlit app label this reading simply "Predictive Token Entropy" / "Entropy".
- **The flag compares the unrounded score with the threshold** (`score < 0.85`). The page shows two decimals, so a score of 0.8475 appears as "0.85 / 0.85, Not confident". Comparing at two decimals (`round(score, 2) < 0.85`) was tried on 2026-10-13 at the user's request and reverted the same day, also at the user's request, because the bar on the page then stopped short of the threshold mark under a Confident label. It would have changed the flag for 8 of the 576 saved runs and moved the reported test-split flag rates from 67% and 59% to 66% and 58%. Nothing reported was ever computed with it.

Full numbers and caveats: `docs/CHANGELOG.md` 2026-10-12, `backend/eval_onset_results.md` §3, `backend/eval_synthetic_check_results.md`. The rest of this section describes the original design and the calibration procedure, which still applies.

**Signal composition (original design)** — two components:
- **(a) Token-level predictive entropy** — mean entropy (or negative mean log-prob) over the generated answer's tokens, from the same `generate()` call used to produce the final answer.
- **(b) Two-sample low-temperature consistency** — generate the answer *twice* at a low (non-zero) temperature; embed both with `sentence-transformers` and compute cosine similarity. Disagreement between the two samples, even at low temperature, signals model uncertainty (this is the specific, deliberate use of temperature noted in `docs/PROJECT_SPEC.md` §9).

Combine into a single confidence score, e.g. a weighted average of the two normalized components: `confidence = 0.5 * normalized(mean_token_logprob) + 0.5 * cosine_similarity(answer_1, answer_2)`. Exact weighting is a tuning decision to make once real numbers are in hand — don't over-commit to 0.5/0.5 without checking calibration.

**Threshold calibration — must be principled, not post-hoc:**
1. Reserve ~15–20% of the eval set as a **calibration split**, held out from the final baseline-vs-pruned comparison.
2. Run the **baseline (unpruned)** pipeline on the calibration split; for each question, record `(confidence_score, correct/incorrect)` using known ground-truth answers.
3. Pick the threshold using only this calibration data — e.g. via ROC curve, maximizing Youden's J statistic (sensitivity + specificity − 1), or by fixing a target false-flag rate (e.g. "flag no more than 10% of correct answers") and reading the threshold off the curve.
4. **Freeze the threshold.** Apply it unchanged to both baseline and pruned runs on the remaining eval set. Never re-tune after seeing pruned-condition results — that would invalidate the flag-rate comparison as a causal claim.
5. Report calibration quality alongside the main result: a reliability diagram (binned confidence vs. actual accuracy) and Expected Calibration Error (ECE) on the calibration split, so the signal's correctness-correlation is demonstrated, not assumed.

## 4. Development environment

### 4.1 What happened, and why WSL2
The native Windows Python environment was abandoned after a hard crash. Full incident record is in `docs/CHANGELOG.md` (2026-08-05 entry); summary:
- `torch`+CUDA installed and worked fine in isolation on Windows.
- But the combination `faiss` + `torch` + `transformers` + `pandas`/`scikit-learn` + `datasets` — all imported together, which the real pipeline requires simultaneously (FAISS retrieval + HuggingFace generation + `sklearn`/`datasets` for eval) — caused a hard access violation (`0xC0000005`) on import.
- Bisected via isolated import tests to rule out: numpy version (tried 2.4.6, 2.2.6, 1.26.4 — all crashed identically), `KMP_DUPLICATE_LIB_OK` (OpenMP DLL collision workaround — no effect), pyarrow version pinning (17.0.0 vs 24.0.0 — both crashed in the full combination, though pyarrow 17 alone was fine, and pyarrow 24 alone was fine — only the full multi-library combination triggered it).
- Concluded: DLL/ABI conflict among independently-built Windows pip wheels for this specific package combination. Not user error, not fixable by pinning versions within pip/Windows.
- **Decision: moved primary development environment to WSL2 Ubuntu.** Confirmed the exact previously-crashing import combination (`faiss` + `torch` + `transformers` + `sklearn` + `pandas` + `datasets` + `sentence_transformers`) imports cleanly on Linux with the same package versions.

### 4.2 Current environment setup
- **OS layer:** WSL2, distro Ubuntu 26.04 LTS, running on the same physical laptop (Windows host: ASUS TUF Gaming A15).
- **GPU passthrough:** confirmed working — `nvidia-smi` run inside WSL sees the RTX 3050 Ti with the full 4GB VRAM. No separate Linux NVIDIA driver install needed; WSL uses the Windows host driver (572.83, CUDA 12.8) via passthrough.
- **Python version:** 3.11.15, installed via `uv` (Astral's Python/package manager), **not** the distro-default Python. Ubuntu 26.04 ships Python 3.14 by default, which has no PyTorch wheels yet (too new as of this project's timeline) — 3.11 was chosen for broad ML-package wheel compatibility, matching what would have been used on Windows.
- **`uv` install:** installed to `~/.local/bin` via the official installer script (`curl -LsSf https://astral.sh/uv/install.sh | sh`), no `sudo` required.
- **Venv location:** `~/fyp-venvs/rag-project` — **inside WSL's native Linux filesystem**, deliberately *not* under `/mnt/c/...` (the Windows-drive mount). `python -m venv` / `ensurepip` failed silently/with errors when attempted directly on the `/mnt/c/...` path — `drvfs` (the Windows-mount filesystem driver) doesn't reliably support the symlinks/permissions Python's venv tooling needs. This is a known WSL gotcha, not specific to this project.
- **Project files location:** unchanged — still live in the Windows-side folder `C:\Varun\Projects\Final Year Project`, accessed from WSL via `/mnt/c/Varun/Projects/Final Year Project`. Only the venv itself had to move to native Linux storage; the code/data/docs did not.
- **`uv`-created venvs do not bundle `pip`** — use `uv pip install --python ~/fyp-venvs/rag-project/bin/python <packages>` instead of activating + `pip install`, or activate the venv (`source ~/fyp-venvs/rag-project/bin/activate`) and still use `uv pip install` for speed (much faster dependency resolution than stock pip).

### 4.3 Day-to-day activation
```bash
# From the Ubuntu app (Start menu):
cd "/mnt/c/Varun/Projects/Final Year Project"
source ~/fyp-venvs/rag-project/bin/activate
python src/whatever_script.py
```

### 4.4 Package installation record
Full frozen list lives in `requirements.txt` at the repo root (generated via `uv pip freeze` against the WSL venv). Notable pinned/observed versions as of the initial install (2026-08-05): `torch==2.5.1+cu121`, `numpy==2.4.6`, `pyarrow==24.0.0`, `transformers==5.14.1`, `datasets==5.0.1`, `sentence-transformers==5.6.1`, `bitsandbytes==0.50.0`, `faiss-cpu==1.15.0`, `streamlit==1.61.1`. These versions are known-good together *on Linux* — if reinstalling from scratch, prefer restoring from `requirements.txt` over re-resolving with a package manager, since the whole point of the WSL migration was pinning down a working combination.

## 5. Tech stack summary
| Category | Choice |
|---|---|
| Language | Python 3.11 |
| Local LLM | Qwen2.5-1.5B-Instruct (default) or Llama-3.2-1B-Instruct, native fp16 on GPU |
| Precision | native `torch.float16` (switched 2026-10-11 from 4-bit `bitsandbytes` quantization — see §7) |
| Embeddings | `sentence-transformers` (`all-MiniLM-L6-v2`) |
| Vector index | FAISS (`faiss-cpu`) |
| Chunking | `langchain-text-splitters` |
| Eval data | HuggingFace `datasets` |
| Demo UI | Streamlit (`backend/app.py`), and since 2026-10-12 a React page (`frontend/`) served through a small HTTP API (`backend/api.py`, Starlette + uvicorn) |
| Overflow compute | Google Colab free T4 (only if a specific step won't fit in local 4GB VRAM) |

**Model choice rationale:** Qwen2.5-1.5B-Instruct is the default over Llama-3.2-1B-Instruct — generally the stronger instruction-follower at this size, with good `transformers` support. Revisit only if a specific compatibility issue arises.

## 6. Repo layout
As of 2026-09-12, this repo is the merged result of the original docs-only planning repo and the second teammate's independently-developed `backend/`/`frontend/` implementation (GitHub: `Kailash-Murali/project-I`, merged in via `git merge --allow-unrelated-histories`). See `docs/CHANGELOG.md` 2026-09-12 entry for the merge details and what was found/fixed.

```
CLAUDE.md                    primary dense reference — read this first
PROJECT_HANDOFF.md            disposable per-session context dump (user-maintained, not authoritative — see note at top of this file)
TEAMMATE_HANDOFF_PROMPT.md    disposable onboarding snapshot for the second teammate's own Claude session (not authoritative; body is the August 2026 snapshot with a status block added 2026-10-12)
README.md                     project overview written by the second teammate
requirements.txt              legacy frozen WSL venv package list from the pre-code planning phase — backend/requirements.txt is the actively-used one
docs/
  PROJECT_SPEC.md              the "what and why" — papers, novelty, dataset plan, metrics, timeline
  ARCHITECTURE.md               this file — the "how"
  LITERATURE_REVIEW.md          full 17-paper literature review
  CHANGELOG.md                  dated log of decisions and major changes, newest first
  SETUP_AND_TESTING.md          environment setup, run commands, testing status
  DEMO_QUESTIONS.md             the questions for the panel demo, with a status for each
backend/                      the real, working pipeline implementation
  README.md                     quickstart guide
  requirements.txt              actively-used dependency list — add new packages here
  app.py                        Streamlit interactive demo UI
  cli.py                        Typer/Rich CLI (`python cli.py ask "..."`)
  api.py                        HTTP API over the same Pipeline, for the React frontend (§11)
  src/
    chunker.py                    Stage 1 — sliding-window word chunking
    embedder.py                   Stage 2 — sentence-transformers embeddings + FAISS indexing
    retriever.py                  Stage 3 — FAISS top-k retrieval
    pruner.py                     Stage 4 (core novelty) — Information Gain Pruning, next-token entropy per chunk (§2)
    generator.py                  Stage 5 — fp16 generation, answer-start entropy, 2-sample consistency, confidence score (§3)
    groundedness.py               optional NLI check, off by default, not part of the reported method (§10)
    pipeline.py                   orchestrates all five stages; `use_pruning=False` runs the baseline condition
    loaders.py                    extracts plain text from .txt/.docx/.pdf
  eval_news_calibration.py      main evaluation: news articles, baseline vs pruned, calibration/test split
  eval_onset_confidence.py      confidence-measure analysis on the saved news runs (answer-start entropy, probe, weight sweep)
  eval_synthetic_check.py       out-of-sample check of the confidence score on the 50-question synthetic set
  eval_calibration.py           the original 50-question synthetic calibration (second teammate)
  eval_k_sweep.py               k_retrieve / k_keep sweep (second teammate)
  eval_quantitative.py          the first small Kinaxis-plus-distractors comparison (Review 3)
  eval_*_results.* / *_raw.*    saved outputs of the scripts above (see docs/CHANGELOG.md for which score each used)
  demo_rehearsal.py             runs the demo's candidate questions repeatedly without a seed, and with --retry the retry steps; answers in demo_rehearsal*.md (docs/DEMO_QUESTIONS.md)
  demo_retry_search.py          entropy readings for the demo-only questions in demo_extra_questions.json, to find ones the retry turns Confident
  demo_corpus.txt, demo_corpus_files/, setup_demo_corpus.py   the Review 3 live-demo corpus
frontend/                     React + Vite + Tailwind chat UI, designed by the second teammate in Figma Make, wired to backend/api.py on 2026-10-12 (§11)
  src/api.ts                    the three calls to the API, and the types of what comes back
  src/store.tsx                 shared state: chats, run options, server status; runs the questions
  src/screens/                  Home.tsx (first question) and ChatInterface.tsx (the conversation)
  src/components/               Sidebar, RunOptions (mode switch, k values), AnswerCard (answer, confidence, evidence), FileChips, icons
data/
  raw/                          source documents (gitignored): the four news article texts and news_demo_files/ (44 one-paragraph files)
  eval/                         question sets and hand labels for the news evaluation (tracked)
  jamesWebb.txt, qs.txt         a James Webb corpus and questions from the second teammate
indexes/                      saved FAISS indexes (gitignored except .gitkeep); each eval script uses its own subfolder
report/                       IEEE Access paper draft and template (second teammate), not reviewed
presentation/                 Review 2 deliverables, handoff prompts, and the living project report:
  generate_report.py            builds Project_Report_Chapters1-4.docx; update and regenerate after any reportable change
  Project_Report_Chapters1-4.docx
```

## 7. Current implementation status (as of October 2026)
All five pipeline stages, calibration procedures, and secondary experiments exist and run end-to-end via `backend/cli.py`, `backend/app.py` (Streamlit), and dedicated Colab/Kaggle evaluation notebooks.

- **Chunking, embedding/indexing, retrieval** — match this document exactly; verified correct (`all-MiniLM-L6-v2` dense embeddings, FAISS `IndexFlatIP`).
- **Evidence pruning (`backend/src/pruner.py`)** — Information Gain Pruning (IGP) implemented via single-forward-pass next-token Shannon entropy delta against uncontextualized baseline (`conf_chunk - conf_none`), removing sequence-length bias while scoring generator decisiveness. **Real bug found and fixed 2026-10-11**: after the fp16 generator switch below, this scorer's softmax/log computation (done in fp16) started returning `nan` for every chunk — `1e-12` underflows to exactly 0 in fp16, so `log(0 + 1e-12)` still hit `log(0) = -inf`, and `0 * -inf = nan` poisoned the entropy sum. Since scoring is nan, sorting by it left chunks in retrieval order — IGP was silently not pruning anything. Fixed by computing softmax/log in float32. Re-validated on the real RTX 3050 Ti: real, differentiated scores, sane KEPT/PRUNED splits.
- **Confidence signal & Threshold Calibration (`backend/src/generator.py`, `backend/eval_calibration.py`)** — calibrated via ROC curve analysis and Youden's J statistic over a 50-question evaluation dataset (30 in-corpus answerable, 20 out-of-corpus hallucination traps):
  - `CALIBRATED_ENTROPY_SCALE = 0.16`
  - `CALIBRATED_THRESHOLD = 0.82`
  - **Superseded 2026-10-12** by the answer-start-entropy score (§3): scale 3.3, weight 0.7 / 0.3, threshold 0.85. The two values above belong to the previous score, and were re-confirmed for that score on 2026-10-12 after a generator bug was fixed (AUC 0.68, threshold 0.85 on a re-run).
  - Yields optimal Youden's J separation between grounded answers and hallucinated outputs.
- **Confidence-Gated Regeneration Loop (`backend/src/pipeline.py`, `backend/app.py`)** — **fully implemented** (see §8). Automatically triggers on low-confidence answers (`combined_score < 0.85`, the current threshold; 0.82 before the 2026-10-12 score change) when enabled, expanding the context with the next-ranked chunks IGP already scored but pruned out (no new retrieval or scoring pass — reworked 2026-10-11 from an earlier version that re-retrieved and re-scored a wider pool, to match this section's original design). UI and CLI (`--regen`) both display the initial poor response alongside the retry outcome.
- **Empirical Hyperparameter Tuning (`backend/eval_k_sweep.py`, `backend/IGP_RAG_KSweep_1.ipynb`, `k_sweep_results_1.json`)** — **fully implemented and verified** (see §9). Settled defaults: $k_{\text{retrieve}} = 10$ (100% ground-truth retrieval recall) and $k_{\text{keep}} = 3$ (maximum confidence separation $\Delta = 0.0624$, lowest predictive entropy $0.1059$).
- **Deployment & Speed Optimizations** — GPU generation switched from 4-bit `bitsandbytes` to native `torch.float16` (`device_map="cuda"`), confirmed working on the real RTX 3050 Ti (peak VRAM ~3800MB/4096MB on a small corpus — tight, worth re-checking on a larger one). `max_new_tokens` was briefly lowered to 60 as part of this change but **restored to 150** on 2026-10-11 after it was found to cut answers off mid-word on enumeration-style questions (e.g. "list the benefits"); `no_repeat_ngram_size=3` was also added the same day after restoring the token budget surfaced a different issue — the model restating an already-complete answer verbatim before running out of tokens again. **That setting turned out to be a real bug, fixed 2026-10-12**: for a decoder-only model it also counts the prompt, so the model could not copy any 3-token span from its retrieved context and garbled names, dates and numbers. Replaced with `AnswerOnlyNoRepeatNGram` in `generator.py`, which applies the check to the generated answer only, at n=8. Hardware observations made on 2026-10-11 after the original setting was added (the re-calibration run, the fabrication finding, the CTC extraction failure, the garbled false starts in §10) were all produced with the bug active and have not been re-run.
- **Known, deliberately-not-fixed generation-quality issue: the generator prompts Qwen2.5-Instruct with a plain string, not its ChatML chat template.** The model doesn't reliably recognize "the answer is done, stop" the way it was fine-tuned to — observed rambling past a complete answer (paraphrased restatement, and once a fabricated "visit our website" sign-off not grounded in any retrieved chunk) is a symptom of this, not of `max_new_tokens` or `no_repeat_ngram_size`. **Attempted and rolled back 2026-10-11**: switching both `generator.py`'s answer prompt and `pruner.py`'s next-token-confidence probes to `tokenizer.apply_chat_template()` genuinely fixed the stopping behavior, but real-hardware testing on the same 3 demo-corpus questions used in the earlier smoke pass showed the chat template compresses IGP's score range dramatically (e.g. -0.90 to -0.73 for one question, vs. -3.70 to -0.36 under the raw prompt for the same question) and produces inconsistent, sometimes-worse chunk rankings — on the capital-of-Australia question, 2 of 3 kept chunks became distractors, where the raw-prompt version keeps all 3 real chunks and prunes all 3 distractors cleanly. Not worth trading a working IGP ranking for partial relief from rambling (which it didn't even fully fix — a smaller fabricated sign-off still appeared). Rolled back; the branch (`chat-template-fix`) was abandoned but not deleted. The residual rambling/fabrication is left as a documented limitation.
- **Related finding, and the real action taken: the confidence signal's blind spot to confident fabrication is now directly addressed via a revived groundedness check**, not via the chat template. Re-running `backend/eval_calibration.py` after the fp16 nan-pruning fix (the original calibration run likely inherited that same bug, since the teammate's push never touched `pruner.py`) showed the entropy+consistency signal gives its *highest* confidence to the model's genuinely fabricated answers (e.g. an invented stock ticker, an invented sick-day count) — higher than correct answers — because a short, fluent, internally-consistent invention is indistinguishable from a short, fluent, internally-consistent correct answer to a signal that only measures the model's confidence in its own phrasing. See §10 below for the full investigation and the revived fix.
- **News-article evaluation (`backend/eval_news_calibration.py`, 2026-10-12)** — the main evaluation, on a corpus published after the model's training cutoff: four news articles indexed together (44 paragraph chunks), 288 questions (178 answerable with gold answers, 110 unanswerable), every question run under both baseline and pruned conditions, with a 20% calibration split and an 80% held-out test split.
  - **Answer quality (the headline result).** Pruning cut wrong answers from 84 to 72: invented answers on unanswerable questions fell from 64 to 51 and clean refusals rose from 39 to 51 (20 fixed against 8 broken, exact McNemar p = 0.036), accuracy on answerable questions was unchanged (165 of 178 both ways), and the generator read 70% less context. The answer-bearing paragraph survived pruning for 95% of answerable questions.
  - **Original confidence score.** Close to chance at telling right from wrong (AUC 0.57), and it fell under pruning (0.770 to 0.756), so the flag rate rose (45% to 54%). Groundedness, first-few-token entropy and a trained probe did not rescue it (`backend/eval_onset_confidence.py`).
  - **Current confidence score (§3).** Rises slightly under pruning (0.781 to 0.788), flag rate 67% to 59% on the test split, AUC 0.61. Tuned on this set; confirmed in direction on the synthetic set (`backend/eval_synthetic_check.py`: 0.763 to 0.774, flag rate 74% to 62%).
  - **Control: the top 3 chunks by similarity, no pruning (`backend/eval_news_sim3.py`, 2026-10-13).** Run to separate *which* chunks IGP keeps from *how many*. Same index, questions, order and sampling seed per question; five saved baseline answers were first reproduced exactly to confirm the runs are comparable.

    | | All 10 chunks | Top 3 by similarity | Top 3 by IGP |
    |---|---|---|---|
    | Answerable correct (of 178) | 165 | 149 | 165 |
    | Unanswerable correctly declined (of 110) | 39 | 52 | 51 |
    | Unanswerable: invented an answer | 64 | 49 | 51 |
    | **Total wrong answers (of 288)** | **84** | **87** | **72** |
    | Answer paragraph in the context | 177 of 178 | 154 of 178 | 169 of 178 |
    | Words of context | 671 | 204 | 198 |
    | Confidence score (mean) | 0.781 | 0.769 | 0.788 |
    | Flagged Not Confident | 66% | 66% | 58% |

    - **Fewer invented answers comes from the smaller context, not from IGP in particular.** Three chunks chosen by similarity decline just as often as three chosen by IGP (52 and 51 of 110, against 39 with all ten).
    - **What IGP adds is keeping the answers.** Cutting to the three most similar chunks drops the paragraph holding the answer for 24 questions and costs 16 correct answers (165 to 149, exact McNemar p = 0.002). IGP's three keep that paragraph for 169 and lose none (165). Against similarity's three, IGP fixes 20 answerable questions and breaks 4 (p = 0.002); over all 288 it fixes 35 and breaks 20 (p = 0.058).
    - **So the 84 to 72 result has two parts:** a smaller context stops some inventions, and choosing the three by information gain instead of similarity avoids paying for that in lost answers. Similarity pruning to the same size is worse than not pruning at all (87 wrong against 84).
    - The 110 control answers to unanswerable questions were labelled by the AI assistant, one reader, not blind to the condition (`data/eval/eval_news_sim3_manual_labels.json`). Tables: `backend/eval_news_sim3_results.md`.
  - **Reading.** Pruning's effect on answers is supported. The project's original hypothesis, that pruning lowers the flag rate of an internal confidence signal, is supported only weakly and only for the revised signal.
  - Full tables: `backend/eval_news_multi_results.md`, `backend/eval_onset_results.md`, `backend/eval_synthetic_check_results.md`, and `backend/eval_news_results.md` (the first article alone). Method and caveats: `docs/CHANGELOG.md` 2026-10-12.
- **Generator bug fixed 2026-10-12.** `generate()`'s built-in `no_repeat_ngram_size` also counted the prompt, so the model could not copy names, dates or numbers from its evidence. Replaced by `AnswerOnlyNoRepeatNGram`. Several 2026-10-11 observations were artefacts of this (the collapse of the re-calibration to AUC 0.40, and the claim that fabrications score highest of any group).

## 8. Confidence-Gated Regeneration Loop (Implemented)
As scoped in `docs/PROJECT_SPEC.md` §11, the regeneration loop operates as a confidence-gated fallback mechanism. Revised 2026-10-11 to match this section's original design exactly — an earlier merged version widened retrieval and re-ran IGP scoring from scratch on retry; fixed to reuse the ranking already computed during the original pruning pass instead (see `docs/CHANGELOG.md` 2026-10-11 for why).

1. **Trigger Condition:** `combined_score < confidence_threshold` (0.85 since the 2026-10-12 score change, 0.82 before). Only applies when IGP pruning is also on (`use_pruning=True`) — there's nothing pruned-out to expand into when pruning is off.
2. **Mechanism:**
   - **No new retrieval, no new scoring pass.** `prune_chunks()` already scores and ranks every retrieved candidate during the original pruning call, discarding everything below `keep_k`. On a flagged answer, `Pipeline.run()` pulls the next `keep_k` chunks by that same already-computed rank (`scored_records[keep_k : keep_k*2]`) and appends them to the originally-kept chunks.
   - Re-generates the answer with `generate_with_confidence()` on this expanded context and compares scores.
   - Accepts retry if `combined_score_{\text{retry}} > combined_score_{\text{initial}}`; otherwise retains original.
   - **Hard Cap:** Exactly 1 retry. No unbounded recursive loops.
   - If there's no lower-ranked chunk left to add (already using the full retrieved set), the retry is skipped and the original flagged answer is returned as-is.
3. **UI / Explainability Surface:** `Pipeline.run()` preserves `initial_answer`, `initial_score`, `initial_flag`, `regenerated_answer`, and `regenerated_score`. The Streamlit UI displays the poor initial response alongside the low-confidence badge that triggered the loop, directly followed by the regenerated response.
4. **Why this shape:** reusing the already-computed IGP ranking (rather than re-retrieving and re-scoring a wider pool) keeps the retry cheap and keeps the "no new work, just surfacing what IGP already ranked" framing intact for the HAARAG-differentiation argument — see `docs/PROJECT_SPEC.md` §11 point 3. The empirical k-sweep (§9 below) also found 100% retrieval recall at `k_retrieve=10` on the calibration corpus, so widening retrieval on retry would have bought little in practice anyway.

**A manual "Retry with more evidence" button on the React page (2026-10-13, the user's request, for demonstrating on demand).** The automatic retry above is unchanged and still runs at most once. The button is separate and is pressed by the person at the screen: each press answers again from `keep_k` more chunks of the same IGP ranking (6, then 9, then all 10 with the defaults), keeps the new answer only if it scores higher than the one shown, and lists every attempt on the card. It stops being offered when every retrieved chunk has been tried. It is `Pipeline.answer_from_top_ranked()` behind `POST /api/retry`; `Pipeline.run()` does not call it, so no reported result involves it. This is not the automatic multi-round loop of §12: nothing decides to continue except the person, and nothing is chosen across rounds beyond "higher score replaces the shown answer". The same caution applies as for any retry: the score that decides is a weak signal.

**Kept as a single retry (user's decision, 2026-10-12).** A multi-round version was built the same day and the user rejected it after trying it; see §12. Checked live on the React page that day: of four questions, one needed no retry, one retry was rejected, and two were accepted, with the page showing the six chunks the accepted answer was written from. One limit to keep in mind when demonstrating it: the retry is chosen by the confidence score, which is a weak signal, so it can replace a correct refusal with a confident wrong answer. That was seen on "How many coaches does each train on the Poonamallee-Vadapalani stretch have?", where the retry answered "11 coaches" from "11 stations".

## 9. Empirical Hyperparameter Tuning ($k_{\text{retrieve}}$ and $k_{\text{keep}}$)
Settling on $k$ follows a two-stage empirical sweep bounded by the corpus size $N$:

$$\boxed{1 \le k_{\text{keep}} \le k_{\text{retrieve}} \le N}$$

### Phase 1: Candidate Retrieval Pool Sensitivity ($k_{\text{retrieve}}$)
- Evaluated Recall@k across $k \in [1, 2, 3, 5, 7, 10, 15, 20, 25, 30, 36]$ on the 30 answerable ground-truth queries.
- **Result:** Recall plateaus at **$1.000$ (100% recall, 30/30 hits) at $k_{\text{retrieve}} = 10$**, fetching $27.8\%$ of the 36-chunk index.
- **Default Selection:** $k_{\text{retrieve}}^* = 10$.

### Phase 2: Pruned Context Budget Sensitivity ($k_{\text{keep}}$)
- Evaluated context budgets $k_{\text{keep}} \in [1, 2, 3, 5]$ with fixed $k_{\text{retrieve}} = 10$.
- **Key Findings (`k_sweep_results_1.json`):**
  - $k_{\text{keep}} = 1$: Context under-budget. $46.7\%$ false negative rate, separation $\Delta = 0.0328$.
  - $k_{\text{keep}} = 2$: Separation $\Delta = 0.0363$, accuracy $52\%$.
  - **$k_{\text{keep}} = 3$ (Optimal):** **Highest confidence separation ($\Delta = 0.0624$)**, **lowest predictive entropy ($0.1059$)**, answerable confidence $0.8130$, and 70% prompt context compression ($10 \rightarrow 3$).
  - $k_{\text{keep}} = 5$: Separation begins declining ($\Delta = 0.0532$) and entropy rises ($0.1084$) as redundant distractors dilute attention.
- **Default Selection:** $k_{\text{keep}}^* = 3$.

## 10. Groundedness check (opt-in third confidence component, revived 2026-10-11)
**Status 2026-10-12: dropped from the reported method.** On the four-article news evaluation it did not help (AUC 0.58 baseline, 0.48 pruned for the three-component score): it gives low scores to correct refusals, which no chunk entails, and high scores to invented answers that quote real sentences. The clean separation described below came from hand-written one-sentence claims and from runs made while the generator bug of §7 was active. The module stays in the code, off by default (`--groundedness`). The text below is kept as the record of why it was tried.

Added to directly address the real gap found while re-validating calibration above: entropy+consistency cannot distinguish a confidently-stated correct answer from a confidently-stated fabrication, because both are short, fluent, and internally consistent across the 2 samples. This module checks a third, different thing — not how sure the model sounds, but whether what it said is actually supported by the retrieved evidence.

**Method (`backend/src/groundedness.py`):**
1. Extract the model's primary claim from the generated answer — the first 1-2 sentences, not the full rambling answer (scoring the full answer lets paraphrased reasoning later in the text inflate the score even when the headline claim is unsupported).
2. Score that claim against each kept context chunk individually with a small NLI cross-encoder (`cross-encoder/nli-deberta-v3-xsmall`, ~71M params), via softmax over (contradiction, entailment, neutral) logits.
3. Take the max entailment probability across chunks (the claim only needs support from *one* relevant chunk among several kept ones, not all of them).
4. Normalize: `norm_groundedness = min(1.0, groundedness / groundedness_scale)`, `groundedness_scale` defaulting to 0.1 (raw NLI entailment probabilities run much lower in absolute terms than entropy/consistency's typical 0.7-0.9 range even for genuinely grounded answers).
5. Combine via **weakest-link** (`min()` across all three normalized components), not an average — two confident-but-blind signals (entropy, consistency) could otherwise always outvote one correctly-low groundedness score, which is exactly how a fluent fabrication slips through a mean.

**Opt-in, off by default** (`use_groundedness=False` in `generate_with_confidence()`/`Pipeline.run()`, `--groundedness` in `cli.py`) — doesn't change the existing calibrated demo behavior unless explicitly turned on.

**Why this is safe here, when an earlier version of the same idea was correctly abandoned in September:** the original attempt was dropped because it flagged "what is the capital of Australia?" as suspect even though the model answered correctly from general pretrained knowledge — conflating "ungrounded in the retrieved context" with "hallucinated," when a pretraining-answerable fact can legitimately be both correct and ungrounded. That objection doesn't apply to this project's actual corpus: Kinaxis, TechNova, and OmniCorp are synthetic entities with specific invented facts (a stock ticker, a sick-day count, a blockchain name). There is no legitimate "the model just knew this from pretraining" excuse for a correct answer to any of these — any specific claim about them must come from the retrieved text, so ungrounded here really does mean fabricated.

**Validation (2026-10-11, real hardware):**
- Full-pipeline test on the 4 genuine fabrication cases found during calibration: scores dropped from 0.61-0.73 (without groundedness — already below the 0.82 threshold, but narrowly, and visibly sampling-sensitive run to run) to 0.02-0.11 (with groundedness) — a much more decisive signal.
- Isolated, deterministic test of `groundedness_score()` directly (bypassing generation sampling noise): a hand-written correct claim against the real demo-corpus chunk scored 0.217-0.220; a hand-written fabricated claim against the same chunk scored 0.003-0.007 — a clean ~30-70x separation. The existing `groundedness_scale=0.1` (a placeholder inherited from a single historical observation) held up well against this fresh evidence.

**Not yet done:** a fresh calibration run with `use_groundedness=True` to pick a `confidence_threshold` suited to the new (weakest-link) score distribution — the current 0.82 was calibrated against the two-component average, not the three-component minimum. Until that exists, treat `--groundedness` as a validated diagnostic tool, not yet a recommended default.

**Also found, not fixed, while testing this:** two unrelated generation-quality issues, left as documented limitations rather than chased — (a) on the harder confusable-entity calibration corpus, the model failed to extract a real, correctly-kept answer 6/6 times on the CTC question, hedging then fabricating a number via invented arithmetic despite the correct chunk being ranked #1 and kept; (b) on the simpler demo corpus, answers sometimes begin with a garbled false start (e.g. "The full-time CT" cut off mid-word, then a newline, then a full restart) before any real content — a pre-existing small-model sampling artifact, not introduced by groundedness.

## 11. React frontend and HTTP API (added 2026-10-12)
A second way to use the pipeline, next to the CLI and the Streamlit app. It changes nothing in `backend/src/`; it only calls `Pipeline.run()` and `Pipeline.index_documents()` and shows the result.

**Two parts, two processes.**
- `backend/api.py` runs in WSL2 with the rest of the Python code. It holds one `Pipeline` object and exposes four endpoints: `POST /api/retry` (the manual retry of §8: the question, how many chunks the last attempt used and the score of the answer on screen; returns an answer from `keep_k` more chunks and whether it scored higher), `GET /api/status` (is there an index, how many chunks, is the model loaded), `POST /api/ask` (one question, one condition, returns the answer, the confidence reading and every retrieved chunk with its score and a kept/pruned mark) and `POST /api/index` (uploaded `.txt` / `.pdf` / `.docx` files, one document per file, **replacing** the index, the same behaviour as the Streamlit uploader).
- `frontend/` is a React page. In development it is served by Vite on Windows (`npm run dev`, port 8443) and Vite forwards `/api/...` to `http://localhost:8000` (`server.proxy` in `frontend/vite.config.ts`). After `npm run build`, `api.py` serves the built page itself from `frontend/dist`, so a demo needs only the one Python process.

**Design choices and why.**
- **Starlette, not FastAPI.** Starlette and uvicorn were already installed because Streamlit depends on them. FastAPI is a convenience layer on top of Starlette, and three endpoints did not justify adding a package to an environment that has broken before (§4.1).
- **One lock around the GPU.** `api.py` takes a `threading.Lock` around every `pipeline.run()` and every re-index. The 4 GB card cannot hold two generations at once, so concurrent requests queue.
- **"Compare" is two requests, not a new pipeline mode.** The page asks the same question twice, first with `use_pruning=false` and then with `use_pruning=true`, and puts the two answers side by side. The baseline and pruned conditions stay exactly the ones the evaluation used. Each run samples its own answer, so a live comparison can differ from the recorded evaluation (`docs/SETUP_AND_TESTING.md` §4c).
- **The API uses the same fixed settings as the CLI defaults**: entropy scale 3.3, threshold 0.85. The page lets the user change `top_k`, `keep_k`, the condition and the optional retry, and nothing else. Groundedness is not exposed.
- **On-screen label is "Entropy"**, as in the CLI and Streamlit app.
- **Chats are kept in the browser** (`localStorage`), not on the server. Clearing site data clears them. The server keeps no history.
- **After an accepted retry the evidence list shows three groups**: KEPT (pruning's first choice), ADDED (the next-ranked chunks the retry brought in, reported by `Pipeline.run()` as `regen_added`) and PRUNED. The chunk and word counts in the card header describe the context the shown answer was written from.
- **Evidence list order.** With pruning on, the page sorts chunks by information gain, so the kept ones come first, and prints each chunk's original retrieval position beside it. That shows directly how far pruning reorders what similarity search returned.

**What the second teammate's design had, and what was added.** The Figma Make scaffold had both screens, the rail and the visual style, with hard-coded sample chats and no network calls. Kept: the layout, colours, wordmark and controls. Added: the API calls, the shared store, the mode switch, the confidence row, the evidence list, real file upload, the server-status line. Changed: the answer text is dark on a pale tint instead of white on mid-blue (the original was about 3:1 contrast), and the input bar sits below the scrolling area instead of floating over it.

**Sized for a projector (2026-10-12, after the user's first try).** The conversation column now uses nearly the full width beside the rail (up to 1680px in every mode; until 2026-10-13 a single answer in IGP pruned or Baseline mode was held to 980px, which the user asked to have widened to match Compare), and all text is set through four sizes defined once in `frontend/src/index.css` (`--text-body`, `--text-meta`, `--text-small`, `--text-label`). Each is a CSS `clamp(smallest, share of window width, largest)`, so text grows with the window: answers are 15px on a 1366px laptop screen and about 18px at 1920px. To change the size of everything, edit those four lines. Answers are shown whole up to 700 characters before "Show more" (was 420).

**Not done.** No automated tests for the page or the API. Not tried on a phone. Answers arrive whole, not streamed token by token.

## 12. Tried on 2026-10-12 and not adopted: a regeneration loop, and an entropy-chosen chunk count
Two changes to how much evidence the generator gets were built, tested and dropped on one day. **Neither is in the code on `main`.** The pipeline is as §1 to §8 describe: IGP pruning keeps a fixed 3 chunks, and regeneration is the single optional retry of §8. This section exists so the same ideas are not tried again without new information. It is not in the project report, by the user's decision.

Both live only on local branches in the first teammate's clone, not on the shared repository: `regen-loop` (the loop) and `adaptive-chunks` (the chunk count, with its evaluation script, raw answers, labels and full result tables in `backend/eval_adaptive_results.md`).

**1. A multi-round regeneration loop.** Asked for by the user in place of the single retry: when a pruned answer is flagged, add the next IGP-ranked chunk and answer again, round by round, stop when the confidence score does not rise, keep the best round. It worked mechanically and was shown live on the React page. **The user tried it and rejected it** ("the regeneration results were not good"). It was not evaluated on a question set. In the assistant's test of eleven questions, the same question stopped at round 2, round 0 and round 2 on three runs, because 30% of the score is the agreement between two sampled answers and changes from run to run; and once the loop replaced a correct refusal with a confident wrong answer.

**2. An entropy-chosen chunk count.** Instead of always keeping 3 chunks: add chunks in IGP order while the answer-start entropy (§3) keeps falling, stop when it rises, then answer once. No tuned parameters. Evaluated on the same 288 news questions as §7, with the same retrieval, ranking, sampling seeds and judge. A second version that never keeps fewer than 3 chunks was added after looking at the entropy curves and before generating answers.

| | Baseline (all 10 chunks) | Pruned, fixed 3 | Entropy-chosen count | Entropy-chosen, at least 3 |
|---|---|---|---|---|
| Answerable questions correct (of 178) | 165 | 165 | 154 | 165 |
| Unanswerable: correctly declined (of 110) | 39 | 51 | 52 | 49 |
| **Total wrong answers (of 288)** | **84** | **72** | **82** | **74** |
| Paragraph holding the answer kept | 99% | 95% | 87% | 97% |
| Chunks kept (mean) | 10 | 3 | 2.31 | 4.04 |
| Words of context | 671 | 198 | 153 | 269 |

- The plain rule was worse than the fixed 3: on answerable questions it fixed 3 and broke 14 (exact McNemar p = 0.013). It usually stopped at 1 or 2 chunks and dropped the paragraph holding the answer for 15 more questions.
- The at-least-3 version matched the fixed 3 within noise (8 fixed, 10 broken, p = 0.8) while reading a third more context.
- The automatic judge alone, with no hand labels for any condition, gave the same order (59, 70 and 62 wrong).
- **Why it fails:** the mean entropy is 4.07 with no evidence and 1.69 with the top chunk, then stays between 1.61 and 1.73 for 2 to 10 chunks. After the first chunk the curve is flat, so a rule that watches whether it ticks up or down is deciding on noise. The *level* of the entropy does separate answerable from unanswerable questions (about 1.3 against 2.2 at every size), which is why it has some use in the confidence score; its *change* as chunks are added does not say how many are needed.
- The confidence score went up under both versions (0.788 to 0.816 and 0.808) while the answers got worse or stayed the same, because the rule picks evidence by the entropy the score is built from. A concrete case of why that score cannot stand in for answer quality.
- Judging caveat: 152 answers to unanswerable questions were labelled by the AI assistant, single reader, not blind to condition, not cross-checked.

**What this leaves settled.** `keep_k = 3` stays, now supported from a second direction besides the k-sweep of §9. Regeneration stays the single optional retry of §8, off by default and off in all reported results.
