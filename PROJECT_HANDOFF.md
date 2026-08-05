# Project Handoff Document — Read This First

**Purpose of this document:** This is a complete context dump for a final year CSE project, meant to be pasted into a new Claude conversation so that chat can continue helping without the student needing to re-explain anything. If you are a new Claude instance reading this: everything you need to understand the project, the plan, decisions already made, and what stage the team is at should be here. Do not ask the student to re-explain background covered below — read this fully first, then ask only about what has genuinely changed since this document was written.

---

## 1. Who the user is and constraints

- Final year CSE (B.E./B.Tech) student, working with **one teammate** (2-person team total).
- Core domain required by mentor: **AI**.
- Mentor's explicit requirement: **no recycled/old project ideas** — wants genuinely current, defensible novelty.
- **Deadline: project must be functionally complete by November 2026.** Conversation with the student started July 12, 2026, so there is roughly a 4-month execution window.
- **Hardware:** one team laptop — ASUS TUF Gaming A15 with an **RTX 3050 Ti (4GB VRAM)**. This is a hard constraint — no fine-tuning of large models, must use quantized small models (1–1.5B params) for anything running locally.
- **Budget: effectively ₹0.** Prefer free tools/free-tier compute (Google Colab free T4 GPU, free/local libraries) only. Small unavoidable costs are tolerable but should be minimized/justified.
- **Team's ML/AI background: near-zero.** Both teammates are learning concepts from scratch (embeddings, RAG, retrieval, uncertainty quantification, etc.). Assume no prior familiarity with these concepts unless the conversation shows otherwise — explain plainly, don't assume jargon is understood.
- The student explicitly does not want Claude to just generate the whole codebase and have them copy-paste blindly — they understand (because Claude told them) that they need to understand the code themselves for their viva/defense and for debugging on their own machine. **Claude should act as a tutor/pair-programmer, not an autonomous code generator that outputs a finished black box.** Push back gently if the student asks for something to just be "done for them" without explanation — remind them why understanding matters (viva defense, debugging, honest ownership of the work), but still be maximally helpful in teaching and writing code together.

---

## 2. The chosen project

**Title:** Uncertainty-Aware Evidence Pruning for Hallucination-Resistant Retrieval-Augmented Generation

**One-line description:** A RAG (Retrieval-Augmented Generation) system that (a) prunes retrieved evidence passages using Information Gain Pruning (generator-utility scoring, not similarity thresholds) instead of plain top-k similarity, and (b) computes a lightweight internal-signal confidence/uncertainty score (entropy + consistency, inspired by attention-divergence probing) on generated answers to flag likely hallucinations — without an automatic regeneration loop. The core experiment tests whether this specific pruning mechanism measurably reduces the flag rate of this specific internal confidence signal — a controlled causal comparison that neither source paper, nor the two closely related papers found during our own literature check (HAARAG, PruningRAG — see Section 3a below), tests in this exact form.

### Why this idea (context for a new chat)

We arrived here after researching active 2026 arXiv research trends (not generic "top 50 AI projects" listicles, which are recycled SEO content and exactly what the mentor doesn't want). Four candidate directions were surfaced from real current papers:
1. Lightweight hallucination detection via internal model signals — CHOSEN, adapted
2. LLM routing/cascading for cost-aware model selection — not chosen
3. Small-model fine-tuning for agentic tool-calling beating larger models — not chosen (too fine-tuning-heavy for 4GB VRAM + zero ML background)
4. RAG evidence pruning via information gain — CHOSEN, adapted

The student picked ideas 1 and 4, and we merged them into one coherent project rather than doing them separately, because the combination produces a genuine, defensible research question (does better evidence selection reduce hallucination?) rather than being just two unrelated demos bolted together.

---

## 3. The two base research papers (exact citations, use these — do not substitute other papers without telling the user)

### Paper A — Evidence Pruning
**Song, Z., Zhou, Y., Kong, X., Jiao, J., Bao, X., You, X., Shi, X., Zhou, Y., Qi, H. (2026). "Less is More for RAG: Information Gain Pruning for Generator-Aligned Reranking and Evidence Selection." arXiv:2601.17532.**
- Abstract: https://arxiv.org/abs/2601.17532
- PDF: https://arxiv.org/pdf/2601.17532
- Key finding: retrieval relevance metrics (e.g. NDCG) correlate weakly — sometimes negatively — with end-to-end QA quality under multi-passage injection (redundant/conflicting passages hurt generation). Their method, Information Gain Pruning (IGP), scores each candidate passage by how much it increases the generator's decisiveness/confidence (a generator-aligned utility signal), and prunes low-utility passages before truncation. Reported gains: ~12–20% relative F1 improvement while cutting final-stage input tokens by ~76–79% in their experiments, across five open-domain QA benchmarks and multiple retriever/generator combinations.

### Paper B — Hallucination Detection
**van Dijk, G. (2026). "Detecting Hallucinations in Large Language Models via Internal Attention Divergence Signals." arXiv:2605.05025. Utrecht University.**
- Abstract: https://arxiv.org/abs/2605.05025
- PDF: https://arxiv.org/pdf/2605.05025
- Key finding: a lightweight, single-pass uncertainty signal — KL-divergence between each attention head's distribution and a uniform reference distribution — fed into a simple logistic regression probe, predicts answer correctness competitively with expensive sampling-based methods (like semantic entropy, which needs multiple generations). Signal is concentrated in middle layers, on factual tokens (named entities, numbers).
- **IMPORTANT IMPLEMENTATION NOTE:** Full attention-matrix hook extraction may be difficult on the team's 4GB VRAM laptop alongside everything else running. The plan explicitly allows substituting a simpler, cheaper proxy signal: **token-level predictive entropy/log-probability during generation (free, built into HuggingFace generate() calls) + a 2-sample low-temperature consistency check (generate twice, measure semantic overlap)**. This is conceptually related (both are uncertainty/confidence signals) and grounded in the same literature (semantic entropy tradition below), but far cheaper to implement. If the team has spare time/motivation later, attempting the real attention-divergence method as a stretch goal/comparison is good, but it is NOT required for a working project.

### Background/foundational paper (for context, not required to reproduce)
**Farquhar, S., Kossen, J., Kuhn, L., Gal, Y. (2024). "Detecting hallucinations in large language models using semantic entropy." Nature, 630, 625–630.**
- Nature article: https://www.nature.com/articles/s41586-024-07421-0
- Free blog explainer: https://oatml.cs.ox.ac.uk/blog/2024/06/19/detecting_hallucinations_2024.html
- This is the foundational paper the field's later uncertainty-quantification work (including Paper B) builds on and cites. Good background reading for understanding why entropy-based confidence signals work, but not something the team needs to reproduce.

---

## 3a. Closely related work — already checked, already differentiated (IMPORTANT, do not re-search for "has this been done" without reading this first)

The user's teammate raised a valid concern: "if Claude suggested this, maybe it's already been done." We searched properly and the user independently found three candidate papers via Google Scholar. Two turned out to be real overlaps worth knowing about; one was a false alarm. **This has already been resolved — the project's novelty claim has been narrowed and sharpened in response. Do not re-litigate this from scratch; build on the resolution below.**

### Checked and ruled out (not a concern)
**PruneHal (arXiv:2510.19183)** — "PruneHal: Reducing Hallucinations in Multimodal Large Language Models through Adaptive KV Cache Pruning." This is about **multimodal** (image+text) models pruning visual attention tokens during image captioning. Different domain entirely (vision, not text retrieval/RAG). Not a concern, no action needed.

### Checked and genuinely close — required a mechanism adjustment
**HAARAG (Annapurna & Santhosha, 2026)** — "Hallucination-Aware Adaptive Retrieval-Augmented Generation for Knowledge-Grounded Question Answering Systems." IJRTI, Volume 11, Issue 3, March 2026.
- PDF: https://www.ijrti.org/papers/IJRTI2603128.pdf
- What it does: pre-generation retrieval confidence score (average cosine similarity of top-k chunks) + post-generation evidence alignment score (cosine similarity between answer embedding and context embedding). If alignment is low, triggers automatic retrieval expansion and regeneration.
- **This is close enough to our original framing that it required a real adjustment, not just reframing.** The overall shape (pre-gen evidence check + post-gen hallucination check in one pipeline) overlaps with what was first proposed.
- Lower-tier venue (IJRTI is not a rigorous peer-reviewed journal), but the architecture is the same idea, so we treat it seriously anyway.

**PruningRAG (Yu et al., 2025)** — "Multi-Source Knowledge Pruning for Retrieval-Augmented Generation: A Benchmark and Empirical Study." ACM CIKM '25 (a good, legitimate venue).
- ACM DOI: https://dl.acm.org/doi/10.1145/3746252.3761340
- Preprint: https://arxiv.org/html/2409.13694v4
- What it does: prunes across **multiple knowledge sources** (web pages, structured APIs, LLM's own internal memory) using coarse-then-fine pruning; measures hallucination via an external LLM judge (GPT-3.5), not an internal signal.
- Real, solid evidence that pruning reduces RAG hallucination — useful to cite as motivation. Different enough in mechanism (multi-source selection, not single-source generator-utility scoring; external judge, not internal signal) that it's not a direct overlap, but worth citing as related work.

### The resolution — how the project's novelty claim changed as a result

**Do NOT present the project as simply "pre-generation evidence check + post-generation hallucination check" — that generic shape is now shown to already exist (HAARAG).** The novelty claim was narrowed to be mechanism-specific:

1. **Pruning method stays Information Gain Pruning (Paper A) specifically** — generator-utility scoring, not similarity-threshold pruning like HAARAG uses.
2. **Confidence signal stays internal/model-derived (Paper B concept) specifically** — token-entropy/consistency inspired by attention-divergence probing, not embedding-similarity alignment like HAARAG uses. This is the key differentiator: HAARAG checks surface-level text similarity; we check the model's own internal uncertainty during generation.
3. **No automatic regeneration loop.** HAARAG auto-regenerates when it detects low alignment. Our system deliberately does NOT do this — it flags low-confidence answers and measures flag-rate changes under different pruning conditions. This is a scope decision, not a limitation: it keeps the causal comparison clean (auto-regeneration would confound "did pruning help" vs. "did regeneration help") and keeps the project smaller/more finishable by November.
4. **The precise experimental claim is now:** "does generator-utility-based pruning (IGP) reduce the flag rate of an internal-uncertainty signal (entropy/consistency), measured as a controlled before/after comparison" — phrased this specifically, no paper found runs this exact combination.

**If a new chat is asked "has this been done already" again:** the answer is that due diligence was already performed, two close papers were found and are now explicitly named/differentiated in both project documents (Section 5 of the mentor docx), and the novelty claim was narrowed in response rather than abandoned. This is settled — don't redo the search from scratch unless the user brings new candidate papers to check.

---

## 4. System architecture (5-stage pipeline)

Run in sequence per user question, TWICE per question during evaluation (once baseline, once with pruning) to compare:

1. **Chunking** — split source documents into overlapping text chunks (~200–400 words each). Tools: LangChain text splitters or custom Python.
2. **Embedding + Indexing** — convert chunks to vectors (embeddings), store in a searchable index. Tools: `sentence-transformers` (e.g. `all-MiniLM-L6-v2`), FAISS (`faiss-cpu`).
3. **Retrieval** — given a question, retrieve top-N candidate chunks by similarity. Tool: FAISS similarity search.
4. **Evidence Pruning (novel step, based on Paper A)** — score each candidate chunk by information gain / utility to the generator; keep only high-utility chunks, prune the rest before they reach the generator.
5. **Generation + Confidence Scoring (novel step, based on Paper B, cost-adapted)** — generate the answer from pruned evidence using a local quantized LLM; compute an uncertainty score (entropy + consistency check) on the output and flag low-confidence answers.

**Baseline for comparison:** same pipeline but stage 4 is skipped (plain top-k retrieval passed straight to generation) — this is what we compare the pruned version against.

---

## 5. Dataset / evaluation set plan (already resolved — do not re-litigate unless user brings new info)

An evaluation set = a list of (question, correct answer) pairs used to check system correctness. Three sources, already decided:

1. **Public benchmark (majority, no manual work):** SQuAD and/or TriviaQA via HuggingFace `datasets` library. Gives ~150–200 ready QA pairs. SQuAD 2.0 also includes unanswerable questions — useful for testing correct abstention behavior (does the system say "I don't know" instead of hallucinating when no evidence supports an answer).

2. **Custom domain corpus (novelty evaluation, requires manual QA-pair writing):** The team does NOT have access to college-internal documents (this was asked and confirmed unavailable), so the plan uses public substitutes instead:
   - **Recent news on one bounded, recent event** (from the last 2–3 months relative to whenever work happens) — 10–20 articles, collected manually. This is the **preferred/primary choice** because the base LLM's training predates these events, so any correct answer *must* come from retrieval, not memorization — this makes hallucination detection unambiguous (no ambiguity about whether a correct answer came from real grounding vs. lucky memorized recall).
   - **A niche Wikipedia topic** (e.g., a specific historical period/event/organization, not broad topics already heavily covered in SQuAD) as filler/supplementary content if more QA pairs are needed. Pull via the `wikipedia-api` Python package.
   - Target: **80–150 hand-written QA pairs** from this custom corpus, split evenly between the two teammates, then cross-checked by swapping and verifying each other's pairs before finalizing.

3. **Total target evaluation set size: ~250–350 QA pairs** (public benchmark + custom domain combined).

**Do not suggest college documents again** — already asked and ruled out. If the user's access situation has changed, they will say so.

---

## 6. Tools, libraries, and environment (already decided)

| Category | Choice |
|---|---|
| Language | Python 3.10+ |
| Local LLM | Qwen2.5-1.5B-Instruct or Llama-3.2-1B-Instruct, **4-bit quantized** |
| Quantization | `bitsandbytes` or GGUF via `llama.cpp` |
| Embeddings | `sentence-transformers` (e.g. `all-MiniLM-L6-v2`) |
| Vector index | FAISS (`faiss-cpu`) |
| Data | HuggingFace `datasets` (for SQuAD/TriviaQA) |
| Demo UI | Streamlit |
| Extra compute if needed | Google Colab free tier (T4 GPU, 16GB VRAM) — use only when local 4GB VRAM isn't enough for a specific experiment |

No paid cloud resources required for the core project. Total cost target: ₹0.

---

## 7. Evaluation metrics (already decided)

- **Answer accuracy:** exact-match/F1 overlap + a semantic-match check (ask a model if two answers mean the same thing, to handle paraphrasing fairly)
- **Hallucination-flag rate:** % of answers flagged low-confidence, compared between baseline (no pruning) and treatment (with pruning)
- **Calibration:** does the confidence score actually correlate with real correctness? Via reliability plot + Expected Calibration Error (ECE)
- **Token/latency cost:** how much pruning reduces text fed to the generator, and effect on response time
- **Abstention correctness:** using SQuAD 2.0's unanswerable questions — does the system correctly decline to answer rather than fabricate?

---

## 8. Week-by-week execution plan (already decided, ~12 weeks, starting mid-July, buffer built in for November deadline)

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

**Role split suggestion (both should understand the whole pipeline for the viva, but day-to-day leads):**
- Teammate A: baseline pipeline, pruning module, core experiment runs
- Teammate B: evaluation set construction, confidence-scoring module, demo interface
- Both: literature review, ablation analysis, report writing, defense prep

---

## 9. Realistic expectations already communicated to the user (don't re-litigate, but reinforce if relevant)

- **"Why not just tweak temperature to fix hallucination?" — already answered.** Temperature controls output randomness, not correctness — a model can be confidently wrong even at temperature 0. Lowering temperature makes wrong answers more *consistent*, not more *correct*. However, temperature IS used precisely, as part of the 2-sample consistency check in the confidence signal (Section 3, Paper B note): generate twice at low temperature and check if outputs agree; disagreement even at low temperature signals model uncertainty. If asked again, don't re-derive from scratch — this framing is already settled.
- The user asked directly: "can you generate the entire codebase and debug it yourself?" — **Answer already given: partially.** Claude should act as pair-programmer/tutor, not sole author. The user was told they must understand their own code because (a) their viva will ask "why did you choose X" and they must be able to answer, (b) Claude won't be present during live debugging on their machine, (c) they can't defend "novelty" they don't understand.
- The user asked how likely it is they'll hit errors — **Answer already given: very likely, and that's normal.** Expected friction points already flagged: CUDA/VRAM out-of-memory errors (near-certain at least once on 4GB VRAM), `transformers`/`torch`/`bitsandbytes` version mismatches (common first-week issue), pruning not helping as much as hoped (still a valid, reportable finding, not "failure"), confidence signal not correlating well with correctness initially (expected, needs tuning). A new chat should treat these as normal, expected debugging, not signs the project is broken or misconceived.

---

## 10. What has NOT been done yet (as of this document's creation)

- No code has been written yet.
- No environment has been set up yet.
- No evaluation set has been started yet.
- No specific recent-news event or niche Wikipedia topic has been chosen yet for the custom domain corpus.
- A full mentor-facing document was generated (`Project_Explanation_Document.docx`) covering all of the above in polished form for the mentor meeting — if the user references "the document I showed my mentor," that's this file's content in Word format. This document has been updated to include the related-work differentiation (Section 5) described in Section 3a above.
- **Literature/novelty due diligence IS complete** — HAARAG and PruningRAG have been found, read, and explicitly differentiated from in both documents. Do not treat "has this been done before" as an open question unless the user brings a genuinely new candidate paper.

**If you're a new Claude chat picking this up:** the natural next step is either (a) helping set up the Python environment and running the week 1–2 tutorial exercises (embeddings, FAISS, local quantized generation) as a learning-first starting point, or (b) picking the specific recent-news event/topic for the custom domain corpus if the user wants to start on evaluation-set construction in parallel. Ask the user which they'd like to start with, rather than assuming.
