# Changelog

Newest first. One entry per session/major change.

## 2026-08-05
- Project scoped and planned: chose "Uncertainty-Aware Evidence Pruning for Hallucination-Resistant RAG" combining Information Gain Pruning (Paper A) + internal-signal confidence scoring (Paper B, cost-adapted). Full detail in `docs/PROJECT_SPEC.md`.
- Created repo folder structure (`src/`, `data/`, `notebooks/`, `docs/`, `experiments/`).
- Attempted native Windows Python env (venv + pip): torch+CUDA installed and verified working alone, but `faiss` + `torch` + `transformers` + `pandas`/`sklearn` + `datasets` imported together caused a hard access-violation crash (`0xC0000005`). Bisected the cause to a DLL/ABI conflict among pip-built Windows wheels (not a numpy-version issue — tried numpy 2.4.6, 2.2.6, 1.26.4, and `KMP_DUPLICATE_LIB_OK`, all failed identically). This combination is required simultaneously by the real pipeline, so it wasn't a tutorial-only problem.
- **Decision: moved primary dev environment to WSL2 Ubuntu 26.04.** Installed WSL2 + Ubuntu, verified GPU passthrough (`nvidia-smi` sees RTX 3050 Ti / 4GB inside WSL). Confirmed the exact previously-crashing import combination works cleanly on Linux.
- Ubuntu 26.04 ships Python 3.14 by default with no PyTorch wheels yet; installed Python 3.11.15 via `uv` instead. Venv created at `~/fyp-venvs/rag-project` (Linux-native filesystem — `venv`/`ensurepip` don't work reliably against the `/mnt/c/...` Windows-mounted drive).
- Installed full package set (torch+cu121, transformers, faiss-cpu, sentence-transformers, bitsandbytes, datasets, streamlit, etc.) in the WSL venv. `requirements.txt` frozen.
- Wrote `src/tutorial_01_embeddings_faiss.py` and `src/tutorial_02_quantized_generation.py` (Week 1–2 exercises, student runs these themselves).
- Created `docs/PROJECT_SPEC.md`, `docs/ARCHITECTURE.md`, this changelog, and root `CLAUDE.md`.
- **Open item:** recent-news topic for the custom domain corpus not yet chosen.
