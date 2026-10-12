# Project Spec

This document is self-contained — it does not depend on `PROJECT_HANDOFF.md` (that file is a disposable per-session context dump the user maintains separately and may rewrite at any time; nothing here should assume it exists or is current).

## 1. Who the user is and constraints
- Final year CSE (B.E./B.Tech) student, working with **one teammate** (2-person team total).
- Core domain required by mentor: **AI**.
- Mentor's explicit requirement: **no recycled/old project ideas** — wants genuinely current, defensible novelty.
- **Deadline: project must be functionally complete by November 2026.** Planning conversation started July 12, 2026.
- **Hardware:** one team laptop — ASUS TUF Gaming A15 with an **RTX 3050 Ti (4GB VRAM)**. Hard constraint — no fine-tuning of large models, must use quantized small models (1–1.5B params) for anything running locally.
- **Budget: effectively ₹0.** Prefer free tools/free-tier compute (Google Colab free T4 GPU, free/local libraries) only. Small unavoidable costs tolerable but minimized/justified.
- **Team's ML/AI background: near-zero.** Both teammates are learning concepts from scratch (embeddings, RAG, retrieval, uncertainty quantification, etc.). Explain plainly, don't assume jargon is understood, unless the conversation shows otherwise.
- The student explicitly does not want the whole codebase generated for blind copy-paste — they need to understand their own code for viva/defense and independent debugging. **Act as tutor/pair-programmer, not autonomous code generator producing a finished black box.** Push back gently on "just do it for me" asks, but stay maximally helpful in teaching and writing code together.

## 2. The chosen project
**Title:** Uncertainty-Aware Evidence Pruning for Hallucination-Resistant Retrieval-Augmented Generation

**One-line description:** A RAG (Retrieval-Augmented Generation) system that (a) prunes retrieved evidence passages using Information Gain Pruning (generator-utility scoring, not similarity thresholds) instead of plain top-k similarity, and (b) computes a lightweight internal-signal confidence/uncertainty score (entropy + consistency, inspired by attention-divergence probing) on generated answers to flag likely hallucinations — without an automatic regeneration loop. The core experiment tests whether this specific pruning mechanism measurably reduces the flag rate of this specific internal confidence signal — a controlled causal comparison that neither source paper, nor the two closely related papers found during literature review (HAARAG, PruningRAG — see §4), tests in this exact form.

### Why this idea
Arrived at by researching active 2026 arXiv research trends (not generic "top 50 AI projects" listicles — recycled SEO content, exactly what the mentor doesn't want). Four candidate directions were surfaced from real current papers:
1. Lightweight hallucination detection via internal model signals — **chosen, adapted**
2. LLM routing/cascading for cost-aware model selection — not chosen
3. Small-model fine-tuning for agentic tool-calling beating larger models — not chosen (too fine-tuning-heavy for 4GB VRAM + zero ML background)
4. RAG evidence pruning via information gain — **chosen, adapted**

Ideas 1 and 4 were merged into one coherent project rather than done separately, because the combination produces a genuine, defensible research question (does better evidence selection reduce hallucination?) rather than two unrelated demos bolted together.

## 3. The two base research papers
Use these exact citations — do not substitute other papers without telling the user.

### Paper A — Evidence Pruning
**Song, Z., Zhou, Y., Kong, X., Jiao, J., Bao, X., You, X., Shi, X., Zhou, Y., Qi, H. (2026). "Less is More for RAG: Information Gain Pruning for Generator-Aligned Reranking and Evidence Selection." arXiv:2601.17532.**
- Abstract: https://arxiv.org/abs/2601.17532
- PDF: https://arxiv.org/pdf/2601.17532
- Key finding: retrieval relevance metrics (e.g. NDCG) correlate weakly — sometimes negatively — with end-to-end QA quality under multi-passage injection (redundant/conflicting passages hurt generation). Their method, Information Gain Pruning (IGP), scores each candidate passage by how much it increases the generator's decisiveness/confidence (a generator-aligned utility signal), and prunes low-utility passages before truncation. Reported gains: ~12–20% relative F1 improvement while cutting final-stage input tokens by ~76–79%, across five open-domain QA benchmarks and multiple retriever/generator combinations.

### Paper B — Hallucination Detection
**van Dijk, G. (2026). "Detecting Hallucinations in Large Language Models via Internal Attention Divergence Signals." arXiv:2605.05025. Utrecht University.**
- Abstract: https://arxiv.org/abs/2605.05025
- PDF: https://arxiv.org/pdf/2605.05025
- Key finding: a lightweight, single-pass uncertainty signal — KL-divergence between each attention head's distribution and a uniform reference distribution — fed into a simple logistic regression probe, predicts answer correctness competitively with expensive sampling-based methods (like semantic entropy, which needs multiple generations). Signal is concentrated in middle layers, on factual tokens (named entities, numbers).
- **Implementation note:** Full attention-matrix hook extraction may be difficult on 4GB VRAM alongside everything else. Substituting a simpler, cheaper proxy signal is explicitly allowed: **token-level predictive entropy/log-probability during generation (free, built into HuggingFace `generate()`) + a 2-sample low-temperature consistency check (generate twice, measure semantic overlap)**. Conceptually related (both are uncertainty/confidence signals), grounded in the same literature (semantic entropy tradition below), but far cheaper. Attempting the real attention-divergence method later as a stretch goal/comparison is good but not required.

### Background/foundational paper (context only, not required to reproduce)
**Farquhar, S., Kossen, J., Kuhn, L., Gal, Y. (2024). "Detecting hallucinations in large language models using semantic entropy." Nature, 630, 625–630.**
- Nature article: https://www.nature.com/articles/s41586-024-07421-0
- Free blog explainer: https://oatml.cs.ox.ac.uk/blog/2024/06/19/detecting_hallucinations_2024.html
- The foundational paper the field's later uncertainty-quantification work (including Paper B) builds on and cites. Good background reading for why entropy-based confidence signals work; not something the team needs to reproduce.

## 4. Closely related work — already checked, already differentiated
This has already been resolved. Do not re-litigate from scratch — build on the resolution below. Only re-open if the user brings a genuinely new candidate paper.

**Full literature review (17 papers, compiled for Review 2):** see `docs/LITERATURE_REVIEW.md`. That file is the canonical citation list and per-paper relevance notes; this section keeps only the narrative differentiation against the two closest systems.

### Checked and ruled out (not a concern)
**PruneHal (arXiv:2510.19183)** — "PruneHal: Reducing Hallucinations in Multimodal Large Language Models through Adaptive KV Cache Pruning." About **multimodal** (image+text) models pruning visual attention tokens during image captioning. Different domain entirely (vision, not text retrieval/RAG). Not a concern, no action needed.

### Checked and genuinely close — required a mechanism adjustment
**HAARAG (Annapurna & Santhosha, 2026)** — "Hallucination-Aware Adaptive Retrieval-Augmented Generation for Knowledge-Grounded Question Answering Systems." IJRTI, Volume 11, Issue 3, March 2026.
- PDF: https://www.ijrti.org/papers/IJRTI2603128.pdf
- What it does: pre-generation retrieval confidence score (average cosine similarity of top-k chunks) + post-generation evidence alignment score (cosine similarity between answer embedding and context embedding). If alignment is low, triggers automatic retrieval expansion and regeneration.
- The overall shape (pre-gen evidence check + post-gen hallucination check in one pipeline) overlapped with the project's original framing closely enough to require a real adjustment, not just reframing.
- Lower-tier venue (IJRTI is not a rigorous peer-reviewed journal), but the architecture is the same idea, so treated seriously anyway.

**PruningRAG (Yu et al., 2025)** — "Multi-Source Knowledge Pruning for Retrieval-Augmented Generation: A Benchmark and Empirical Study." ACM CIKM '25 (a good, legitimate venue).
- ACM DOI: https://dl.acm.org/doi/10.1145/3746252.3761340
- Preprint: https://arxiv.org/html/2409.13694v4
- What it does: prunes across **multiple knowledge sources** (web pages, structured APIs, LLM's own internal memory) using coarse-then-fine pruning; measures hallucination via an external LLM judge (GPT-3.5), not an internal signal.
- Real, solid evidence that pruning reduces RAG hallucination — useful to cite as motivation. Different enough in mechanism (multi-source selection, not single-source generator-utility scoring; external judge, not internal signal) that it's not a direct overlap, but worth citing as related work.

### The resolution — how the novelty claim changed
**Do not present the project as simply "pre-generation evidence check + post-generation hallucination check"** — that generic shape already exists (HAARAG). The novelty claim was narrowed to be mechanism-specific:
1. **Pruning method stays Information Gain Pruning (Paper A) specifically** — generator-utility scoring, not similarity-threshold pruning like HAARAG uses.
2. **Confidence signal stays internal/model-derived (Paper B concept) specifically** — token-entropy/consistency inspired by attention-divergence probing, not embedding-similarity alignment like HAARAG uses. Key differentiator: HAARAG checks surface-level text similarity; this project checks the model's own internal uncertainty during generation.
3. **No automatic regeneration loop.** HAARAG auto-regenerates on low alignment. This system deliberately does not — it flags low-confidence answers and measures flag-rate changes under different pruning conditions. A scope decision, not a limitation: keeps the causal comparison clean (auto-regeneration would confound "did pruning help" vs. "did regeneration help") and keeps the project smaller/more finishable by November.
4. **The precise experimental claim:** "does generator-utility-based pruning (IGP) reduce the flag rate of an internal-uncertainty signal (entropy/consistency), measured as a controlled before/after comparison." No paper found runs this exact combination.

If asked "has this been done already" again: due diligence was already performed, two close papers were found and explicitly differentiated, and the novelty claim was narrowed in response rather than abandoned. Settled — don't redo the search from scratch unless the user brings new candidate papers to check.

## 5. Dataset / evaluation set plan
An evaluation set = a list of (question, correct answer) pairs used to check system correctness. Three sources, already decided:

1. **Public benchmark (majority, no manual work):** SQuAD and/or TriviaQA via HuggingFace `datasets` library. ~150–200 ready QA pairs. SQuAD 2.0 also includes unanswerable questions — useful for testing correct abstention behavior (does the system say "I don't know" instead of hallucinating when no evidence supports an answer).

2. **Custom domain corpus (novelty evaluation, requires manual QA-pair writing):** The team does not have access to college-internal documents (asked and confirmed unavailable — do not suggest this again unless the user says the access situation changed). Public substitutes instead:
   - **Recent news on one bounded, recent event** (from the last 2–3 months relative to whenever work happens) — 10–20 articles, collected manually. Preferred/primary choice: the base LLM's training predates these events, so any correct answer *must* come from retrieval, not memorization — this makes hallucination detection unambiguous (no ambiguity about whether a correct answer came from real grounding vs. lucky memorized recall). **Not yet chosen as of this writing — open item.**
   - **A niche Wikipedia topic** (e.g., a specific historical period/event/organization, not broad topics already heavily covered in SQuAD) as filler/supplementary content if more QA pairs are needed. Pull via the `wikipedia-api` Python package.
   - Target: **80–150 hand-written QA pairs** from this custom corpus, split evenly between the two teammates, then cross-checked by swapping and verifying each other's pairs before finalizing.

3. **Total target evaluation set size: ~250–350 QA pairs** (public benchmark + custom domain combined).

**Status as of 2026-10-12.** What was actually built differs from the plan above:
- **Recent-news corpus: built.** Four news articles (three from The Indian Express, one from The Hindu, published 22 September to 11 October 2026), 288 questions: 178 answerable with gold answers and 110 unanswerable. Question sets are in `data/eval/`; the article texts are gitignored in `data/raw/`. The questions and the judgements of the answers were drafted with Claude. The cross-check described above was not done, by the user's decision on 2026-10-12 (see §10).
- **Synthetic corpus: built by the second teammate.** 50 questions over look-alike job postings and a contradicting memo (`backend/eval_calibration.py`), labelled by answerability only.
- **SQuAD / TriviaQA: not used.** The model may have seen them in training, which is the confound the news corpus exists to avoid.
- **Niche Wikipedia filler: not needed.**

## 6. Tools, libraries, and environment (decisions)
| Category | Choice |
|---|---|
| Language | Python 3.11 |
| Local LLM | Qwen2.5-1.5B-Instruct (default) or Llama-3.2-1B-Instruct |
| Precision | native `torch.float16` on the GPU (was 4-bit `bitsandbytes` until 2026-10-09) |
| Embeddings | `sentence-transformers` (`all-MiniLM-L6-v2`) |
| Vector index | FAISS (`faiss-cpu`) |
| Data | HuggingFace `datasets` (SQuAD/TriviaQA) |
| Demo UI | Streamlit |
| Extra compute if needed | Google Colab free tier (T4 GPU, 16GB VRAM) — only when local 4GB VRAM isn't enough for a specific experiment |

No paid cloud resources required for the core project. Total cost target: ₹0. Full environment setup details (WSL2, venv, why native Windows was abandoned) are in `docs/ARCHITECTURE.md`.

## 7. Evaluation metrics
- **Answer accuracy:** exact-match/F1 overlap + a semantic-match check (ask a model if two answers mean the same thing, to handle paraphrasing fairly)
- **Hallucination-flag rate:** % of answers flagged low-confidence, compared between baseline (no pruning) and treatment (with pruning)
- **Calibration:** does the confidence score actually correlate with real correctness? Via reliability plot + Expected Calibration Error (ECE)
- **Token/latency cost:** how much pruning reduces text fed to the generator, and effect on response time
- **Abstention correctness:** using SQuAD 2.0's unanswerable questions — does the system correctly decline to answer rather than fabricate?

## 8. Week-by-week execution plan (~12 weeks, starting mid-July 2026, buffer built in for November deadline)
| Weeks | Milestone |
|---|---|
| 1–2 | Read both base papers + semantic entropy background. Set up Python env (transformers, faiss-cpu, sentence-transformers, bitsandbytes). Run small tutorial exercises first: embed sentences, FAISS similarity search, generate text with local quantized model — before touching real project code. |
| 3–4 | Build baseline RAG pipeline (chunking → embedding → indexing → top-k retrieval → generation), no pruning/confidence scoring yet. |
| 3–6 (parallel) | Build evaluation set: ~150–200 pairs from SQuAD/TriviaQA + ~80–150 hand-written custom domain pairs. Split + cross-check between teammates. |
| 5–6 | Implement evidence pruning module (information-gain-style scoring, Paper A concept). |
| 7–8 | Implement confidence/hallucination signal (entropy + consistency check, Paper B concept, cost-adapted). |
| 9 | Core experiment: baseline vs. pruned retrieval across full eval set. Record accuracy, hallucination-flag rate, latency. |
| 10 | Ablations: vary pruning aggressiveness, plot calibration, analyze recent-news subset separately. |
| 11 | Build Streamlit demo (ask question → see retrieved/pruned chunks → answer → confidence flag). |
| 12 (early Nov) | Report writing, slides, rerun broken experiments, defense rehearsal. |

**Role split suggestion** (both should understand the whole pipeline for the viva, but day-to-day leads):
- Teammate A: baseline pipeline, pruning module, core experiment runs
- Teammate B: evaluation set construction, confidence-scoring module, demo interface
- Both: literature review, ablation analysis, report writing, defense prep

## 9. Realistic expectations (already communicated — reinforce, don't re-derive)
- **"Why not just tweak temperature to fix hallucination?"** Temperature controls output randomness, not correctness — a model can be confidently wrong even at temperature 0. Lowering temperature makes wrong answers more *consistent*, not more *correct*. However, temperature IS used precisely as part of the 2-sample consistency check in the confidence signal (§3, Paper B note): generate twice at low temperature and check if outputs agree; disagreement even at low temperature signals model uncertainty.
- **"Can Claude generate the entire codebase and debug it?"** Answer: partially. Claude acts as pair-programmer/tutor, not sole author. The student must understand their own code because (a) their viva will ask "why did you choose X" and they must be able to answer, (b) Claude won't be present during live debugging on their machine, (c) they can't defend "novelty" they don't understand.
- **How likely are errors?** Very likely, and that's normal. Expected friction points: CUDA/VRAM out-of-memory errors (near-certain at least once on 4GB VRAM), `transformers`/`torch`/`bitsandbytes` version mismatches (common first-week issue — see also the Windows DLL-conflict incident in `docs/CHANGELOG.md`, a real-world instance of exactly this), pruning not helping as much as hoped (still a valid, reportable finding, not "failure"), confidence signal not correlating well with correctness initially (expected, needs tuning). Treat these as normal, expected debugging, not signs the project is broken or misconceived.

## 10. Implementation and evaluation status (updated 2026-10-12)
- **Pipeline code:** all five stages run end-to-end via CLI (`backend/cli.py`) and Streamlit (`backend/app.py`). Native fp16 generation on the RTX 3050 Ti, `max_new_tokens=150`.
- **Main evaluation (news articles, 288 questions, baseline vs pruned):** done. Pruning cut wrong answers from 84 to 72, invented answers on unanswerable questions from 64 to 51 (p = 0.036), with accuracy on answerable questions unchanged and 70% less context.
- **Confidence signal:** revised on 2026-10-12. The entropy is now measured at the start of the answer (weight 0.7, scale 3.3) and combined with consistency (weight 0.3); threshold 0.85 from the calibration split. It rises slightly under pruning (0.781 to 0.788; flag rate 67% to 59%) where the original score fell, and it is still a weak detector of wrong answers (AUC 0.61). Settings were tuned on the news set. Full detail: `docs/ARCHITECTURE.md` §3 and §7.
- **Core hypothesis (§4 point 4):** supported only weakly. The direct effect of pruning on answer quality is the stronger result, and is what the report leads with.
- **Secondary evaluation (50-question synthetic set):** the original calibration (0.16 / 0.82, for the original score) was re-confirmed after a generator bug fix; the revised score was checked on it out of sample (0.763 to 0.774, flag rate 74% to 62%, AUC 0.92 for answerable vs unanswerable).
- **Empirical hyperparameter sweep:** done by the second teammate, `k_retrieve = 10`, `k_keep = 3` (`backend/IGP_RAG_KSweep_*.ipynb`). Its confidence figures were produced with the original score.
- **Phase 2 stretch goal (confidence-gated regeneration):** implemented, optional, off in all reported results (§11).
- **Groundedness check:** tried twice, dropped from the reported method. Code remains, off by default.
- **Literature review:** 17 papers in `docs/LITERATURE_REVIEW.md`.
- **Tried on 2026-10-12 and dropped, not in the report:** a multi-round regeneration loop (the user tried it and rejected it) and choosing the number of chunks per question by entropy (82 and 74 wrong answers for its two versions against 72 for the fixed 3). `keep_k = 3` and the single optional retry stay. Record: `docs/ARCHITECTURE.md` §12.
- **Open items:**
  - The hand labels for 220 unanswerable-question answers and the question sets were made by one reader with AI assistance. The user decided on 2026-10-12 not to cross-check them; this is stated as a limitation in the report.
  - Reliability diagram and Expected Calibration Error (planned in `docs/ARCHITECTURE.md` §3, not produced).
  - Section 4.6 of the report (individual contribution), and page numbers in its contents list.
  - IEEE Access paper draft (`report/IEEE_Access_Paper_Draft.tex`), not reviewed against these results.
  - Known generation-quality limits left as documented: the model often rambles past a complete answer (a chat-template fix was tried and rolled back because it weakened IGP's ranking), and a quarter of answers hit the token limit.
  - `frontend/` (the second teammate's Figma Make design) was connected to the pipeline on 2026-10-12 through `backend/api.py` (`docs/ARCHITECTURE.md` §11). The Streamlit app still works and is unchanged. Which of the two is shown at the final review is not decided.

## 11. Phase 2 stretch goal — confidence-gated regeneration (Completed, October 2026)
The confidence-gated regeneration loop suggested by the guide has been successfully implemented and integrated:

1. **Trigger Condition:** Evaluated against the confidence threshold: `combined_score < 0.85` (0.82 before the 2026-10-12 change of confidence score, see `docs/ARCHITECTURE.md` §3).
2. **Mechanism (Differentiated from HAARAG):**
   - **Internal Uncertainty Trigger:** Fired exclusively by the model's internal token entropy and 2-sample consistency check, not external surface-level cosine similarity.
   - **IGP-Driven Evidence Expansion:** On retry, the next $keep\_k = 3$ chunks from the ranking IGP already computed are appended to the kept context. No new retrieval and no new scoring pass (corrected 2026-10-11 from an earlier version that widened retrieval to 20 and re-pruned).
   - **Strict Bound:** Exactly 1 retry per query. No unbounded recursive generation loops.
   - **Score Comparison:** The regenerated answer is retained if `combined_score_{\text{retry}} > combined_score_{\text{initial}}`.
3. **Streamlit UI & Explainability:** Displays the initial poor response with its low-confidence badge followed directly by the regenerated response, making the before-and-after effect transparent.
4. **Experimental Separation:** Baseline, IGP-pruned, and IGP-pruned + regeneration conditions are reported independently so the impact of each stage remains causally distinct. Full architectural details in `docs/ARCHITECTURE.md` §8.

