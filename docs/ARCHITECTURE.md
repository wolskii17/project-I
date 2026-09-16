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

**Signal composition** — two components:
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
| Local LLM | Qwen2.5-1.5B-Instruct (default) or Llama-3.2-1B-Instruct, 4-bit quantized |
| Quantization | `bitsandbytes` |
| Embeddings | `sentence-transformers` (`all-MiniLM-L6-v2`) |
| Vector index | FAISS (`faiss-cpu`) |
| Chunking | `langchain-text-splitters` |
| Eval data | HuggingFace `datasets` |
| Demo UI | Streamlit |
| Overflow compute | Google Colab free T4 (only if a specific step won't fit in local 4GB VRAM) |

**Model choice rationale:** Qwen2.5-1.5B-Instruct is the default over Llama-3.2-1B-Instruct — generally the stronger instruction-follower at this size, with good `transformers`/`bitsandbytes` support. Revisit only if a specific compatibility issue arises.

## 6. Repo layout
As of 2026-09-12, this repo is the merged result of the original docs-only planning repo and the second teammate's independently-developed `backend/`/`frontend/` implementation (GitHub: `Kailash-Murali/project-I`, merged in via `git merge --allow-unrelated-histories`). See `docs/CHANGELOG.md` 2026-09-12 entry for the merge details and what was found/fixed.

```
CLAUDE.md                    primary dense reference — read this first
PROJECT_HANDOFF.md            disposable per-session context dump (user-maintained, not authoritative — see note at top of this file)
TEAMMATE_HANDOFF_PROMPT.md    disposable onboarding snapshot for the second teammate's own Claude session (not authoritative — see note at top of this file; regenerate rather than hand-edit if it drifts from docs/)
requirements.txt              legacy frozen WSL venv package list from the pre-code planning phase — backend/requirements.txt is now the actively-used one, see note below
docs/
  PROJECT_SPEC.md              the "what and why" — papers, novelty, dataset plan, metrics, timeline
  ARCHITECTURE.md               this file — the "how"
  LITERATURE_REVIEW.md          full 17-paper literature review — canonical citation list, per-paper relevance notes, novelty comparison table
  CHANGELOG.md                  dated log of decisions and major changes, newest first
backend/                      the real, working pipeline implementation (contributed by the second teammate; this is now the actual codebase, not just planning docs)
  README.md                     quickstart guide, includes a WSL2 environment warning (added 2026-09-12, see changelog)
  requirements.txt              actively-used dependency list — add new packages here, not to the root requirements.txt
  app.py                        Streamlit interactive demo UI (the working demo — see §7)
  cli.py                        Typer/Rich CLI demo (`python cli.py ask "..."`)
  src/
    chunker.py                    Stage 1 — sliding-window word chunking
    embedder.py                   Stage 2 — sentence-transformers embeddings + FAISS indexing
    retriever.py                  Stage 3 — FAISS top-k retrieval
    pruner.py                     Stage 4 (core novelty) — Information Gain Pruning; corrected 2026-09-12 to score generated-answer log-probability rather than prompt perplexity, see §2 and the changelog
    generator.py                   Stage 5 — quantized generation, token entropy, 2-sample consistency
    pipeline.py                   orchestrates all five stages; `use_pruning=False` runs the baseline condition
    loaders.py                    added 2026-09-13 — extracts plain text from .txt/.docx/.pdf so any can feed `Pipeline.index_documents()`; used by both `cli.py index --file` and the Streamlit uploader
frontend/                     a Figma-Make-generated chat UI scaffold — NOT currently wired to the backend (no API calls to it exist yet); hardcoded mock content unrelated to this project. Not part of the working system as of 2026-09-12 — see changelog before treating it as the demo.
src/                          legacy top-level folder from the pre-merge planning phase, effectively superseded by backend/src/ — safe to remove once confirmed unused
data/
  raw/                          source docs (gitignored)
  processed/                    chunked/indexed data (gitignored)
  eval/                         hand-built QA pairs for evaluation (tracked — this is real work product, not regeneratable)
indexes/                      saved FAISS index + chunks.json (gitignored except .gitkeep) — added by the backend implementation
notebooks/                    exploratory notebooks
experiments/
  results/                      run outputs, plots (gitignored)
presentation/                 generated deliverables for Review 2 — NOT source of truth, regenerate from docs/ if stale:
  IGP-RAG_Field_Notes.pdf       reference dossier PDF (superseded in intent by prompt.md below — see changelog)
  Review2_Presentation.pptx     slide deck for the panel review
  prompt.md                     a self-contained handoff prompt for a separate Claude Desktop session to regenerate a nicer book-style PDF + PPTX from scratch
  Report_Chapters1-3_prompt.md  self-contained handoff prompt for generating the formal Chapters 1–3 report
  Literature_Review_QA_and_Script.md  speaking script + per-paper Q&A cheat sheet for the literature review slides
```

## 7. Current implementation status (as of 2026-09-13)
All five pipeline stages exist and run end-to-end via `backend/cli.py` and `backend/app.py` (Streamlit), including a working CLI/UI demonstration of retrieval, pruning, generation, and confidence flagging — well ahead of the Week 11 demo milestone in `docs/PROJECT_SPEC.md` §8. Specifics:

- **Chunking, embedding/indexing, retrieval** — match this document exactly; verified correct (chunker logic smoke-tested, embedder's `IndexFlatIP`-on-normalized-vectors approach is exactly the documented cosine-similarity method).
- **Evidence pruning (`backend/src/pruner.py`)** — as first written, scored prompt perplexity (`model(...).loss` on the context+question text) rather than generated-answer confidence, which doesn't test what Information Gain Pruning is supposed to test. **Corrected 2026-09-12** to greedily generate a short draft answer with/without the chunk and score the mean log-probability of the *generated* tokens, matching §2 above exactly.
- **Confidence signal (`backend/src/generator.py`)** — matches §3 exactly: token-level Shannon entropy over the generation, a 2-sample low-temperature consistency check via embedding cosine similarity, combined `0.5/0.5`.
- **Threshold calibration (§3)** — **not yet implemented, but the flag rule now at least matches the documented shape.** As first merged, the flag was two independently-ORed raw thresholds (`entropy > 2.0 OR consistency < 0.85`) while a separate, unused `combined_score` was displayed but never actually checked — fixed 2026-09-13 to a single `confidence_threshold` compared against the one combined score, matching §3's formula exactly. What's still missing is the *value* itself: `confidence_threshold=0.5` and `entropy_scale=0.3` are both placeholders (the latter set from real observed entropy ranges, not derived from labeled data), not the frozen, ROC/Youden's-J-derived threshold from a held-out calibration split described in §3. This is expected at this stage (calibration depends on the evaluation set, which hasn't been built yet — see `docs/PROJECT_SPEC.md` §10) — flagged here so it isn't mistaken for the final version.
- **Baseline condition (`backend/src/pipeline.py`)** — as first merged, `use_pruning=False` retrieved only `keep_k` chunks instead of `top_k`, so the "baseline" silently ran with far less evidence than the treatment condition retrieved before pruning it down — not a fair naive-RAG comparison. **Fixed 2026-09-13**: baseline now always retrieves `top_k` and passes all of it to the generator unfiltered; `keep_k` only has an effect when IGP pruning is actually on.
- **Confidence flag wording (`backend/src/generator.py`, `backend/app.py`, `backend/cli.py`)** — the flag previously read "HIGH CONFIDENCE" / "LOW CONFIDENCE — possible hallucination", which implied a magnitude judgement the placeholder threshold can't actually support (a score barely above 0.5 isn't meaningfully "high"). **Simplified 2026-09-13** to a plain binary "Confident" / "Not Confident" label everywhere it's surfaced.
- **Streamlit UI (`backend/app.py`)** — **redesigned 2026-09-13** for demo clarity: removed all emoji, removed the "Review 3 Demo" subtitle and the sample-question dropdown, replaced the three-column side-by-side stage layout with a single top-to-bottom flow (evidence → answer & confidence → corpus/embedding inspector, in that order of demo relevance), and made the generated answer expandable instead of visually truncating when long. Baseline-mode evidence chunks are now labeled "RETRIEVED" rather than "KEPT/PRUNED" (IGP didn't run, so that framing doesn't apply).
- **First quantitative interim results (`backend/eval_quantitative.py`, new 2026-09-13)** — a small real comparison, not the full evaluation set in §5, built to test the specific condition IGP is meant to help with: a retrieval set that actually contains distractor material. Corpus: a real 3-section job description plus 3 unrelated distractor paragraphs, `top_k` set to the full chunk count so IGP is the only thing that can filter anything. Result across 6 questions: baseline used all 3 distractors every time (100%, since it never filters); treatment reduced that to an average of 1 of 3 (~33%), eliminating distractor use entirely on the clearest factoid question. Two limitations surfaced in the same run: the combined confidence score did not rise consistently with pruning (fell slightly on 4 of 6 questions), and neither condition flagged a fully out-of-corpus question as low-confidence, both scored above the 0.5 threshold, because entropy+consistency measures the model's certainty in its own words, not whether those words are attributable to retrieved context. Full write-up in `presentation/Project_Report_Chapters1-4.docx` Chapter 4.
- **Frontend (`frontend/`)** — not wired to the backend at all (see repo layout note above). The Streamlit app in `backend/app.py` is the actual working demo.
- **Dev environment** — `backend/README.md` originally documented a native-Windows PowerShell/venv workflow. A warning was added 2026-09-12 pointing at §4 of this document, since the app imports the exact `faiss`+`torch`+`transformers`+`pandas`/`scikit-learn` combination that caused the crash documented there. Whether the second teammate has actually hit this had not been confirmed as of this writing.

## 8. Phase 2 (stretch, not yet implemented) — confidence-gated regeneration
Decision record and sequencing constraints: `docs/PROJECT_SPEC.md` §11. This section is the mechanism sketch only — nothing below is built yet.

**Trigger condition:** identical to the existing flag rule in §3 — `combined_score < confidence_threshold` (the same frozen, calibrated threshold used for reporting, not a separate one).

**Retry mechanism, when triggered:**
1. The pruner (`backend/src/pruner.py`) already computes `info_gain_i` for every retrieved candidate, not just the surviving top-K — it just discards the below-threshold ones after ranking. Keep that full ranked list around instead of discarding it.
2. On a flagged answer, pull the next `keep_k` chunks by `info_gain_i` rank (the ones just below the original cutoff) and re-run stage 5 generation with the *expanded* evidence set (original survivors + this next batch), not a same-size swap.
3. Recompute the confidence score on the new answer. Report the new score/flag; do not loop again regardless of outcome (hard cap of one retry — see §11 point 3).
4. If there is no lower-ranked chunk left to add (already using the full retrieved set), skip the retry and report the original flagged answer as-is — nothing left to expand into.

**Why this shape and not a HAARAG-style blind regenerate:** the retry consumes the same IGP ranking already computed for pruning (no new scoring pass, cheap), and it is explicitly an *evidence-expansion* action, not a resample-at-same-temperature or a similarity-triggered generic retry. This is what keeps it mechanistically distinct from HAARAG's alignment-triggered auto-regeneration when the report has to defend the comparison.

**Implementation surface (once eval set + calibration are done):**
- `backend/src/pruner.py`: return the full ranked candidate list (with scores) alongside the pruned top-K, instead of only the top-K.
- `backend/src/pipeline.py`: add an optional `enable_regeneration` path — on a flagged result, call generation again with the expanded chunk set, capped at one retry, and return both the original and retry results so evaluation can report all three conditions (baseline / pruned / pruned+regen) from a single run.
- `backend/eval_quantitative.py` (or its successor once the real eval set exists): extend to record the third condition's flag rate alongside the existing two.
- UI (`backend/app.py`) / CLI (`backend/cli.py`): surface the retry as a visible second pass in the demo (e.g. "Low confidence — retried with expanded evidence") rather than silently swapping the answer, so the demo can show the mechanism working.
