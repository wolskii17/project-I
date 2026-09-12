# Literature Review

This document is self-contained — it does not depend on `PROJECT_HANDOFF.md`. It is the canonical, full literature review (17 papers) for Review 2 and for the final report's Chapter 2 (Literature/Patent Review). `docs/PROJECT_SPEC.md` §3–4 covers the two base papers and the novelty differentiation in narrative form; this file is the complete reference list behind that narrative — update here first, then keep `PROJECT_SPEC.md` §3–4 in sync if a citation or finding changes.

Compiled 2026-08-19 for Review 2 (rubric requirement: minimum 15 recent papers). All 17 are genuinely relevant — none included solely to hit the count.

## Structure
Three clusters, mapping onto the two technical halves of the project plus the evaluation methodology that ties them together:
- **Cluster A — Evidence pruning & context compression** (8 papers): how the field currently decides what to keep vs. discard from retrieved context.
- **Cluster B — Hallucination detection & uncertainty quantification** (6 papers): how internal model signals are used to detect unreliable generations.
- **Cluster C — RAG evaluation & closest related systems** (3 papers): why retrieval metrics mislead, plus the two systems closest to ours in overall shape.

---

## Cluster A — Evidence pruning & context compression

### Song et al. 2026 — Information Gain Pruning — `arXiv:2601.17532` — **Base paper A**
Shows retrieval-relevance metrics (e.g. NDCG) correlate weakly — sometimes negatively — with downstream QA quality under multi-passage injection. Proposes Information Gain Pruning (IGP): score each candidate passage by how much it increases the generator's own decisiveness/confidence, prune low-utility passages before the final generation call. Reports ~12–20% relative F1 gain while cutting final-stage input tokens ~76–79%, across five QA benchmarks. **This is the pruning mechanism adapted for stage 4 of our pipeline** (see `docs/ARCHITECTURE.md` §2).

### AttentionRAG — `arXiv:2503.10720`
Reformulates the RAG query as a next-token-prediction problem and uses the generator's own attention weights to decide which parts of retrieved context to keep; up to 6.3× context compression with no quality loss. A second, independent line of evidence that pruning should be driven by signals from inside the generator, not the retriever's similarity score.

### MacRAG — `arXiv:2505.06569`
Hierarchical, multi-scale compression pipeline that adapts compression aggressiveness to query complexity. Motivates our own ablation plan (vary pruning aggressiveness K — `docs/PROJECT_SPEC.md` §8, Week 10).

### XProvence — `arXiv:2601.18886`
A pruning model trained to compress RAG context with near-zero added latency, generalizing across 100+ languages via cross-lingual transfer. Evidence that pruning can be made essentially free at inference time — relevant to our cost accounting on 4GB VRAM.

### "Less Is More: Elevating RAG via Performance-Driven Context Compression" — `arXiv:2508.19282`
Argues predefined heuristic compression rules fail because they aren't optimized for what actually helps the generation task — compression should be driven by downstream task performance, not fixed rules. Same "performance/utility over heuristics" thesis as this project's core argument, via a different mechanism (compression vs. our pruning).

### LLMLingua-2 — `arXiv:2403.12968` (Jiang, H. et al., 2024)
Trains a small classifier to predict, token-by-token, whether a token is safe to drop from a prompt without losing meaning. Represents the "compress within a passage" family (token-level), contrasted with IGP's "select whole passages" family (chunk-level) — worth stating explicitly in the report that our pruning operates at chunk granularity, not token granularity.

### LongLLMLingua — `arXiv:2310.06839` (Jiang, H. et al., 2023)
Predecessor to LLMLingua-2, targeting long-context RAG-style prompts; reports up to 21.4% performance improvement with ~4× fewer tokens on NaturalQuestions. Early evidence that fewer-but-better tokens beats more-but-noisier tokens in RAG.

### PruningRAG (Yu et al., 2025) — `arXiv:2409.13694`, ACM CIKM '25 — **Closely related, differentiated (see Cluster C)**
Prunes across multiple knowledge sources (web pages, structured APIs, the LLM's own parametric memory) with coarse-then-fine pruning; measures hallucination via an external LLM judge (GPT-3.5) rather than an internal signal.

---

## Cluster B — Hallucination detection & uncertainty quantification

### van Dijk, G. 2026 — Attention Divergence — `arXiv:2605.05025` — **Base paper B**
Computes the KL-divergence between each attention head's distribution and a uniform reference distribution, feeds these features into a logistic-regression probe; shows this single-pass signal predicts answer correctness competitively with expensive multi-sample methods. Signal concentrates in middle layers, on factual tokens (named entities, numbers). **This is the confidence-signal mechanism adapted for stage 5 of our pipeline** — substituting a cheaper proxy (token entropy/log-prob + 2-sample consistency) for full attention-hook extraction (see `docs/ARCHITECTURE.md` §3).

### Farquhar, S., Kossen, J., Kuhn, L., Gal, Y. 2024 — Semantic Entropy — *Nature*, 630, 625–630 — **Foundational**
Groups multiple sampled answers into meaning-equivalent clusters (via bidirectional entailment), computes Shannon entropy over the cluster distribution ("semantic entropy"). Requires multiple generations per question but no labelled training data. The field's foundational reference; Paper B is explicitly a cheaper single-pass alternative to this.

### Kuhn, L., Gal, Y., Farquhar, S. 2023 — Semantic Uncertainty — ICLR 2023
Direct precursor to the Nature paper — introduces clustering generations by semantic equivalence (not exact string match) before measuring entropy. Establishes why our own consistency check (§3.3) compares generations by embedding cosine similarity rather than exact string match.

### Kossen, J. et al. 2024 — Semantic Entropy Probes — `arXiv:2406.15927`
Shows semantic entropy can be approximated from a single generation's hidden states via a lightweight trained probe, instead of requiring multiple full generations — dramatically cheaper while retaining most of the detection accuracy. Directly validates this project's own "cheap proxy signal" strategy.

### "Uncertainty Quantification for Language Models: A Suite of Black-Box, White-Box, LLM-Judge, and Ensemble Scorers" — `arXiv:2504.19254` (2025)
Systematically benchmarks a wide range of uncertainty-scoring methods, characterizing where each is strong/weak. Reference point for justifying our specific choice of components (token entropy + 2-sample consistency) as a defensible, published-family combination.

### "Large Language Models Hallucination: A Comprehensive Survey" — `arXiv:2510.06265` (2025)
Broad survey of causes, detection methods, and mitigation strategies for LLM hallucination as of late 2025, including the internal-signal detection family this project belongs to. Used to confirm the landscape/taxonomy claims in the literature review and check no closer paper was missed.

---

## Cluster C — RAG evaluation & closest related systems

### HAARAG (Annapurna & Santhosha, 2026) — IJRTI, Vol. 11, Issue 3 — **Closely related, differentiated**
Computes a pre-generation retrieval-confidence score (average cosine similarity of top-k chunks) and a post-generation evidence-alignment score (cosine similarity between answer embedding and context embedding); triggers automatic retrieval expansion and regeneration when alignment is low. **The single closest prior system in overall shape** (pre-generation check + post-generation check in one pipeline). Both signals it uses are surface-level embedding similarity, not internal model uncertainty, and it auto-regenerates, which we deliberately don't. Full differentiation table in `docs/PROJECT_SPEC.md` §4.

### PruningRAG — see Cluster A. Cross-listed here for its role as the second closest related system.

### RE-RAG — EMNLP 2024
Adds a dedicated relevance-estimation component to open-domain QA retrieval; shows top-k-by-similarity retrieval measurably conflates topical relevance with actual answer utility. Independent empirical support for the core premise motivating IGP and this project.

---

## Checked and ruled out (not relevant, no action needed)
**PruneHal — `arXiv:2510.19183`** — "Reducing Hallucinations in Multimodal Large Language Models through Adaptive KV Cache Pruning." About multimodal (image+text) models pruning visual attention tokens during image captioning. Different domain entirely (vision, not text retrieval/RAG).

---

## Comparison table — this project vs. the two closest systems

| Dimension | HAARAG (2026) | PruningRAG (2025) | This project |
|---|---|---|---|
| Pruning basis | Cosine similarity threshold | Multi-source coarse-then-fine | **Generator-utility (IGP)** |
| Confidence signal | Answer↔context embedding similarity | External LLM judge (GPT-3.5) | **Internal: token entropy + 2-sample consistency** |
| On low confidence | Auto-expand retrieval + regenerate | N/A (post-hoc evaluation only) | **Flags the answer; no auto-regeneration** |
| Core experiment | Does alignment-triggered regeneration improve answers? | Does multi-source pruning reduce judge-rated hallucination? | **Does IGP pruning reduce the flag rate of an internal uncertainty signal?** |

Full novelty argument (why no auto-regeneration is a scope decision, not a limitation; the exact experimental claim) is in `docs/PROJECT_SPEC.md` §4 — don't duplicate that reasoning here, this file is the citation reference only.

## Full reference list

1. Song, Z., Zhou, Y., Kong, X., Jiao, J., Bao, X., You, X., Shi, X., Zhou, Y., Qi, H. (2026). Less is More for RAG: Information Gain Pruning for Generator-Aligned Reranking and Evidence Selection. arXiv:2601.17532.
2. van Dijk, G. (2026). Detecting Hallucinations in Large Language Models via Internal Attention Divergence Signals. Utrecht University. arXiv:2605.05025.
3. Farquhar, S., Kossen, J., Kuhn, L., Gal, Y. (2024). Detecting hallucinations in large language models using semantic entropy. Nature, 630, 625–630.
4. Kuhn, L., Gal, Y., Farquhar, S. (2023). Semantic Uncertainty: Linguistic Invariances for Uncertainty Estimation in Natural Language Generation. ICLR 2023.
5. Kossen, J. et al. (2024). Semantic Entropy Probes: Robust and Cheap Hallucination Detection in LLMs. arXiv:2406.15927.
6. Uncertainty Quantification for Language Models: A Suite of Black-Box, White-Box, LLM-Judge, and Ensemble Scorers. (2025). arXiv:2504.19254.
7. Large Language Models Hallucination: A Comprehensive Survey. (2025). arXiv:2510.06265.
8. AttentionRAG: Attention-Guided Context Pruning in Retrieval-Augmented Generation. (2025). arXiv:2503.10720.
9. MacRAG: Compress, Slice, and Scale-up for Multi-Scale Adaptive Context RAG. (2025). arXiv:2505.06569.
10. XProvence: Zero-Cost Multilingual Context Pruning for Retrieval-Augmented Generation. (2026). arXiv:2601.18886.
11. Less Is More: Elevating RAG via Performance-Driven Context Compression. (2026). arXiv:2508.19282.
12. Jiang, H. et al. (2024). LLMLingua-2: Data Distillation for Efficient and Faithful Task-Agnostic Prompt Compression. arXiv:2403.12968.
13. Jiang, H. et al. (2023). LongLLMLingua: Accelerating and Enhancing LLMs in Long Context Scenarios via Prompt Compression. arXiv:2310.06839.
14. Yu, S. et al. (2025). Multi-Source Knowledge Pruning for Retrieval-Augmented Generation: A Benchmark and Empirical Study. ACM CIKM '25. arXiv:2409.13694.
15. Annapurna, Santhosha (2026). Hallucination-Aware Adaptive Retrieval-Augmented Generation for Knowledge-Grounded Question Answering Systems. IJRTI, Vol. 11, Issue 3.
16. RE-RAG: Improving Open-Domain QA Performance and Interpretability with Relevance Estimator. (2024). EMNLP 2024.
17. PruneHal: Reducing Hallucinations in Multimodal Large Language Models through Adaptive KV Cache Pruning. (checked, ruled out). arXiv:2510.19183.

**Before citing in the formal report:** re-verify full author lists, venues, and DOIs against the original sources — this list was compiled for Review 2 prep speed, not final-bibliography precision.
