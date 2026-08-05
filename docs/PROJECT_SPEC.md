# Project Spec

**Title:** Uncertainty-Aware Evidence Pruning for Hallucination-Resistant Retrieval-Augmented Generation

**One-line:** A RAG system that (a) prunes retrieved evidence using Information Gain Pruning (generator-utility scoring, not similarity thresholds) and (b) computes an internal-signal confidence score (entropy + consistency) on generated answers to flag likely hallucinations — no auto-regeneration loop. Core experiment: does IGP-style pruning reduce the flag rate of this internal confidence signal?

## Team & constraints
- 2-person final-year CSE team. Deadline: functionally complete by **November 2026**.
- Hardware: ASUS TUF Gaming A15, RTX 3050 Ti, **4GB VRAM** — no fine-tuning, 1–1.5B quantized models only.
- Budget: ₹0 — free tools/tiers only (local + Colab free T4 as overflow).
- Near-zero prior ML background on the team — explain concepts plainly, don't assume jargon.
- **Claude acts as tutor/pair-programmer, not sole code author.** The student must understand every part of the code for their viva (defense) and independent debugging. Push back gently on "just do it for me" requests; still be maximally helpful in teaching + writing code together.

## Base papers (use exactly these, don't substitute without telling the user)
- **Paper A (pruning):** Song et al. 2026, "Less is More for RAG: Information Gain Pruning for Generator-Aligned Reranking and Evidence Selection." arXiv:2601.17532.
- **Paper B (confidence signal):** van Dijk 2026, "Detecting Hallucinations in LLMs via Internal Attention Divergence Signals." arXiv:2605.05025. Full attention-divergence extraction is a stretch goal only — required implementation is the cheaper proxy: token-level predictive entropy + 2-sample low-temp consistency check.
- **Background:** Farquhar et al. 2024, "Detecting hallucinations in LLMs using semantic entropy." Nature 630.

## Novelty — already resolved, don't re-litigate
Checked against HAARAG (IJRTI 2026) and PruningRAG (ACM CIKM '25) — both close, both differentiated. Narrowed claim:
1. Pruning = Information Gain Pruning specifically (generator-utility), not similarity-threshold (HAARAG's approach).
2. Confidence signal = internal/model-derived (entropy/consistency), not embedding-similarity alignment (HAARAG's approach).
3. **No automatic regeneration loop** — deliberate scope cut to keep the causal comparison (pruning → flag-rate change) clean.
4. Precise claim: does generator-utility pruning reduce the flag rate of an internal-uncertainty signal, as a controlled before/after comparison. No found paper runs this exact combination.

Only re-open this if the user brings a **new** candidate paper.

## Dataset plan
- **Public benchmark:** SQuAD 2.0 + TriviaQA via HuggingFace `datasets` (~150–200 pairs). SQuAD 2.0 unanswerable questions test abstention.
- **Custom domain corpus:** recent news (last 2–3 months, post-training-cutoff, so answers must come from retrieval not memorization) — primary choice. Niche Wikipedia topic as filler. Target 80–150 hand-written QA pairs, split + cross-checked between teammates. **Recent-news topic not yet chosen** (open item).
- **Total target: ~250–350 QA pairs.**
- Do not suggest college-internal documents — already asked, unavailable.

## Evaluation metrics
- Answer accuracy: EM/F1 + semantic-match check
- Hallucination-flag rate: baseline (no pruning) vs. treatment (with pruning)
- Calibration: reliability plot + Expected Calibration Error (ECE), threshold set via held-out calibration split (see docs/ARCHITECTURE.md)
- Token/latency cost of pruning
- Abstention correctness on SQuAD 2.0 unanswerable subset

## Week-by-week plan (~12 weeks from mid-July 2026)
| Weeks | Milestone |
|---|---|
| 1–2 | Env setup + tutorials (embeddings, FAISS, quantized generation) |
| 3–4 | Baseline RAG pipeline (no pruning/confidence) |
| 3–6 (parallel) | Build eval set |
| 5–6 | Evidence pruning module (IGP) |
| 7–8 | Confidence/hallucination signal |
| 9 | Core experiment: baseline vs. pruned |
| 10 | Ablations, calibration plots |
| 11 | Streamlit demo |
| 12 (early Nov) | Report, slides, defense rehearsal |

## Full original context
The complete handoff document (verbatim first-conversation context, superseded by this file + docs/ARCHITECTURE.md for day-to-day use but kept as the historical record) is at `../PROJECT_HANDOFF.md`.
