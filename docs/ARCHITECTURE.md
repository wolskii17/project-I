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

**Method: single-chunk marginal confidence**

For each question, after FAISS retrieves the top-N candidates (e.g. N=10):
1. **Baseline confidence** — generate a short draft answer using *no* context (just the question), greedily, capped at ~20 tokens. Record the average per-token log-probability of that generation: `conf_none`.
2. **Per-chunk confidence** — for each of the N candidates individually, generate a short draft answer using *only that one chunk* as context, same greedy/short-generation settings. Record `conf_chunk_i`.
3. **Information gain score:** `info_gain_i = conf_chunk_i - conf_none`. This is literally "how much more decisive does this one passage make the model" — the spirit of Paper A's generator-utility framing, at single-passage granularity instead of full-subset search.
4. Rank candidates by `info_gain_i` descending; keep the top-K (e.g. K=3–4) or everything with positive gain; discard the rest.
5. Feed only the surviving chunks — concatenated — into the real final-answer generation (stage 5).

**Implementation notes:**
- The N single-chunk draft generations are independent of each other — batch them into one `generate()` call rather than looping, for speed.
- Get per-token log-probs via `output_scores=True, return_dict_in_generate=True` on `generate()`, then `torch.log_softmax` over the returned scores.
- Cost estimate on a 4-bit 1.5B model: N≈10 short generations (~15–20 tokens each), batched, should be a few seconds per question on the RTX 3050 Ti — tractable across a 250–350-question eval set, though budget real wall-clock time for a full baseline+treatment run (each question does this only for the treatment condition, since baseline skips pruning entirely).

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
```
CLAUDE.md              primary dense reference — read this first
PROJECT_HANDOFF.md      disposable per-session context dump (user-maintained, not authoritative — see note at top of this file)
requirements.txt        frozen WSL venv package list
docs/
  PROJECT_SPEC.md        the "what and why" — papers, novelty, dataset plan, metrics, timeline
  ARCHITECTURE.md         this file — the "how"
  CHANGELOG.md            dated log of decisions and major changes, newest first
src/                    pipeline code + tutorial scripts
data/
  raw/                    source docs (gitignored)
  processed/              chunked/indexed data (gitignored)
  eval/                   hand-built QA pairs for evaluation (tracked — this is real work product, not regeneratable)
notebooks/              exploratory notebooks
experiments/
  results/                run outputs, plots (gitignored)
```
