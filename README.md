# IGP-RAG: Uncertainty-Aware Evidence Pruning for Hallucination-Resistant Retrieval-Augmented Generation

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Streamlit App](https://img.shields.io/badge/Streamlit-Interactive%20UI-FF4B4B.svg)](https://streamlit.io/)
[![HuggingFace Models](https://img.shields.io/badge/%F0%9F%A4%97%20HuggingFace-Qwen2.5--1.5B--Instruct-orange.svg)](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)

**IGP-RAG** is a dual-mechanism framework designed to suppress hallucinations and eliminate distractor noise in Retrieval-Augmented Generation (RAG) systems. It bridges generator-utility context filtering with internal predictive uncertainty estimation:

1. **Information Gain Pruning (IGP):** Evaluates retrieved passages against the generator's decisiveness using a single-forward-pass next-token Shannon entropy delta, eliminating prompt length bias and discarding uninformative distractors before generation.
2. **Internal Uncertainty Quantification:** Combines predictive token entropy, measured at the start of the answer, with a two-sample low-temperature consistency check into a unified confidence score.
3. **Calibrated Confidence Gating & Adaptive Regeneration:** With a threshold set by ROC curve analysis ($\tau = 0.85$, $s_e = 3.3$, revised 2026-10-12), the system flags low-confidence answers and can optionally retry once, adding the next-ranked chunks IGP had already scored.

---

## Architecture Overview

```
                        ┌─────────────────────────────────────────────────────────────┐
                        │                   1. Ingestion & Indexing                   │
                        │   Multi-Format Loader (.txt, .docx, .pdf) ──► Chunker       │
                        │   all-MiniLM-L6-v2 Embeddings ──► FAISS (IndexFlatIP)       │
                        └──────────────────────────────┬──────────────────────────────┘
                                                       │
                                                       ▼
                        ┌─────────────────────────────────────────────────────────────┐
                        │                   2. Retrieval & Pruning                    │
                        │   Dense Retrieval: Top-k candidates (k_retrieve = 10)       │
                        │   Information Gain Pruning: Next-token entropy delta        │
                        │   Pruned Budget: Retains top keep_k = 3 chunks (70% savings)│
                        └──────────────────────────────┬──────────────────────────────┘
                                                       │
                                                       ▼
                        ┌─────────────────────────────────────────────────────────────┐
                        │             3. Generation & Uncertainty Scoring             │
                        │   Qwen2.5-1.5B-Instruct Generation (Native FP16)            │
                        │   Token Predictive Entropy (H) + 2-Sample Consistency (C)   │
                        │   Combined Score = 0.7 * (1 - H / 6.6) + 0.3 * C            │
                        └──────────────────────────────┬──────────────────────────────┘
                                                       │
                                ┌──────────────────────┴──────────────────────┐
                                │                                             │
                       Score >= 0.85                                     Score < 0.85
                                │                                             │
                                ▼                                             ▼
                        [Confident Output]                            [Flagged / Low Confidence]
                                                                              │
                                                                   Regen Loop Enabled?
                                                                      │              │
                                                                     Yes             No
                                                                      │              │
                                                                      ▼              ▼
                                                       ┌────────────────────────┐ [Low-Confidence Output]
                                                       │ 4. Adaptive Retry Loop │
                                                       │ Expand k: 10 -> 20     │
                                                       │ IGP Re-pruning to k=3  │
                                                       │ Keep retry if score >  │
                                                       │ Max 1 retry attempt    │
                                                       └────────────────────────┘
```

---

## Empirical Benchmark & Calibration Results

Evaluated on a multi-entity benchmark corpus ($N = 36$ chunks across 5 corporate entities with confusable and contradictory facts, plus gross distractors and 20 out-of-corpus hallucination traps):

| Parameter | Calibrated Value | Methodology & Justification |
| :--- | :--- | :--- |
| **$k_{\text{retrieve}}$** | **`10`** | **100% Ground-Truth Recall@k** (30/30 answerable queries). Fetches 27.8% of the corpus with zero evidence loss. |
| **$k_{\text{keep}}$** | **`3`** | **Peak Confidence Separation ($\Delta = 0.0624$)** between answerable and unanswerable queries, lowest predictive entropy ($0.1059$), and 70% context reduction ($10 \rightarrow 3$). |
| **$\tau$ (Threshold)** | **`0.85`** | Youden's J on the calibration split of the four-article news evaluation (2026-10-12). Was `0.82` for the earlier score. |
| **$s_e$ (Entropy Scale)** | **`3.3`** | Normalizes answer-start entropy (typically 0.3 to 4) so typical scores sit near 0.8. Was `0.16` for the earlier whole-answer entropy. |
| **Inference Latency** | **$\sim 1.5\text{--}2.5\text{s}$** | Optimized via native `torch.float16` (`device_map="cuda"`) on T4 GPUs. `max_new_tokens` is 150 (60 cut answers off mid-word). |

---

## Repository Structure

```
.
├── backend/                       # Active implementation and evaluation suite
│   ├── app.py                     # Interactive Streamlit Web Application
│   ├── cli.py                     # Typer / Rich Command-Line Interface
│   ├── api.py                     # HTTP API for the React frontend
│   ├── src/                       # Core pipeline modules
│   │   ├── chunker.py             # Stage 1: Sliding-window chunker
│   │   ├── embedder.py            # Stage 2: all-MiniLM-L6-v2 + FAISS indexing
│   │   ├── retriever.py           # Stage 3: Dense vector top-k retriever
│   │   ├── pruner.py              # Stage 4: Information Gain Pruning (Entropy Delta)
│   │   ├── generator.py           # Stage 5: Qwen2.5-1.5B generation + uncertainty
│   │   ├── pipeline.py            # End-to-end pipeline & regeneration loop
│   │   └── loaders.py             # Ingestion loader (.txt, .docx, .pdf)
│   ├── eval_calibration.py        # ROC curve calibration script
│   ├── eval_k_sweep.py            # Empirical k_retrieve & k_keep parameter sweep script
│   ├── IGP_RAG_Calibration.ipynb  # Interactive threshold calibration notebook
│   ├── IGP_RAG_KSweep_1.ipynb     # Empirical k-sweep analysis notebook
│   ├── IGP_RAG_KSweep_2.ipynb     # Extended sweep & publication figure notebook
│   ├── k_sweep_results_1.json     # Empirical sweep output data
│   ├── k_sweep_results_2.pdf      # Visualized parameter sweep plots
│   └── README.md                  # Backend setup and execution guide
│
├── docs/                          # Core project specifications and research logs
│   ├── ARCHITECTURE.md            # Detailed system design, mathematical formulas, and algorithms
│   ├── PROJECT_SPEC.md            # Requirements, research scope, and evaluation plan
│   ├── LITERATURE_REVIEW.md       # 17-paper literature review and novelty positioning
│   ├── CHANGELOG.md               # Chronological project history and milestone log
│   └── SETUP_AND_TESTING.md       # Environment setup and testing reference
│
├── frontend/                      # React chat UI (Vite + Tailwind), talks to backend/api.py
├── indexes/                       # Serialized FAISS indices and indexed chunk metadata
├── data/                          # Raw, processed, and evaluation QA benchmark data
└── report/                        # IEEE Access paper drafts and presentation assets
```

---

## Quickstart

### 1. Installation

Clone the repository and set up a Python virtual environment (Python 3.10 or 3.11 recommended):

```bash
git clone https://github.com/Kailash-Murali/project-I.git
cd "project-I/project/backend"

# Windows PowerShell
python -m venv venv
.\venv\Scripts\activate

# Linux / WSL2
python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Run the Interactive Streamlit Web UI

```bash
streamlit run app.py
```
Open `http://localhost:8501` to access:
- **Interactive Retrieval & Pruning Inspector:** View retrieved chunks with color-coded **KEPT** vs. **PRUNED** badges and individual IGP utility scores.
- **Answer & Uncertainty Gauges:** Live predictive entropy, sample consistency, and confidence rating.
- **Sequential Regeneration Comparison:** Observe the initial poor response side-by-side with the improved regenerated response when confidence falls below $\tau = 0.85$.
- **Custom Document Ingestion:** Drag and drop custom `.txt`, `.docx`, or `.pdf` files to index on the fly.

### 3. Run the React Frontend

```bash
# in backend/ (WSL2 venv)
python api.py                 # API on http://localhost:8000

# in frontend/ (Windows, Node 22)
npm install && npm run dev    # page on http://localhost:8443
```
Ask a question, attach documents to index them, and switch between **Compare**, **IGP pruned** and **Baseline**. Each answer shows its confidence score and the evidence that was kept or pruned. Full steps, including a one-process demo mode: `docs/SETUP_AND_TESTING.md` section 4.

### 4. Run via Command-Line Interface (CLI)

```bash
# Query with calibrated treatment (IGP Pruning, k_retrieve=10, k_keep=3)
python cli.py ask "What is the CTC offered by Kinaxis?"

# Query with Confidence-Gated Regeneration enabled
python cli.py ask "What are the specific perks offered by Kinaxis?" --enable-regen

# Query naive baseline without pruning
python cli.py ask "What is the CTC offered by Kinaxis?" --no-prune

# Ingest new external documents
python cli.py index --file "path/to/document.pdf"
```

---

## Documentation Index

- [**System Architecture & Algorithms**](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/docs/ARCHITECTURE.md): Mathematical formulations for IGP entropy deltas, uncertainty quantification, and regeneration logic.
- [**Project Specification**](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/docs/PROJECT_SPEC.md): Research scope, evaluation metrics, and implementation timeline.
- [**Literature Review**](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/docs/LITERATURE_REVIEW.md): 17-paper comparative analysis positioning IGP-RAG against HAARAG, PruningRAG, and semantic entropy baselines.
- [**Backend Quickstart & Execution Guide**](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/README.md): Detailed CLI options, Streamlit usage, and Colab GPU instructions.
- [**Changelog**](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/docs/CHANGELOG.md): Complete chronological record of design choices, bug fixes, and experimental runs.
