# Architecture

## Pipeline (5 stages, run twice per question during eval — baseline vs. pruned)
1. **Chunking** — split source docs into ~200–400 word overlapping chunks. LangChain text splitters.
2. **Embedding + Indexing** — `sentence-transformers` (`all-MiniLM-L6-v2`) → FAISS (`faiss-cpu`) flat index.
3. **Retrieval** — top-N candidates via FAISS similarity search.
4. **Evidence Pruning (novel, Paper A)** — score each candidate by marginal generator confidence, not similarity. See "IGP scoring method" below.
5. **Generation + Confidence Scoring (novel, Paper B adapted)** — generate from pruned evidence with local quantized LLM; score entropy + 2-sample consistency; flag low-confidence answers via a threshold set on a held-out calibration split (never on baseline===treatment comparison itself).

**Baseline for comparison:** same pipeline, stage 4 skipped (plain top-k straight to generation).

## IGP scoring method (compute-adapted for 4GB VRAM)
Cheap proxy for Paper A's generator-utility scoring, decided in place of full multi-passage combinatorial scoring:
1. `conf_none` = avg token log-prob of a short greedy generation using no context.
2. For each of the N retrieved candidates: `conf_chunk_i` = avg token log-prob of a short greedy generation using *only that one chunk*.
3. `info_gain_i = conf_chunk_i - conf_none`.
4. Keep top-K by info_gain (or all with positive gain); discard the rest.
5. Batch the N single-chunk generations in one `generate()` call (independent prompts) for speed.

Report this explicitly as an adaptation of Paper A in the write-up, same as the Paper B proxy signal.

## Confidence signal + threshold calibration
- Signal = combination of (a) mean token entropy of the generated answer, (b) cosine similarity (via `sentence-transformers`) between two low-temperature generations of the same answer.
- Threshold is **not** picked post-hoc. Reserve ~15–20% of the eval set as a calibration split; compute the signal on baseline-pipeline outputs there only; pick the threshold via ROC/Youden's J (or a fixed target false-flag rate); freeze it; apply unchanged to both baseline and pruned runs on the remaining eval set.
- Report calibration quality (reliability diagram + ECE) alongside the main flag-rate result.

## Environment
- **Windows host was abandoned for ML dependency work** — `faiss` + `torch` + `transformers` + `pandas`/`sklearn` + `datasets` loaded together caused a hard access-violation crash on Windows pip wheels (DLL/ABI conflict, not user error — confirmed via bisection, ruled out numpy pinning and `KMP_DUPLICATE_LIB_OK`). See changelog 2026-08-05.
- **Dev environment is now WSL2 Ubuntu 26.04.** GPU passthrough confirmed working (`nvidia-smi` inside WSL sees the RTX 3050 Ti, full 4GB).
- Python 3.11.15 via `uv` (Ubuntu 26.04's default Python 3.14 has no PyTorch wheels yet — too new).
- Venv lives at `~/fyp-venvs/rag-project` **inside WSL's native Linux filesystem** (not under `/mnt/c/...`) — `venv`/`ensurepip` do not work reliably on the Windows-mounted drive from Linux.
- Project files stay in the Windows folder (`C:\Varun\Projects\Final Year Project`), accessed from WSL via `/mnt/c/Varun/Projects/Final Year Project`.
- Activate: `source ~/fyp-venvs/rag-project/bin/activate` inside the Ubuntu app, then `cd "/mnt/c/Varun/Projects/Final Year Project"`.
- `requirements.txt` at repo root reflects the WSL venv (frozen via `uv pip freeze`).

## Tech stack
| Category | Choice |
|---|---|
| Language | Python 3.11 |
| Local LLM | Qwen2.5-1.5B-Instruct (default) or Llama-3.2-1B-Instruct, 4-bit quantized |
| Quantization | `bitsandbytes` |
| Embeddings | `sentence-transformers` (`all-MiniLM-L6-v2`) |
| Vector index | FAISS (`faiss-cpu`) |
| Data | HuggingFace `datasets` |
| Demo UI | Streamlit |
| Overflow compute | Google Colab free T4 |

## Repo layout
```
src/            pipeline code + tutorial scripts
data/raw/       source docs (gitignored)
data/processed/ chunked/indexed data (gitignored)
data/eval/      QA pairs for evaluation (tracked — this is hand-built work product)
notebooks/      exploratory notebooks
experiments/results/  run outputs, plots (gitignored)
docs/           this file, PROJECT_SPEC.md, CHANGELOG.md
```
