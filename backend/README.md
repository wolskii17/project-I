# IGP-RAG Backend: Execution & Evaluation Guide

Backend implementation and empirical evaluation suite for **Uncertainty-Aware Evidence Pruning for Hallucination-Resistant Retrieval-Augmented Generation (IGP-RAG)**.

Combines generator-utility-based context pruning (**Information Gain Pruning**, Paper A) with internal uncertainty quantification (**Token Predictive Entropy + 2-Sample Low-Temperature Consistency**, Paper B), featuring a confidence-gated adaptive regeneration loop.

---

## 1. System Architecture

The pipeline processes user queries across five distinct stages:

```
[User Query] ───► [1. Sliding-Window Chunker] ───► [2. Embedder & FAISS Index]
                                                               │
                                                               ▼
[5. Qwen2.5-1.5B Generation & Confidence] ◄─── [4. Information Gain Pruner] ◄─── [3. Dense Retriever]
  - Token Shannon Entropy (H)                    - Single-pass entropy delta         - top_k = 10
  - 2-Sample Consistency (C)                      - Retains top keep_k = 3
  - Combined Score: 0.5(1 - H/s_e) + 0.5(C)
         │
         ├───► If Score >= 0.82 ──► Confident Output
         │
         └───► If Score < 0.82 & Regen Enabled ──► Adaptive Regeneration (Expand to k=20, Re-prune to k=3)
```

### Module Breakdown (`src/`)

- [`src/chunker.py`](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/src/chunker.py): **Stage 1** — Sliding-window text chunking (default 300 words with 50-word overlap).
- [`src/embedder.py`](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/src/embedder.py): **Stage 2** — Dense vector embeddings via `all-MiniLM-L6-v2` and FAISS `IndexFlatIP` (cosine similarity on unit-normalized vectors).
- [`src/retriever.py`](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/src/retriever.py): **Stage 3** — Dense vector similarity search fetching candidate pool ($k_{\text{retrieve}}$).
- [`src/pruner.py`](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/src/pruner.py): **Stage 4 (Core Novelty)** — Information Gain Pruning (IGP). Computes next-token Shannon entropy delta against an uncontextualized prompt in a single forward pass per candidate, eliminating length bias and ranking evidence by generator decisiveness. Retains top $k_{\text{keep}}$ chunks.
- [`src/generator.py`](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/src/generator.py): **Stage 5** — Answer generation with `Qwen/Qwen2.5-1.5B-Instruct` (native FP16 on GPU / FP32 on CPU), next-token predictive entropy, and 2-sample consistency check.
- [`src/pipeline.py`](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/src/pipeline.py): Pipeline orchestrator coordinating retrieval, pruning, confidence scoring, and the adaptive regeneration loop.
- [`src/loaders.py`](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/src/loaders.py): Document ingestion loader supporting `.txt`, `.docx`, and `.pdf` files.

---

## 2. Calibrated Hyperparameters & Empirical Sweep Results

All pipeline defaults reflect empirical results from held-out calibration and two-phase parameter sensitivity sweeps on the multi-entity benchmark corpus ($N = 36$ chunks):

| Parameter | Calibrated Value | Empirical Justification | Source |
| :--- | :--- | :--- | :--- |
| **$k_{\text{retrieve}}$** | **`10`** | **100% Recall@k** (30/30 ground-truth evidence hits). Fetches 27.8% of index with zero recall loss. | `IGP_RAG_KSweep_1.ipynb` |
| **$k_{\text{keep}}$** | **`3`** | **Peak confidence separation ($\Delta = 0.0624$)**, lowest predictive entropy ($0.1059$), 70% prompt context compression ($10 \rightarrow 3$). | `k_sweep_results_1.json` |
| **$\tau$ (Confidence Threshold)** | **`0.82`** | Optimal Youden's J statistic ($J = 0.70$) separating grounded vs. hallucinated outputs. | `eval_calibration_results.json` |
| **$s_e$ (Entropy Scale)** | **`0.16`** | Calibrated to align 90th percentile answerable entropy with 0.5 baseline confidence. | `eval_calibration_results.json` |
| **Regen Pool Multiplier** | **`2.0`** | Expands candidate retrieval pool from $10 \rightarrow 20$ chunks for re-pruning on low confidence. | `ARCHITECTURE.md` §8 |
| **Max New Tokens** | **`60`** | Prevents unprompted step narration / calculation loops while preserving concise factoid generation. | `generator.py` |

---

## 3. Confidence-Gated Adaptive Regeneration Loop

When enabled (`--enable-regen` or checkbox in UI):
1. **Trigger:** Fires if initial answer confidence falls below $\tau = 0.82$.
2. **Evidence Expansion:** Broadens candidate retrieval pool from $top\_k = 10$ to $top\_k \times 2 = 20$ candidates.
3. **Re-Pruning:** IGP re-evaluates all 20 candidates and retains the top $keep\_k = 3$ most informative chunks.
4. **Retry & Selection:** Re-generates with expanded evidence. Retains regenerated answer if `score_retry > score_initial`.
5. **Explainability:** The Streamlit UI displays the initial low-confidence answer alongside its score, followed directly by the regenerated response.
6. **Hard Cap:** Exactly 1 retry per query (no recursive loops, predictable latency).

---

## 4. How to Run

### Environment Setup

#### Native Windows PowerShell
```powershell
cd "C:\Users\Kailash\Desktop\VIT\sem7\Project I\project\backend"
.\venv\Scripts\activate
```

#### WSL2 Ubuntu (Recommended for GPU Passthrough)
```bash
cd ~/fyp-venvs/rag-project
source bin/activate
cd /mnt/c/Users/Kailash/Desktop/VIT/sem7/Project\ I/project/backend
```

> [!NOTE]
> If running on GPU (NVIDIA CUDA), `generator.py` automatically utilizes `torch.float16` (`device_map="cuda"`), reducing inference latency to ~1.5–2.5 seconds per query. On CPU, it gracefully falls back to FP32.

---

### Option A: Interactive Streamlit Web UI

Launch the web application:
```powershell
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

**Features:**
- **Evidence Inspection:** Color-coded badges for **KEPT** (green) vs. **PRUNED** (red) chunks with IGP utility deltas.
- **Answer & Confidence Panel:** Real-time Token Predictive Entropy and 2-Sample Consistency gauges.
- **Sequential Regeneration Comparison:** Side-by-side / sequential view of the poor initial response and the improved regenerated response.
- **Sidebar Controls:** Sliders for $k_{\text{retrieve}}$ (1–36), $k_{\text{keep}}$ (1–36), confidence threshold (0.50–0.99), and regeneration loop toggle.
- **Document Ingestion:** Multi-file drag-and-drop uploader supporting `.txt`, `.docx`, and `.pdf` files.

---

### Option B: Rich CLI Tool

Ask questions directly from your terminal:

```powershell
# 1. Ask using calibrated treatment (IGP Pruning, k_retrieve=10, k_keep=3)
python cli.py ask "What is the CTC offered by Kinaxis?"

# 2. Run with Confidence-Gated Adaptive Regeneration enabled
python cli.py ask "What are the specific perks offered by Kinaxis?" --enable-regen

# 3. Run naive RAG baseline without pruning
python cli.py ask "What is the CTC offered by Kinaxis?" --no-prune

# 4. Custom parameter override
python cli.py ask "What is the CGPA cutoff for TechNova?" --top-k 10 --keep-k 3 --confidence-threshold 0.82 --entropy-scale 0.16

# 5. Index new documents (.txt, .pdf, .docx)
python cli.py index --file "path/to/document.pdf"
```

---

## 5. Evaluation & Sweep Notebooks

The empirical calibration and hyperparameter sweeps are fully reproducible via dedicated scripts and Jupyter notebooks:

| Script / Notebook | Description | Output Artifacts |
| :--- | :--- | :--- |
| [`eval_calibration.py`](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/eval_calibration.py) | 50-query ROC curve calibration script for entropy scale and confidence threshold. | `eval_calibration_results.json` |
| [`IGP_RAG_Calibration.ipynb`](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/IGP_RAG_Calibration.ipynb) | Interactive notebook for ROC curve plotting and Youden's J calibration. | Calibration curves, confusion matrix |
| [`eval_k_sweep.py`](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/eval_k_sweep.py) | Two-phase parameter sweep for $k_{\text{retrieve}} \in [1..36]$ and $k_{\text{keep}} \in [1..5]$. | `k_sweep_results_1.json` |
| [`IGP_RAG_KSweep_1.ipynb`](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/IGP_RAG_KSweep_1.ipynb) | Complete sweep notebook with Recall@k and confidence separation plots. | `k_sweep_results_1.json` |
| [`IGP_RAG_KSweep_2.ipynb`](file:///c:/Users/Kailash/Desktop/VIT/sem7/Project%20I/project/backend/IGP_RAG_KSweep_2.ipynb) | Extended sweep notebook generating publication-ready figures. | `k_sweep_results_2.pdf` |

### Running on Google Colab or Kaggle
1. Upload `IGP_RAG_KSweep_2.ipynb` to Google Colab.
2. Select a **T4 GPU** runtime.
3. Install dependencies:
   ```bash
   !pip install torch transformers sentence-transformers faiss-cpu pypdf python-docx
   ```
4. GPU execution runs in native FP16 (`~1.5s/query`), completing a full 50-query parameter sweep in under 8 minutes.
