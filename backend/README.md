# IGP-RAG: Review 3 Quickstart Guide

## Project Setup & Review 3 Execution

This directory contains the Review 3 implementation of **Uncertainty-Aware Evidence Pruning for Hallucination-Resistant RAG**.

---

### Architecture Components (`src/`)

- `src/chunker.py`: **Stage 1** — Sliding-window text chunking.
- `src/embedder.py`: **Stage 2** — Dense vector embeddings (`all-MiniLM-L6-v2`) and FAISS indexing.
- `src/retriever.py`: **Stage 3** — Dense vector retrieval (`top_k`).
- `src/pruner.py`: **Stage 4 (Core Novelty)** — Information Gain Pruning (IGP) scoring via generator log-probability difference.
- `src/generator.py`: **Stage 5** — Quantized LLM generation (`Qwen/Qwen2.5-1.5B-Instruct`), token predictive entropy, and 2-sample consistency check.
- `src/pipeline.py`: Pipeline orchestrator linking all stages.

---

### How to Run

Open PowerShell or Command Prompt in `project/backend/`:

#### 1. Activate the Virtual Environment
```powershell
cd "C:\Users\Kailash\Desktop\VIT\sem7\Project I\project\backend"
.\venv\Scripts\activate
```

#### 2. Run Review 3 Interactive Streamlit UI
```powershell
streamlit run app.py
```
This opens the web browser at `http://localhost:8501`, showing:
- Evidence Inspection: View retrieved chunks, whether they were **KEPT** or **PRUNED** by IGP, and their utility scores.
- Answer Panel: Generated response from pruned context.
- Uncertainty & Hallucination Gauge: Real-time **Token Entropy** and **Sample Consistency** with High/Low confidence badges.
- Sidebar: Sliders to adjust `top_k`, `keep_k`, toggle IGP on/off (Baseline vs Treatment), and index custom documents.

#### 3. Run Review 3 CLI
```powershell
# Ask a question using IGP pruning (Treatment)
python cli.py ask "What is Information Gain Pruning?"

# Run naive baseline without pruning
python cli.py ask "What is Information Gain Pruning?" --no-prune

# Custom top-k and retention count
python cli.py ask "What is semantic entropy?" --top-k 8 --keep-k 2
```
