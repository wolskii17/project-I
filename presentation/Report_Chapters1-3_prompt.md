# Task for you (new Claude session)

Generate a formal academic project report — **Chapters 1 through 3 plus preliminary pages** — for a college final-year engineering project, from the content in this file alone. You have **no access** to the team's codebase or prior conversations. Do not invent or omit facts from the content given below; you may expand explanations in your own words for readability, but stay strictly consistent with the facts given.

This report is being prepared for a panel review ("Review 2") at an Indian engineering college (VIT Chennai, SCOPE, course BCSE497J Project I). The official rubric line this report is being written against is: *"Preliminary report quality, presentation and response to questions — well-structured report covering Chapters 1–3 at the expected stage."* Chapters 4 (Implementation & Results) and 5 (Conclusion & Future Work) are **not** part of this deliverable — do not write them; the project has planning/design complete but implementation has not started yet, so there are no results to report.

## Deliverable — a single Word document (.docx)

Build it with **python-docx** (install if missing) so it's a real, editable, formally-formatted academic document — not an HTML/PDF export. If `python-docx` genuinely isn't available and can't be installed, fall back to Pandoc producing a `.docx` from Markdown (`pandoc report.md -o report.docx --toc`), but python-docx is strongly preferred for full control over formatting.

Save it as `Project_Report_Chapters1-3.docx`.

### Required formatting (standard Indian engineering-college report conventions — follow exactly)
- **Font:** Times New Roman throughout. Body text 12pt. Chapter titles 16pt bold, centered. Section headings (e.g. "1.1 Background") 14pt bold, left-aligned. Subsection headings (e.g. "1.1.1") 13pt bold italic, left-aligned.
- **Spacing:** 1.5 line spacing for body text. Paragraphs justified, not left-ragged.
- **Margins:** 1 inch on all sides (or 1.5 inch on the left if the document will be spiral/hard-bound — use 1.5" left, 1" others, since that's the more common convention for submitted reports).
- **Page numbers:** bottom-center, starting from Chapter 1 (preliminary pages before it conventionally use lowercase roman numerals i, ii, iii… — use that convention).
- **Every chapter starts on a new page.** Section numbering: `1.`, `1.1`, `1.1.1` style, consistent throughout.
- **Figures and tables:** numbered per chapter (e.g. "Figure 3.1", "Table 2.1"), with a caption below figures and above tables, in a smaller (11pt) font. Include a "List of Figures" and "List of Tables" page in the preliminary pages listing every figure/table with its page number.
- **Citations:** **IEEE numbered style** — inline citations as `[1]`, `[2]`, etc. matching the numbered reference list at the exact end of the document (even though this document only covers Chapters 1–3, include the full reference list at the end since Chapter 2 cites from it — do not omit it). Reference list formatted IEEE-style: `[n] Author(s), "Title," Source, Year.`
- **Tone:** formal academic register throughout — third person or "the proposed system" framing preferred over casual first-person "we/our" where natural, though "the team" / "this project" is fine. Avoid contractions, avoid casual phrasing. This is a formal submitted document, not a slide deck or a conversational explainer.

### Preliminary pages to include, in this order
1. **Title page** — centered, containing (use these exact placeholders where real values aren't given below): Project title (given below), "A Project Report submitted in partial fulfilment of the requirements for the course BCSE497J – Project I", Bachelor of Technology in Computer Science and Engineering, submitted by `[Student Name 1] – [Register Number 1]` and `[Student Name 2] – [Register Number 2]`, under the guidance of `[Guide Name, Designation]`, "School of Computer Science and Engineering (SCOPE)", "Vellore Institute of Technology, Chennai", month/year `[Month Year]`.
2. **Bonafide Certificate** — standard boilerplate certificate text stating this is bonafide work carried out by the named students under the named guide, with signature lines for the guide and a space for the HoD/Dean, leave names as the same placeholders as the title page.
3. **Declaration** — standard boilerplate declaration that the work is original, has not been submitted elsewhere, with signature lines for both students and the date/place as placeholders.
4. **Acknowledgement** — a short (150–200 word) generic acknowledgement paragraph thanking the guide, the department, and family/peers — written in a natural, humble academic tone, with placeholder names in brackets.
5. **Abstract** — a ~250-word abstract summarizing the whole project (background, problem, proposed approach, expected contribution) — use the Executive Summary content from Chapter 1 content below as the basis, condensed.
6. **Table of Contents** — auto-generated from the heading styles (use python-docx heading styles consistently so a TOC field can be inserted, or build a manual TOC listing chapters/sections/preliminary pages with page number placeholders).
7. **List of Figures**, **List of Tables**, **List of Abbreviations** (compile the abbreviations list from the glossary/acronym terms used throughout — RAG, FAISS, LLM, IGP, ECE, NDCG, ROC, MFCC is not relevant here — use terms that actually appear in this report: RAG, IGP, LLM, FAISS, ECE, ROC, NDCG, VRAM, GPU, API, SQuAD, F1, EM).

---

# CONTENT — Chapter 1, Chapter 2, Chapter 3

Use the structure and content below directly. Where the brief only gives bullet facts, expand them into properly written academic prose (multiple full sentences/paragraphs, not bullet lists — engineering reports use bullet lists sparingly, mainly for enumerated objectives or lists of tools, not as the primary explanatory mode). Convert every inline paper reference below into the matching IEEE `[n]` citation using the numbered reference list at the very end of this file.

## Project title (use exactly)
**Uncertainty-Aware Evidence Pruning for Hallucination-Resistant Retrieval-Augmented Generation**

---

## CHAPTER 1 — INTRODUCTION

### 1.1 Background and Motivation
Write ~2–3 paragraphs covering: Large Language Models (LLMs) generate text by predicting the most statistically likely next token given prior context; they have no mechanism to look up verified facts, and their knowledge is frozen at the point their training data was collected. Retrieval-Augmented Generation (RAG) addresses this by retrieving relevant text passages from an external document collection at query time and supplying them to the model as additional context before it generates an answer, allowing the system to ground its response in current, verifiable text rather than solely on memorized training knowledge.

Despite this improvement, RAG systems retain two significant weaknesses that motivate this project. First, standard RAG pipelines retrieve the top-N passages ranked purely by embedding similarity to the query and supply all of them to the generator; however, passages that are topically similar to a query are not necessarily useful for answering it, and research has shown that retrieval-relevance metrics such as NDCG (Normalized Discounted Cumulative Gain) correlate weakly — and sometimes negatively — with actual downstream answer quality once multiple passages are injected into the generation context [1], [16]. Redundant, tangential, or mutually conflicting passages can measurably degrade answer quality rather than improve it. Second, even when a RAG system is supplied with reasonably good evidence, the generator may misinterpret it, extrapolate beyond what the evidence supports, or default back to potentially outdated or incorrect knowledge acquired during training — a phenomenon broadly termed "hallucination." Standard RAG architectures possess no internal mechanism to detect when this has occurred; the system produces an answer with the same fluent, confident tone regardless of whether the answer is well-grounded in the retrieved evidence or not.

This project is motivated by the observation that these two weaknesses are related: if the evidence supplied to the generator is of poor or inconsistent utility, the generator is more likely to produce ungrounded, potentially hallucinated output. The project accordingly investigates whether addressing the first weakness — through a principled, generator-utility-based evidence-pruning mechanism — has a measurable effect on the second, specifically on the rate at which an internal, model-derived uncertainty signal flags a generated answer as unreliable.

### 1.2 Problem Statement
Write this as a clearly delineated problem statement paragraph, then a boxed/highlighted one-line formal statement:

> The population of use cases for which Retrieval-Augmented Generation systems are most valuable — those requiring grounding in current, specific, or specialized information — are also the use cases most exposed to the consequences of undetected hallucination, since users in these contexts have limited ability to independently verify system outputs. Existing RAG systems retrieve evidence using similarity-based ranking, which is only weakly correlated with the evidence's actual utility to the generator, and possess no principled mechanism for signalling when the generator's output is likely ungrounded. This project addresses the following formal research question:

**"Does generator-utility-based evidence pruning — specifically, Information Gain Pruning — measurably reduce the rate at which an internal, model-derived uncertainty signal flags a Retrieval-Augmented Generation system's answers, when evaluated as a controlled, causal before-and-after comparison?"**

### 1.3 Objectives
Present as a numbered list (this is an appropriate place for a list in an academic report):
1. To design and implement a baseline Retrieval-Augmented Generation pipeline comprising document chunking, embedding-based indexing, similarity-based retrieval, and answer generation.
2. To implement an evidence-pruning module based on Information Gain Pruning, adapted for feasible computation on constrained (4GB VRAM) local hardware, that scores retrieved passages by their measured effect on generator decisiveness rather than by similarity to the query.
3. To implement an internal confidence/uncertainty signal, combining token-level predictive entropy and a two-sample generation-consistency check, adapted from attention-divergence-based hallucination-detection methods, to flag generated answers likely to be unreliable.
4. To establish a principled, calibration-based threshold for the confidence signal, derived independently of the experimental comparison to preserve its validity as a causal test.
5. To conduct a controlled comparative evaluation of the system with and without evidence pruning across a held-out evaluation set of approximately 250–350 question–answer pairs, measuring answer accuracy, hallucination-flag rate, calibration quality, and computational cost.

### 1.4 Scope
Explain: the project's scope is deliberately bounded to keep the causal claim in the problem statement testable within the project timeline (through November 2026) and the available hardware (a single laptop with an RTX 3050 Ti GPU, 4GB VRAM, no fine-tuning of large models, quantized 1–1.5 billion parameter models only). Explicitly state what is **in scope**: baseline and pruned RAG pipelines; evidence pruning via a compute-adapted Information Gain Pruning method; an internal confidence signal via entropy and consistency checking; a calibration-based thresholding procedure; evaluation on a combination of public benchmark data (SQuAD, TriviaQA) and a hand-constructed domain-specific evaluation set. Explicitly state what is **out of scope**: fine-tuning of any language model; an automatic answer-regeneration loop triggered by low confidence (a deliberate design decision, discussed fully in Chapter 3); reproduction of the full attention-matrix-based hallucination-detection method from the literature (a lighter-weight proxy is used instead, and this substitution is documented explicitly rather than left implicit); use of any private, proprietary, or institutionally-restricted data sources.

### 1.5 Expected Outcomes
Write 1 paragraph plus a short list: a working, evaluable RAG pipeline supporting both a baseline (unpruned) and treatment (pruned) mode; a quantified comparison of hallucination-flag rate between the two modes across a shared evaluation set; a calibration analysis (reliability diagram and Expected Calibration Error) demonstrating whether the confidence signal is meaningfully correlated with actual answer correctness; and a documented, reproducible methodology suitable for inclusion in the final project report and defence.

### 1.6 Organization of the Report
Standard paragraph: "The remainder of this report is organized as follows. Chapter 2 presents a review of relevant literature across evidence pruning and context compression in Retrieval-Augmented Generation, hallucination detection through internal model signals, and closely related prior systems, and identifies the specific gap this project addresses. Chapter 3 presents the proposed methodology and system design, including the overall system architecture, the evidence-pruning and confidence-scoring modules, the threshold-calibration procedure, and the tools, technologies, and datasets employed."

---

## CHAPTER 2 — LITERATURE REVIEW

### 2.1 Introduction
One paragraph: state that a review of seventeen papers was conducted, spanning three thematic areas relevant to the project — evidence pruning and context compression in Retrieval-Augmented Generation, hallucination detection through internal model signals, and closely related retrieval-augmented systems — and that this review both grounds the proposed methodology and establishes the project's novelty relative to existing work.

### 2.2 Evidence Pruning and Context Compression in RAG
Write this as connected academic prose (not a table yet — the table comes in 2.4), citing each paper with its IEEE number, covering:
- Song et al. [1] (Information Gain Pruning) — their central finding that retrieval-relevance metrics correlate weakly with downstream answer quality, and their generator-utility scoring method; state explicitly that this is the method adapted for the proposed system's pruning stage.
- AttentionRAG [8] — attention-guided pruning achieving up to 6.3× context compression, as independent corroboration that generator-internal signals outperform retriever-side similarity for deciding what evidence to keep.
- MacRAG [9] — adaptive multi-scale compression varying with query complexity, motivating the planned ablation on pruning aggressiveness.
- XProvence [10] — near-zero-latency context pruning, relevant to the computational-cost constraints of this project.
- The performance-driven context-compression paper [11] — argues compression should be driven by downstream task performance rather than fixed heuristics, a thesis shared by the proposed pruning method.
- LLMLingua-2 [12] and LongLLMLingua [13] — token-level prompt compression, presented as a contrasting granularity to the whole-passage pruning approach used in this project.
- PruningRAG [14] — multi-source knowledge pruning evaluated via an external LLM judge; introduced here and discussed further as a closely related system in 2.5.

### 2.3 Hallucination Detection via Internal Model Signals
Similarly, in connected prose:
- van Dijk [2] (attention-divergence signals) — the base method for the proposed confidence signal; explain its mechanism (KL-divergence between attention-head distributions and a uniform reference, fed to a logistic regression probe) and that this project substitutes a computationally lighter proxy (token-level entropy and two-sample consistency) for the full attention-hook extraction, for feasibility on constrained hardware.
- Farquhar et al. [3] (semantic entropy, published in *Nature*) — the foundational internal-uncertainty method that van Dijk's approach itself extends; establishes that clustering multiple sampled generations by meaning and measuring entropy over the resulting clusters is an effective, label-free hallucination indicator.
- Kuhn et al. [4] — the semantic-clustering-by-entailment method underlying the above, justifying the proposed system's use of embedding-based semantic similarity (rather than exact string matching) when comparing two generated answers for consistency.
- Kossen et al. [5] (Semantic Entropy Probes) — demonstrates that semantic entropy can be approximated from a single generation's hidden states rather than requiring multiple full generations, at much lower computational cost, directly supporting this project's own cost-adapted design philosophy.
- A benchmarking survey of black-box, white-box, judge-based, and ensemble uncertainty-quantification methods [6], used to justify the specific combination of signals (entropy and consistency) selected for this project as drawn from a well-established methodological family rather than an ad hoc construction.
- A comprehensive 2025 survey of LLM hallucination detection and mitigation methods [7], used to confirm the completeness of the literature search.

### 2.4 Comparison of Existing Approaches
Insert a formal table (Table 2.1) comparing the two systems closest to this project in overall structure:

**Table 2.1: Comparison of the proposed system with the two most closely related prior systems**

| Dimension | HAARAG [15] | PruningRAG [14] | Proposed System |
|---|---|---|---|
| Evidence-pruning basis | Cosine-similarity threshold | Multi-source, coarse-then-fine selection | Generator-utility (Information Gain Pruning) |
| Hallucination/confidence signal | Answer–context embedding similarity | External LLM judge (GPT-3.5) | Internal model signal: token entropy and two-sample consistency |
| Response to low confidence | Automatic retrieval expansion and answer regeneration | Not applicable (post-hoc evaluation only) | Flags the answer; no automatic regeneration |
| Core evaluation question | Does alignment-triggered regeneration improve answer quality? | Does multi-source pruning reduce judge-rated hallucination? | Does evidence pruning reduce the flag rate of an internal uncertainty signal? |

Following the table, write a paragraph explaining HAARAG [15] and PruningRAG [14] individually (their mechanisms, as described in the base project content the user provided in earlier work — see the summary below), and RE-RAG [17], which is cited as independent empirical support for the premise that similarity-ranked retrieval conflates topical relevance with actual answer utility.

**HAARAG** [15]: computes a pre-generation retrieval-confidence score as the average cosine similarity of the top-k retrieved chunks, and a post-generation evidence-alignment score as the cosine similarity between the generated answer's embedding and the retrieved context's embedding; when the alignment score is low, the system automatically expands retrieval and regenerates the answer.

**PruningRAG** [14]: prunes candidate evidence across multiple knowledge sources (web pages, structured APIs, and the language model's own parametric memory) using a coarse-then-fine pruning strategy, and evaluates resulting hallucination using an external large language model acting as a judge, rather than a signal internal to the generating model itself.

### 2.5 Identified Research Gap
Write 2–3 paragraphs (this is the most important section of the chapter — write it carefully):

Explain that both HAARAG [15] and PruningRAG [14] were identified as sufficiently close to the originally-conceived project scope to require an explicit differentiation, rather than a superficial reframing. The overlap with HAARAG in particular lies in overall pipeline shape — both employ a pre-generation evidence check paired with a post-generation reliability check — but the two systems differ at every mechanistic level: HAARAG's checks rely on surface-level embedding similarity at both stages, whereas the proposed system's pruning mechanism is generator-utility-based (following Song et al. [1]) and its confidence signal is derived from the generating model's own internal computation (following van Dijk [2]) rather than from external embedding comparison.

A further, deliberate point of differentiation is the decision not to implement an automatic regeneration loop triggered by low confidence, unlike HAARAG. This is presented as a scope decision rather than a limitation: were regeneration included, any observed change in answer quality between the pruned and unpruned conditions could not be unambiguously attributed to pruning alone, since regeneration itself is a confound. Omitting it preserves the evaluation as a single-variable, causal comparison.

Conclude with the explicit statement of novelty: no paper identified in the literature review evaluates the specific causal claim this project investigates — namely, whether a generator-utility-based pruning mechanism measurably reduces the flag rate of an internal, model-derived confidence signal, under a controlled before-and-after experimental design.

---

## CHAPTER 3 — METHODOLOGY / SYSTEM DESIGN

### 3.1 Overview of Proposed Methodology
One paragraph: the proposed system is structured as a five-stage pipeline executed per user question, with the fourth stage (evidence pruning) conditionally active depending on experimental condition, enabling a direct baseline-versus-treatment comparison using an otherwise identical pipeline.

### 3.2 System Architecture
Present the following as **Figure 3.1**, described in text and rendered as a labeled block diagram (build this as a real inserted diagram — e.g. using python-docx's drawing/shape support, or a cleanly-formatted monospaced text-block diagram as a fallback if diagram shapes aren't practical to generate programmatically):

```
Question
   |
   v
[1] Chunking  --(offline, on source documents)-->  overlapping text passages
   |
   v
[2] Embedding + Indexing  -->  vector representations stored in a FAISS index
   |
   v
[3] Retrieval  -->  top-N candidate passages by cosine similarity
   |
   v
[4] Evidence Pruning (Information Gain Pruning)  -- SKIPPED in baseline condition --
   |
   v
[5] Generation + Confidence Scoring  -->  final answer + confidence flag
```

Explain in prose: during evaluation, every question in the evaluation set is processed twice — once with Stage 4 skipped (the baseline condition, in which the top-N retrieved passages are passed directly to Stage 5) and once with Stage 4 active (the treatment condition). Because Stages 1, 2, 3, and 5 are held identical between the two runs, any difference in the Stage 5 confidence-flag rate between the two conditions can be attributed specifically to the pruning step, supporting the causal interpretation of the core experimental result.

### 3.3 Module Description
Present as a formal table (**Table 3.1**):

| Module | Responsibility |
|---|---|
| Chunking module | Splits source documents into overlapping text passages of approximately 200–400 words each |
| Embedding and indexing module | Converts text passages into dense vector embeddings and constructs a searchable FAISS index |
| Retrieval module | Given a question, retrieves the top-N candidate passages by cosine similarity |
| Evidence-pruning module | Scores each retrieved candidate by its measured contribution to generator decisiveness (Information Gain Pruning, described in 3.4.1) and retains only the highest-scoring candidates |
| Generation and confidence-scoring module | Generates the final answer from the (pruned or unpruned) retrieved evidence, and computes an internal confidence score for the generated answer (described in 3.4.2) |
| Evaluation harness | Executes the full pipeline under both baseline and treatment conditions across the evaluation set, recording accuracy, flag rate, calibration, and latency metrics |

### 3.4 Algorithms and Workflow

#### 3.4.1 Evidence Pruning — Information Gain Pruning (Compute-Adapted)
Explain that the original Information Gain Pruning method proposed by Song et al. [1] evaluates generator utility across combinations (subsets) of candidate passages, which is computationally prohibitive under the project's hardware constraints (a single GPU with 4GB of video memory). The proposed system instead adopts a single-passage marginal-scoring adaptation, presented as the following algorithm:

> **Algorithm 3.1 — Single-Chunk Marginal Information Gain Pruning**
> 1. Given a question and N retrieved candidate passages, generate a short draft answer (capped at approximately 20 tokens) using no supporting context; record the mean per-token log-probability of this generation as `conf_none`.
> 2. For each candidate passage `i` (1 ≤ i ≤ N), generate a short draft answer using only that passage as context; record the mean per-token log-probability as `conf_chunk_i`.
> 3. Compute the information-gain score for each candidate: `info_gain_i = conf_chunk_i − conf_none`.
> 4. Rank all candidates by `info_gain_i` in descending order; retain the top-K candidates (or all candidates with strictly positive information gain), and discard the remainder.
> 5. Provide only the retained passages, concatenated, as context to the final answer-generation step.

Note that Steps 1–2 are computationally independent across candidates and are batched into a single generation call for efficiency; per-token log-probabilities are obtained via the `output_scores` and `return_dict_in_generate` options of the HuggingFace `transformers` `generate()` function.

#### 3.4.2 Confidence Signal — Entropy and Consistency (Adapted from Attention-Divergence Probing)
Explain that the confidence signal comprises two components combined into a single score:

> **(a) Token-level predictive entropy** — the mean entropy (equivalently, the negative mean log-probability) of the tokens in the final generated answer, computed from the same generation call that produces the answer.
>
> **(b) Two-sample low-temperature consistency** — the answer is generated a second time at a low, non-zero sampling temperature; both generations are embedded and their cosine similarity is computed. A low similarity between the two samples — indicating the model produced meaningfully different answers under near-deterministic sampling — is treated as an independent indicator of uncertainty.

The two components are combined as:

`confidence = 0.5 × normalized(mean_token_logprob) + 0.5 × cosine_similarity(answer₁, answer₂)`

An answer is flagged as likely unreliable if its confidence score falls below a threshold determined by the calibration procedure described in 3.4.3. The equal weighting is treated as an initial value, to be revisited once empirical calibration data is available, rather than a fixed design commitment.

#### 3.4.3 Threshold Calibration Procedure
Present as a numbered procedure:
1. A calibration subset comprising approximately 15–20% of the evaluation set is reserved and excluded from the final baseline-versus-treatment comparison.
2. The baseline (unpruned) pipeline is run on the calibration subset only; for each question, the confidence score and the ground-truth correctness of the generated answer are recorded.
3. A threshold is selected using the calibration data by one of two methods: (i) maximizing the Youden's J statistic (sensitivity + specificity − 1) across candidate thresholds derived from a Receiver Operating Characteristic (ROC) analysis, or (ii) fixing a target false-flag rate (the proportion of correct answers incorrectly flagged) and selecting the threshold that achieves it.
4. The selected threshold is frozen and applied without modification to both the baseline and treatment pipelines when evaluated on the remaining (non-calibration) portion of the evaluation set. The threshold is not re-selected after treatment-condition results are observed, preserving the validity of the flag-rate comparison as a causal measurement.
5. Calibration quality is additionally reported via a reliability diagram and the Expected Calibration Error (ECE) computed on the calibration subset.

### 3.5 Tools, Technologies, and Datasets

**Table 3.2 — Tools and Technologies**

| Category | Selection |
|---|---|
| Programming language | Python 3.11 |
| Local language model | Qwen2.5-1.5B-Instruct (4-bit quantized); Llama-3.2-1B-Instruct as an alternative |
| Quantization library | bitsandbytes |
| Embedding model | sentence-transformers, all-MiniLM-L6-v2 (384-dimensional) |
| Vector index | FAISS (faiss-cpu) |
| Document chunking | langchain-text-splitters |
| Evaluation data access | HuggingFace `datasets` library |
| Demonstration interface | Streamlit |
| Supplementary compute | Google Colab (free-tier T4 GPU), used only if a specific computation exceeds local 4GB VRAM capacity |

**Table 3.3 — Evaluation Dataset Composition**

| Source | Approximate size | Purpose |
|---|---|---|
| SQuAD 2.0 / TriviaQA (public benchmark) | 150–200 question–answer pairs | General-domain evaluation; SQuAD 2.0's unanswerable questions additionally test correct abstention behaviour |
| Custom domain corpus (recent-news event) | Part of 80–150 pairs | Hand-constructed pairs from a bounded, recent event postdating the language model's training data, ensuring correct answers can only arise from retrieval rather than memorization |
| Supplementary Wikipedia topic | Remainder of 80–150 pairs | Additional hand-constructed pairs if required to reach the target evaluation-set size |

State that the total target evaluation-set size is approximately 250 to 350 question–answer pairs, and that the custom-corpus pairs are constructed independently by each of the two project members and subsequently cross-verified before use.

### 3.6 Summary
One short closing paragraph: this chapter has presented the proposed five-stage system architecture, the compute-adapted Information Gain Pruning algorithm and internal confidence-signal formulation that constitute the project's principal technical contribution, the calibration procedure by which the confidence-flagging threshold is determined, and the tools, technologies, and evaluation datasets to be used. Implementation and evaluation results are addressed in Chapter 4, which falls outside the scope of the present document.

---

# REFERENCE LIST (IEEE format — include exactly, at the end of the document)

[1] Z. Song, Y. Zhou, X. Kong, J. Jiao, X. Bao, X. You, X. Shi, Y. Zhou, and H. Qi, "Less is More for RAG: Information Gain Pruning for Generator-Aligned Reranking and Evidence Selection," arXiv:2601.17532, 2026.

[2] G. van Dijk, "Detecting Hallucinations in Large Language Models via Internal Attention Divergence Signals," Utrecht University, arXiv:2605.05025, 2026.

[3] S. Farquhar, J. Kossen, L. Kuhn, and Y. Gal, "Detecting hallucinations in large language models using semantic entropy," Nature, vol. 630, pp. 625–630, 2024.

[4] L. Kuhn, Y. Gal, and S. Farquhar, "Semantic Uncertainty: Linguistic Invariances for Uncertainty Estimation in Natural Language Generation," in Proc. ICLR, 2023.

[5] J. Kossen et al., "Semantic Entropy Probes: Robust and Cheap Hallucination Detection in LLMs," arXiv:2406.15927, 2024.

[6] "Uncertainty Quantification for Language Models: A Suite of Black-Box, White-Box, LLM-Judge, and Ensemble Scorers," arXiv:2504.19254, 2025.

[7] "Large Language Models Hallucination: A Comprehensive Survey," arXiv:2510.06265, 2025.

[8] "AttentionRAG: Attention-Guided Context Pruning in Retrieval-Augmented Generation," arXiv:2503.10720, 2025.

[9] "MacRAG: Compress, Slice, and Scale-up for Multi-Scale Adaptive Context RAG," arXiv:2505.06569, 2025.

[10] "XProvence: Zero-Cost Multilingual Context Pruning for Retrieval-Augmented Generation," arXiv:2601.18886, 2026.

[11] "Less Is More: Elevating RAG via Performance-Driven Context Compression," arXiv:2508.19282, 2026.

[12] H. Jiang et al., "LLMLingua-2: Data Distillation for Efficient and Faithful Task-Agnostic Prompt Compression," arXiv:2403.12968, 2024.

[13] H. Jiang et al., "LongLLMLingua: Accelerating and Enhancing LLMs in Long Context Scenarios via Prompt Compression," arXiv:2310.06839, 2023.

[14] S. Yu et al., "Multi-Source Knowledge Pruning for Retrieval-Augmented Generation: A Benchmark and Empirical Study," in Proc. ACM CIKM, arXiv:2409.13694, 2025.

[15] Annapurna and Santhosha, "Hallucination-Aware Adaptive Retrieval-Augmented Generation for Knowledge-Grounded Question Answering Systems," IJRTI, vol. 11, no. 3, 2026.

[16] "RE-RAG: Improving Open-Domain QA Performance and Interpretability with Relevance Estimator," in Proc. EMNLP, 2024.

[17] "PruneHal: Reducing Hallucinations in Multimodal Large Language Models through Adaptive KV Cache Pruning," arXiv:2510.19183, 2025. (Reviewed and determined not directly relevant — addresses multimodal/vision hallucination, outside the text-retrieval domain of this project; retained in the list for completeness of the search record.)

---

# Final checklist before you deliver
- [ ] Document is a real, valid `.docx` file, openable in Microsoft Word, with working heading styles.
- [ ] All preliminary pages are present, in the order listed, with placeholder names/dates clearly marked in brackets for the team to fill in.
- [ ] Chapters 1, 2, and 3 are complete, in formal academic prose (not bullet-point-only), with every inline citation matching a real entry in the final reference list.
- [ ] Table 2.1, Table 3.1, Table 3.2, and Table 3.3 are all present as real Word tables.
- [ ] Figure 3.1 (system architecture) is present and captioned.
- [ ] Page numbers, chapter-per-page breaks, and consistent heading styles are all verified by actually opening/inspecting the generated file, not assumed from the build script succeeding.
- [ ] Chapters 4 and 5 are NOT included — this document stops after Chapter 3 and the reference list.
