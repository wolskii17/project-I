# Task for you (new Claude session)

Generate two deliverables for a college final-year project team, from the content in this file alone. You have **no access** to the team's actual codebase or prior conversations — everything you need is below. Do not invent or omit facts; only elaborate/explain concepts in more depth than given, using your own general knowledge, clearly staying consistent with the facts given here.

## Deliverable 1 — a book-style reference PDF

A single PDF, written and typeset like the example described in "Target visual style" below: a cover page, a hyperlinked table of contents with dot leaders and page numbers, numbered chapters and subsections, running page numbers in the footer, colored callout/definition boxes, a glossary, a references list, and a presentation script as the final chapter. It should read like a small book a total beginner could pick up and understand every concept in, and that a teammate could flip back to mid-project to re-orient themselves.

**Length/depth expectation:** thorough — comparable to a 30+ page document. Every concept in Chapter 3 gets its own real explanation (a paragraph or more), not a one-line dictionary definition. Use worked numeric examples wherever a formula appears (see the methodology chapter below for the exact numbers to use).

### Target visual style (match this closely)
- **Cover page:** full-bleed dark teal/near-black background (e.g. `#0d2b2a`–`#123837` range), white bold serif title, a small uppercase mint-green eyebrow label above the title (e.g. "COMPLETE PROJECT REFERENCE"), an italic light-grey subtitle/dek below, a thin horizontal rule, then a small "Includes: ..." index line and a footer credit line — all left-aligned, generous top/bottom whitespace, nothing centered.
- **Table of contents page:** plain white background, bold serif "Table of Contents" heading, each chapter as **bold teal text** with a dotted leader line running to a right-aligned page number; subsections (e.g. "3.1 Cognitive Robotics") listed in plain black/grey text with the same dotted-leader treatment, slightly indented.
- **Body pages:** white background, serif bold headings in the same teal accent color, a thin teal horizontal rule under each top-level chapter heading, plain black/dark-grey serif or sans body text, generous line spacing, centered page number in the footer of every content page.
- **Callout boxes:** light sage/mint background (e.g. `#e8f2ee`), no border or a very subtle one, rounded corners, used for: definitions of key terms, "worked example" walkthroughs, status/summary boxes, and the one-line "core problem" / "novelty statement" boxes. Bold teal mini-heading inside the box (e.g. "WORKED EXAMPLE", "NOVELTY STATEMENT") in small uppercase tracked-out letters.
- **Tables:** teal header row with white bold text, alternating very-light-grey/white row stripes, no heavy borders.
- **Typography:** a serif typeface for all headings (something like Georgia/Palatino/Source Serif), a clean sans or serif for body text, comfortable ~11–12pt body size for print, real page breaks between chapters (each chapter should start on its own page).

### How to build it (pick whichever tool is actually available in your environment; try in this order)
1. **Preferred:** Write clean semantic HTML + CSS matching the style above, using CSS Paged Media (`@page` rules with `@bottom-center { content: counter(page); }`, `string-set`/running headers if supported, a `page-break-before: always` on each chapter) and render it with **WeasyPrint** (`pip install weasyprint` if not already present) — WeasyPrint properly supports CSS paged media, generates real page numbers, and can build the TOC page numbers by rendering once and reading actual positions, or by using its `target-counter()` CSS function for live-linked page numbers in the TOC.
2. **Fallback:** If WeasyPrint isn't available/installable, use **Pandoc** with a PDF engine (`xelatex`/`typst`/`weasyprint` backend) and a custom template/CSS to get the same look, or build the document directly in **ReportLab** (Python) with manual page-number canvas callbacks and a manually-built TOC with page-number placeholders filled in on a second pass.
3. **Last resort:** Build the styled HTML and print it via headless Chrome/Edge (`--headless --print-to-pdf`) — this works but has weaker control over running page numbers/headers, so only use it if the above are unavailable, and manually verify the output actually has page numbers before delivering it.

Whichever tool you use, **verify the final PDF actually has correct page numbers and that the TOC page numbers match the real page each chapter lands on** before considering it done — check with a PDF text-extraction library, don't just trust the build succeeded.

Save it as `IGP-RAG_Reference.pdf`.

---

## Deliverable 2 — a PowerPoint (.pptx) for a college panel review presentation

An 18-slide deck (16:9), professionally designed, editable in PowerPoint. Build it with `python-pptx` (install if missing). This deck is for **"Review 2"** of a college course (BCSE497J Project I, VIT Chennai) — a panel evaluation with an official rubric (given below). Match content to that rubric precisely.

### Design requirements (this is the part the team was unhappy with last time — take real care here)
- Use a genuine, considered color palette and layout — not default PowerPoint theme colors/fonts. Suggested palette (feel free to refine but keep this character: teal + warm amber accent, calm neutral background):
  - Background: near-white warm-neutral (`#F7F8F6`)
  - Ink/text: deep near-black green (`#1A2420`), soft body text (`#41504A`)
  - Accent (primary): teal (`#0E7C7B`, darker `#075352` for text-on-light)
  - Accent (secondary/flag): warm amber (`#C9752F`, darker `#8A4E1C` for text-on-light)
  - Surfaces/cards: white with a 1px light border (`#DBE2DE`)
- Use a serif display font for slide titles (e.g. Georgia) and a clean sans for body (e.g. Calibri or similar available on the system) — pair them deliberately, not default Office fonts if better ones are available.
- Every slide needs: a small uppercase "eyebrow" label (rounded pill, tinted background) identifying the section, a real title, a page number bottom-right.
- Use actual PowerPoint tables (native, editable) for tabular content — not screenshots or text pretending to be a table.
- Build the pipeline diagram (slide 10, described below) using native PowerPoint shapes and connectors (rounded rectangles + arrow connectors), not an image.
- Avoid a cramped look: generous margins, consistent left alignment, no more than ~5-6 bullet points per slide, no walls of text — trim wording to fit rather than shrinking font size excessively.
- Fill in placeholder team/guide names as literal placeholders: `[Your Name]`, `[Teammate Name]`, `[Guide Name]` — the team will edit these themselves.

Save it as `Review2_Presentation.pptx`.

---

# ============================================================
# CONTENT — everything both deliverables must contain
# ============================================================

Use the structure below as the PDF's chapter structure directly (renumber only if you must, but keep this order and this level of completeness). For the slide deck, use the "SLIDE DECK CONTENT" section further down, which maps this same material onto 18 slides against the official review rubric.

## Front matter (PDF cover page)
- Eyebrow: `COMPLETE PROJECT REFERENCE`
- Title: **Uncertainty-Aware Evidence Pruning for Hallucination-Resistant RAG**
- Subtitle/dek: *Every concept, decision, and step explained from scratch — a document you can return to at any point to get back on track.*
- Includes line: `Includes: background & concepts · problem statement & objective · novelty & methodology · datasets & tools · timeline & evaluation plan · glossary · Review 2 presentation script · references`
- Footer credit: `BCSE497J Project I · VIT Chennai, SCOPE · Prepared for team reference`

## Chapter 1 — Executive Summary
Write a ~250-word summary covering: this is a RAG (Retrieval-Augmented Generation) system for a 2-person final-year CS project (deadline November 2026, hardware: one RTX 3050 Ti laptop with 4GB VRAM, budget ₹0). It does two things: (a) prunes retrieved evidence passages using **Information Gain Pruning** — scoring passages by how much they increase the generator's own decisiveness, not by similarity — and (b) computes an internal **confidence/uncertainty signal** (token entropy + a 2-sample consistency check) on generated answers to flag likely hallucinations, without automatically regenerating. The core experiment: does the pruning step measurably reduce how often the confidence signal flags an answer as uncertain, tested as a controlled before/after comparison. Include a status box (styled like the "STATUS" box in the reference PDF) stating: *Environment setup and literature review are complete. Baseline RAG pipeline implementation has started (Weeks 3–4 of a 12-week plan). Evaluation set construction has not started. A recent-news topic for the custom domain corpus has not yet been chosen — open item.*

## Chapter 2 — Background & Motivation
Explain: LLMs (large language models) are frozen at training time and can't cite sources; RAG fixes this by retrieving relevant text and feeding it to the model as extra context before it answers. Standard RAG retrieves the "most similar" passages by embedding similarity and hands all of them to the generator. This has two problems that motivate the project:
1. **Retrieval quality ≠ generation quality.** Passages can be topically similar to a question while being redundant, tangential, or mildly contradictory — multi-passage injection of this kind measurably *hurts* answer quality rather than helping. Retrieval-relevance metrics (like NDCG) correlate weakly, sometimes negatively, with actual downstream answer quality.
2. **RAG systems don't know when they're guessing.** Even with decent retrieved evidence, the generator can misread it, extrapolate beyond it, or fall back on memorized (possibly wrong or outdated) knowledge — and standard RAG has no mechanism to notice this happened. It answers with the same fluent tone regardless.

State the project's motivating question: if failure mode 1 is fixed with a generator-utility pruning method (not a similarity threshold), does that measurably reduce failure mode 2? Note why this matters practically: RAG is the dominant pattern for grounding LLMs in current/proprietary documents; an internal confidence signal that correlates with correctness lets a system say "I'm not sure" instead of silently fabricating; both techniques are deliberately cheap (no fine-tuning, no external judge model), which matters both for the 4GB-VRAM constraint and mirrors a real deployment constraint.

## Chapter 3 — Core Concepts, Explained From Scratch
Write full subsections (assume zero ML background reader) for each of the following. Use the same style as the reference example: a plain-language explanation, then a highlighted definition box for the key term, then (where relevant) an analogy.

- **3.1 What a language model does.** Next-token prediction; no fact lookup table; everything is compressed into learned weights; it pattern-completes, doesn't retrieve. Analogy: an extremely well-read autocomplete.
- **3.2 Tokens.** A word or word-fragment, the unit an LLM generates one at a time.
- **3.3 Embeddings & vector space.** Turning text into a list of numbers positioned so similar-meaning texts land close together; example: "The cat sat on the mat" and "A feline rested on the rug" embed close together despite sharing no words.
- **3.4 Cosine similarity.** Score from -1 to 1 measuring how aligned two vectors are; the standard similarity measure once text is embedded.
- **3.5 FAISS and vector search.** A library (Facebook AI Similarity Search) that stores many embedding vectors and quickly finds the closest ones to a query vector, without brute-force comparing to every stored vector.
- **3.6 Retrieval-Augmented Generation (RAG), the five-stage pipeline.** Explain and list the five stages exactly as in the "Methodology" chapter's pipeline (chunking → embedding/indexing → retrieval → evidence pruning → generation + confidence scoring) — this subsection is the conceptual walkthrough; Chapter 7 gives the full implementation detail.
- **3.7 Chunking.** Splitting long documents into shorter, overlapping passages (~200–400 words) before embedding, because embeddings work best on focused text.
- **3.8 Hallucination.** A fluently stated but factually false model output; explain why "just lower the temperature" doesn't fix it — temperature controls randomness of output, not correctness; a model can be confidently, deterministically wrong at temperature 0.
- **3.9 Temperature.** A generation setting controlling how much randomness is injected when picking the next token; explain the one deliberate use of temperature in this project (the 2-sample consistency check, Chapter 7).
- **3.10 Log-probability and entropy — measuring "the model wasn't sure."** Explain both: log-probability = how likely the model considered the token it picked; entropy = how spread out the whole probability distribution was over possible next tokens. Analogy: log-probability asks "how much did the model like the word it picked?", entropy asks "how many other words did it almost pick instead?" Both come for free from a normal generation call, no extra cost, no ground truth needed.
- **3.11 Calibration, reliability diagrams, and Expected Calibration Error (ECE).** A confidence score is only useful if, among all answers scored "80% confident," roughly 80% are actually correct. Explain a reliability diagram (bin answers by confidence, plot actual accuracy per bin — perfect calibration traces the diagonal) and ECE (a single number summarizing the average gap between confidence and actual accuracy).
- **3.12 4-bit quantization.** Storing a model's weights in 4-bit precision instead of the usual 16/32-bit, shrinking memory footprint enough to fit large-ish models on small GPUs, at some accuracy cost — why this project needs it (4GB VRAM hard constraint, no fine-tuning).

## Chapter 4 — Problem Statement
State it exactly as this framing: *"The core research question: does Information-Gain-based evidence pruning measurably reduce the flag rate of an internal model-uncertainty signal — tested as a controlled, causal before/after comparison?"* — put this in a highlighted callout box like the "THE CORE PROBLEM, IN ONE LINE" box in the reference example. Follow with bullet points: same questions, same pipeline, same retrieved candidates, only the pruning step differs between the two runs being compared; no paper found in the literature review (Chapter 6) runs this exact combination.

## Chapter 5 — Objective
List, as bullets:
- Build a baseline RAG pipeline (chunk → embed → index → retrieve → generate).
- Implement Information Gain Pruning, compute-adapted for a 4GB-VRAM local model.
- Implement an internal confidence signal (entropy + 2-sample consistency), compute-adapted from attention-divergence probing.
- Run a controlled baseline-vs-pruned comparison across a ~250–350-question evaluation set; report the flag-rate delta, accuracy, calibration, and token/latency cost.
- Scope boundary (call this out clearly): no auto-regeneration loop — the system flags, it doesn't self-correct. This keeps the causal comparison clean (explained fully in Chapter 6).

## Chapter 6 — The Novelty, In Full Depth
### 6.1 One-line novelty statement (put in a highlighted box, styled like "NOVELTY STATEMENT")
*"Pruning stays generator-utility-based (Information Gain Pruning) rather than similarity-based; the confidence signal stays internal to the model (token entropy + self-consistency) rather than surface-embedding-based; and the system deliberately does not auto-regenerate on low confidence, keeping a single, clean, causal experiment: does this specific pruning method reduce the flag rate of this specific internal-uncertainty signal."*

### 6.2 Why this counts as a genuine novelty
Explain: two closely related systems were found during literature review and required a real mechanism adjustment, not just reframing:
- **HAARAG** (Annapurna & Santhosha, 2026, IJRTI) — computes a pre-generation retrieval-confidence score (average cosine similarity of top-k chunks) and a post-generation evidence-alignment score (cosine similarity between answer embedding and context embedding); triggers automatic retrieval expansion and regeneration when alignment is low. The overall pipeline shape (pre-generation check + post-generation check) is close to this project's original framing, which required the novelty to be narrowed.
- **PruningRAG** (Yu et al., 2025, ACM CIKM '25) — prunes across multiple knowledge sources (web pages, structured APIs, the LLM's own parametric memory) with coarse-then-fine pruning, and measures hallucination via an external LLM judge (GPT-3.5) rather than an internal signal.

### 6.3 Comparison table (build as a real table)
| Dimension | HAARAG (2026) | PruningRAG (2025) | This project |
|---|---|---|---|
| Pruning basis | Cosine similarity threshold | Multi-source coarse-then-fine | **Generator-utility (Information Gain Pruning)** |
| Confidence signal | Answer↔context embedding similarity | External LLM judge (GPT-3.5) | **Internal signal: token entropy + 2-sample consistency** |
| On low confidence | Auto-expand retrieval + regenerate | N/A (judge is post-hoc evaluation) | **Flags the answer; no auto-regeneration** |
| Core experiment tested | Does alignment-triggered regeneration improve answers? | Does multi-source pruning reduce judge-rated hallucination? | **Does pruning reduce the flag rate of an internal uncertainty signal?** |

### 6.4 Why no auto-regeneration is a scope decision, not a limitation
If the project auto-regenerated on low confidence like HAARAG does, any change in final-answer quality could be caused by either the pruning step or the regeneration loop — the two effects would be confounded, and the core experimental claim ("pruning reduces flag rate") couldn't be isolated. Stopping at "flag it" keeps the before/after comparison a clean, single-variable, causal test, and keeps the project small enough to finish by the November deadline.

### 6.5 The one sentence to say if asked "hasn't this been done already?"
Put in a callout box: *"Due diligence was done — two closely related systems were found, and in both cases the closest overlap was in overall pipeline shape, not mechanism. Our pruning stays generator-utility-based rather than similarity-based, our confidence signal stays internal-to-the-model rather than surface-embedding-based, and we test a specific causal claim that neither of those systems, nor either base paper alone, tests."*

## Chapter 7 — Detailed Methodology
### 7.1 System architecture — five-stage pipeline
Render this as a labeled diagram (boxes and arrows, can be an ASCII-art code block like the reference example, or a real drawn figure if your tooling supports it):
```
Question --embed--> Retrieval (FAISS, top-N by similarity)
                          |
                          v
              Evidence Pruning (IGP) <-- the novel step; SKIPPED in baseline run
                          |
                          v
        Generation + Confidence Scoring (novel step)
                          |
                          v
              Answer + confidence flag
```
Explain: during evaluation, every question runs through this pipeline **twice** — once with the pruning stage skipped (baseline: plain top-k retrieval straight to generation) and once with pruning active (treatment) — so the only variable that differs between the two runs is whether pruning happened. This is what makes the before/after comparison causal.

### 7.2 Evidence pruning — Information Gain Pruning (IGP), compute-adapted
Explain the source paper's original method is too expensive for 4GB VRAM (it tests many subsets of passages together), so it's adapted to single-chunk marginal scoring:
1. **Baseline confidence** — generate a short draft answer using no context (just the bare question), greedily, capped at ~20 tokens. Record the average per-token log-probability: `conf_none`.
2. **Per-chunk confidence** — for each of the N retrieved candidates, generate a short draft answer using only that one chunk as context (same settings). Record `conf_chunk_i` for each.
3. **Information gain score** — `info_gain_i = conf_chunk_i − conf_none`. This is "how much more decisive did this one passage make the model."
4. **Rank & keep** — sort candidates by `info_gain_i` descending; keep the top-K (e.g. K=3–4) or everything with positive gain; discard the rest.
5. **Final generation** — concatenate only the surviving chunks and generate the real answer.

Add a **WORKED EXAMPLE** callout box with these exact numbers: *A question retrieves N=5 candidate chunks. The no-context draft answer gets `conf_none = -1.8` (average log-prob). Chunk 1 (directly relevant) produces `conf_chunk_1 = -0.4`, giving `info_gain_1 = +1.4`. Chunk 2 (tangentially related) produces `conf_chunk_2 = -1.6`, giving `info_gain_2 = +0.2`. Chunk 3 (irrelevant/distracting) produces `conf_chunk_3 = -2.1`, giving `info_gain_3 = -0.3` (the model became **less** decisive with this chunk than with no context at all — a strong signal to discard it). With K=2, chunks 1 and 2 survive; chunk 3 (and any others with lower gain) are pruned before the final generation call.*

Implementation note (include as a smaller note): the N single-chunk draft generations are independent, so batch them into one `generate()` call rather than looping. Per-token log-probs come from `output_scores=True, return_dict_in_generate=True` in HuggingFace `transformers`, then `torch.log_softmax` over the returned scores. Cost estimate on a 4-bit 1.5B model: N≈10 short generations (~15–20 tokens each), batched, should take a few seconds per question on an RTX 3050 Ti.

### 7.3 Confidence / hallucination signal — cost-adapted from attention-divergence probing
Two components combined into one score:
- **(a) Token-level predictive entropy** — mean entropy (or negative mean log-probability) over the final answer's generated tokens, taken from the same generation call that produced the answer (free).
- **(b) Two-sample low-temperature consistency** — generate the answer twice at a low, non-zero temperature; embed both generations and compute cosine similarity between them. If the model disagrees with itself even at low temperature, that disagreement is itself a signal of uncertainty.

Formula (render as a code block): `confidence = 0.5 · normalized(mean_token_logprob) + 0.5 · cosine_similarity(answer_1, answer_2)`; the answer is **flagged** when `confidence < threshold` (threshold is frozen from calibration — see 7.4). Note the 0.5/0.5 weighting is a starting point, re-checked once real calibration numbers are available, not a permanent commitment.

Add a second **WORKED EXAMPLE** box: *An answer's mean token log-probability normalizes to 0.62. Two low-temperature samples of the same answer are embedded and compared: cosine similarity = 0.91 (the two generations largely agree). `confidence = 0.5(0.62) + 0.5(0.91) = 0.765`. If the frozen threshold is 0.55, this answer is NOT flagged (confidence above threshold). Contrast: a second question gets normalized log-prob 0.40 and the two samples only agree at cosine similarity 0.35 (the model gave meaningfully different answers each time) — `confidence = 0.5(0.40)+0.5(0.35) = 0.375`, below the 0.55 threshold, so this answer IS flagged as likely-uncertain/possibly-hallucinated.*

### 7.4 Threshold calibration — must be principled, not post-hoc
1. Reserve ~15–20% of the evaluation set as a **calibration split**, held out from the final baseline-vs-pruned comparison entirely.
2. Run the **baseline (unpruned)** pipeline on the calibration split; record `(confidence_score, correct/incorrect)` per question using known ground-truth answers.
3. Pick the threshold from this calibration data only — e.g. via an ROC curve, maximizing **Youden's J statistic** (sensitivity + specificity − 1), or by fixing a target false-flag rate (e.g. "flag no more than 10% of correct answers") and reading the threshold off the curve.
4. **Freeze the threshold.** Apply it unchanged to both baseline and pruned runs on the remaining eval set. Never re-tune after seeing pruned-condition results — that would invalidate the flag-rate comparison as a causal claim.
5. Report a reliability diagram + ECE on the calibration split alongside the main result, so the signal's correctness-correlation is demonstrated, not assumed.

## Chapter 8 — Datasets & Tools
### 8.1 Datasets (as a table)
| Source | Size | Purpose |
|---|---|---|
| SQuAD 2.0 / TriviaQA (HuggingFace `datasets`) | ~150–200 pairs | Public benchmark, no manual work; SQuAD 2.0's unanswerable questions test correct abstention behavior |
| Custom recent-news corpus (hand-written) | part of 80–150 pairs | A bounded recent event postdating the base model's training cutoff — any correct answer *must* come from retrieval, not memorization, making hallucination detection unambiguous. **Not yet chosen — open item.** |
| Niche Wikipedia topic (via `wikipedia-api`) | filler within the 80–150 | Supplementary content if more custom QA pairs are needed |

Total target: **~250–350 QA pairs**. Custom-corpus pairs are split evenly between the two teammates, then cross-checked (each verifies the other's pairs) before finalizing.

### 8.2 Tech stack (as a table)
| Layer | Choice | Why |
|---|---|---|
| Language | Python 3.11 | Broadest ML-package wheel compatibility |
| Local LLM | Qwen2.5-1.5B-Instruct (4-bit), fallback Llama-3.2-1B-Instruct | Strong instruction-following at 1.5B, fits 4GB VRAM quantized |
| Quantization | bitsandbytes | 4-bit loading, no fine-tuning |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) | Small, fast, 384-dim, well-supported |
| Vector index | FAISS (faiss-cpu) | Standard, free, fast nearest-neighbour search |
| Chunking | langchain-text-splitters | Off-the-shelf overlapping chunker |
| Eval data | HuggingFace datasets | SQuAD / TriviaQA loaders |
| Demo UI | Streamlit | Shows retrieved/pruned chunks + answer + flag live |
| Overflow compute | Google Colab (free T4, 16GB) | Only if one specific step won't fit local 4GB VRAM |

### 8.3 Development environment
Dev environment is **WSL2 Ubuntu**, not native Windows. The exact combination `faiss + torch + transformers + pandas/scikit-learn + datasets` imported together (required simultaneously by the real pipeline) caused a hard Windows DLL/ABI crash across multiple isolated bisection attempts (numpy version pinning, OpenMP workarounds, pyarrow pinning were all ruled out as the cause). The identical package combination was confirmed to import cleanly on Linux. GPU passthrough from the Windows host driver to WSL2 is confirmed working (RTX 3050 Ti, full 4GB visible via `nvidia-smi` inside WSL).

### 8.4 Module breakdown (as a table)
| Module | Responsibility |
|---|---|
| `chunker.py` | Split raw docs into overlapping passages |
| `indexer.py` | Embed chunks, build/query FAISS index |
| `pruner.py` | Single-chunk marginal IGP scoring (Chapter 7.2) |
| `generator.py` | Final answer generation + log-prob/entropy capture |
| `confidence.py` | 2-sample consistency check, combined score, apply frozen threshold |
| `eval_harness.py` | Run baseline vs. treatment across the eval set, log everything |
| `app.py` | Streamlit demo: question → retrieved/pruned chunks → answer → flag |

## Chapter 9 — Timeline (12 Weeks)
| Weeks | Milestone |
|---|---|
| 1–2 | Read both base papers + semantic entropy background. Set up Python env. Tutorial exercises: embed sentences, FAISS similarity search, generate text with local quantized model. *(Done.)* |
| 3–4 | Build baseline RAG pipeline (chunking → embedding → indexing → top-k retrieval → generation), no pruning/confidence yet. *(In progress — current stage.)* |
| 3–6 (parallel) | Build evaluation set: ~150–200 pairs from SQuAD/TriviaQA + ~80–150 hand-written custom-domain pairs. Split + cross-check between teammates. |
| 5–6 | Implement evidence pruning module (Chapter 7.2). |
| 7–8 | Implement confidence/hallucination signal (Chapter 7.3). |
| 9 | Core experiment: baseline vs. pruned retrieval across full eval set. Record accuracy, hallucination-flag rate, latency. |
| 10 | Ablations: vary pruning aggressiveness K, plot calibration, analyze recent-news subset separately. |
| 11 | Build Streamlit demo. |
| 12 (early Nov) | Report writing, slides, rerun broken experiments, defense rehearsal. |

**Role split** (both teammates should understand the whole pipeline for the viva; day-to-day leads only):
- Teammate A: baseline pipeline, pruning module, core experiment runs.
- Teammate B: evaluation set construction, confidence-scoring module, demo interface.
- Both: literature review, ablation analysis, report writing, defense prep.

## Chapter 10 — Evaluation Plan
### 10.1 Primary metric (put in a highlighted "PRIMARY METRIC" callout box)
*"Hallucination-flag rate, comparing (a) baseline (no pruning) vs. (b) pruned (treatment) — the % of answers flagged low-confidence in each condition. This is the number that proves whether pruning helps, not overall accuracy alone, which could hide the exact effect being tested."*

### 10.2 Full metric set (as a table)
| Metric | What it measures |
|---|---|
| Answer accuracy | Exact-match/F1 token overlap, plus a semantic-match check (does a model judge two answers as meaning the same thing) to handle fair paraphrasing |
| Hallucination-flag rate | % of answers flagged low-confidence — compared between baseline and pruned conditions — the project's core result |
| Calibration (ECE) | Does the confidence score actually correlate with real correctness? (Chapter 7.4, Chapter 3.11) |
| Token / latency cost | How much pruning reduces tokens fed to the generator, and the effect on response time |
| Abstention correctness | Using SQuAD 2.0's unanswerable questions — does the system correctly decline to answer rather than fabricate? |

### 10.3 Two-condition comparison design
Explain plainly: every question in the eval set (minus the calibration split) is run through both the baseline pipeline and the treatment (pruned) pipeline. Because retrieval, the underlying model, and the confidence-scoring method are identical in both runs — only the pruning step differs — any difference in flag rate can be attributed to pruning specifically, not to some other confound.

## Chapter 11 — Risks & Mitigations
| Risk | Likelihood | Mitigation |
|---|---|---|
| CUDA / VRAM out-of-memory (4GB is tight) | Near-certain at least once | 4-bit quantization throughout; batch single-chunk drafts; Colab T4 as overflow for any one stuck step |
| Package version mismatches (torch/transformers/bitsandbytes) | Common, especially first weeks | Already hit and resolved once (native-Windows DLL crash → WSL2 migration, Chapter 8.3); `requirements.txt` pins a known-good Linux combination |
| Pruning doesn't help as much as hoped | Plausible | Still a valid, reportable finding — the claim is "does it reduce flag rate," and a null/small result is real evidence, not failure |
| Confidence signal doesn't correlate well with correctness initially | Expected | Needs tuning (the 0.5/0.5 weighting is provisional); the calibration split exists precisely to catch and fix this before the frozen threshold is set |
| Custom-corpus topic not yet chosen | Open item | Needs a decision this cycle |

Add a callout box: *"Why not just tweak temperature to fix hallucination? Temperature controls output randomness, not correctness — a model can be confidently wrong even at temperature 0. Lowering temperature makes wrong answers more consistent, not more correct. Temperature is used deliberately in exactly one place — the 2-sample consistency check — where disagreement even at low temperature is itself the signal."*

Add an ethics note callout: *"All data sources are public (SQuAD, TriviaQA, public news articles, Wikipedia) — no private or college-internal documents are used (confirmed unavailable, not pursued further). The confidence-flagging mechanism is framed as a transparency aid, not a guarantee — a low flag rate does not mean zero hallucination, and the report states that limitation explicitly."*

## Chapter 12 — Quick-Reference Glossary
Format exactly like the reference example: each term as a bold heading, one to three sentences of plain-language explanation below, in the light callout-box style, one per term.

- **Token** — A word or word-fragment — the unit an LLM generates one at a time.
- **Embedding** — A numeric vector representing a piece of text's meaning, positioned so similar-meaning texts land close together.
- **Cosine similarity** — A score from -1 to 1 measuring how aligned two vectors are; the standard similarity measure for embeddings.
- **FAISS** — A library for fast nearest-neighbour search over large sets of embedding vectors.
- **Chunking** — Splitting long documents into shorter, overlapping passages before embedding.
- **RAG (Retrieval-Augmented Generation)** — Retrieving relevant text and feeding it to an LLM as context before it answers, instead of relying only on memorized training knowledge.
- **Hallucination** — A fluently stated but factually false model output.
- **Temperature** — A generation setting controlling output randomness; higher = more varied, lower = more deterministic. Does not control correctness.
- **Log-probability** — How likely the model considered the token it actually picked; near 0 = confident, very negative = unlikely pick.
- **Entropy** — How spread out the model's probability distribution was over possible next tokens; low = decisive, high = torn between many options.
- **Calibration** — Whether a confidence score's stated probability matches its actual, empirical accuracy rate.
- **ECE (Expected Calibration Error)** — A single number summarizing the average gap between stated confidence and observed accuracy, across confidence bins.
- **Reliability diagram** — A plot of stated confidence (x-axis) against observed accuracy (y-axis) per bin; a perfectly calibrated system traces the diagonal.
- **ROC curve / Youden's J** — A curve trading off true-positive vs. false-positive rate across possible thresholds; Youden's J (sensitivity + specificity − 1) picks the threshold that best balances both.
- **NDCG** — A retrieval-ranking quality metric; measures how well-ordered retrieved results are by relevance, independent of whether they actually help a downstream task.
- **Information Gain Pruning (IGP)** — Scoring retrieved passages by how much they increase the generator's own decisiveness, rather than by similarity to the query.
- **Semantic entropy** — Entropy computed over meaning-equivalent clusters of multiple sampled generations, rather than over exact-string outputs.
- **4-bit quantization** — Storing a model's weights in 4-bit precision instead of the usual 16/32-bit, shrinking memory footprint enough to fit large models on small GPUs, at some accuracy cost.
- **Confidence margin** *(note: not used by this project's design, but define it if it comes up in questions)* — n/a, omit unless useful.

## Chapter 13 — Review 2 Presentation Script
Write a speaking script with two voices, "Teammate A" and "Teammate B" (as callout-box style turns, alternating colors, like the example's "Slide N — Title" boxes with a suggested duration each). Base it on this content (expand naturally in your own words, keep it around 7–9 minutes total spoken):

**Teammate A — opening (~30s):** Introduce the project title and one-line description; state that A covers problem + literature, B covers methodology + system design.

**Teammate A — motivation (~60s):** RAG grounds LLMs in real documents but has two open failure modes: (1) similarity-based retrieval doesn't guarantee useful evidence — retrieval-relevance metrics correlate weakly with downstream answer quality; (2) RAG has no way to notice when the generator is uncertain or misreading the evidence it was given.

**Teammate A — literature review (~60s):** 17 papers across three clusters — evidence pruning/context compression (anchored by Song et al. 2026's Information Gain Pruning), hallucination detection via internal signals (anchored by van Dijk 2026's attention-divergence work, building on Farquhar et al.'s semantic entropy in *Nature* and Kuhn et al. at ICLR), and RAG evaluation/closest related systems (HAARAG, PruningRAG).

**Teammate A — the gap (~50s):** HAARAG uses surface embedding similarity for both its retrieval-confidence and hallucination checks, and auto-regenerates on low alignment. PruningRAG prunes across multiple knowledge sources and checks hallucination with an external LLM judge. This project keeps pruning generator-utility-based and the confidence signal internal to the model, and deliberately does not auto-regenerate — testing one clean causal question.

**Teammate B — methodology (~60s):** Five-stage pipeline (chunk, embed/index, retrieve, prune, generate+score); every question runs through it twice during evaluation — baseline (skip pruning) and treatment (pruning active) — so only pruning differs between runs.

**Teammate B — pruning mechanism (~60s):** Explain single-chunk marginal IGP scoring in plain terms (draft with no context vs. draft with one chunk, take the difference, keep the top few chunks by that gain).

**Teammate B — confidence signal (~60s):** Explain token entropy + 2-sample low-temperature consistency check in plain terms, and why disagreement at low temperature is meaningful.

**Teammate B — calibration & evaluation (~50s):** The threshold is frozen from a held-out calibration split before ever looking at pruned-condition results, keeping the flag-rate comparison a fair causal test; eval set combines ~150–200 public benchmark pairs with 80–150 custom hand-written pairs.

**Teammate A — closing (~30s):** Summarize the core test — does generator-utility pruning reduce how often an internal uncertainty signal flags the system's own answers — and note this specific comparison wasn't found run elsewhere in the literature review. Thank the panel, invite questions.

## Chapter 14 — References
List these exactly (numbered list, hanging indent, small font like the example's reference chapter):

1. Song, Z., Zhou, Y., Kong, X., Jiao, J., Bao, X., You, X., Shi, X., Zhou, Y., Qi, H. (2026). Less is More for RAG: Information Gain Pruning for Generator-Aligned Reranking and Evidence Selection. *arXiv:2601.17532.*
2. van Dijk, G. (2026). Detecting Hallucinations in Large Language Models via Internal Attention Divergence Signals. Utrecht University. *arXiv:2605.05025.*
3. Farquhar, S., Kossen, J., Kuhn, L., Gal, Y. (2024). Detecting hallucinations in large language models using semantic entropy. *Nature*, 630, 625–630.
4. Kuhn, L., Gal, Y., Farquhar, S. (2023). Semantic Uncertainty: Linguistic Invariances for Uncertainty Estimation in Natural Language Generation. *ICLR 2023.*
5. Kossen, J. et al. (2024). Semantic Entropy Probes: Robust and Cheap Hallucination Detection in LLMs. *arXiv:2406.15927.*
6. Uncertainty Quantification for Language Models: A Suite of Black-Box, White-Box, LLM-Judge, and Ensemble Scorers. (2025). *arXiv:2504.19254.*
7. Large Language Models Hallucination: A Comprehensive Survey. (2025). *arXiv:2510.06265.*
8. AttentionRAG: Attention-Guided Context Pruning in Retrieval-Augmented Generation. (2025). *arXiv:2503.10720.*
9. MacRAG: Compress, Slice, and Scale-up for Multi-Scale Adaptive Context RAG. (2025). *arXiv:2505.06569.*
10. XProvence: Zero-Cost Multilingual Context Pruning for Retrieval-Augmented Generation. (2026). *arXiv:2601.18886.*
11. Less Is More: Elevating RAG via Performance-Driven Context Compression. (2026). *arXiv:2508.19282.*
12. Jiang, H. et al. (2024). LLMLingua-2: Data Distillation for Efficient and Faithful Task-Agnostic Prompt Compression. *arXiv:2403.12968.*
13. Jiang, H. et al. (2023). LongLLMLingua: Accelerating and Enhancing LLMs in Long Context Scenarios via Prompt Compression. *arXiv:2310.06839.*
14. Yu, S. et al. (2025). Multi-Source Knowledge Pruning for Retrieval-Augmented Generation: A Benchmark and Empirical Study. *ACM CIKM '25.* *arXiv:2409.13694.*
15. Annapurna, Santhosha (2026). Hallucination-Aware Adaptive Retrieval-Augmented Generation for Knowledge-Grounded Question Answering Systems. *IJRTI*, Vol. 11, Issue 3.
16. RE-RAG: Improving Open-Domain QA Performance and Interpretability with Relevance Estimator. (2024). *EMNLP 2024.*
17. PruneHal: Reducing Hallucinations in Multimodal Large Language Models through Adaptive KV Cache Pruning. (checked during literature review, ruled out as unrelated — different domain, multimodal/vision, not text retrieval.) *arXiv:2510.19183.*

Add a closing note in small italic text: *"Full paper titles, author lists, and DOIs should be re-verified against the original sources before inclusion in a formal academic bibliography/citation list."*

---

# SLIDE DECK CONTENT (Deliverable 2, 18 slides)

Context: this is for **Review 2** of BCSE497J Project I at VIT Chennai — a panel review. The official rubric emailed to the team was: **Knowledge on Domain/Problem Statement (5 marks) · Literature Review, minimum 15 recent papers (5 marks) · Design of Proposed Methodology (5 marks) · Module Description/System Design (5 marks)**. Structure the deck so every rubric line is clearly, visibly covered.

1. **Title** — Project title "Uncertainty-Aware Evidence Pruning for Hallucination-Resistant RAG"; subtitle: one-line description (pruning by generator-utility + internal-signal hallucination flagging, testing whether one causes a reduction in the other); team `[Your Name] & [Teammate Name]`, guide `[Guide Name]`, "SCOPE, VIT Chennai".
2. **Agenda** — two columns: (motivation & problem, literature review, research gap, objectives & scope) / (proposed methodology, system/module design, evaluation plan, feasibility/risks/timeline).
3. **Motivation** — two side-by-side cards: "① Retrieval quality ≠ generation quality" and "② RAG doesn't know when it's guessing" (text from Chapter 2 above). Closing line: "This project asks: if we fix (1) with a generator-utility pruning method, does that measurably reduce (2)?"
4. **Problem statement** — large highlighted box with the one-line research question (Chapter 4 above); two supporting bullets below it.
5. **Objectives & scope** — bullet list from Chapter 5; italic scope-boundary line about no auto-regeneration.
6. **Literature review overview** — three cards: Cluster A (evidence pruning & compression, 8 papers, anchor Song et al. 2026), Cluster B (hallucination & uncertainty, 6 papers, anchor van Dijk 2026), Cluster C (RAG evaluation & closest systems, 3 papers).
7. **Literature review — Cluster A table** — a real table listing: Song et al. 2026 (IGP, base paper), AttentionRAG, MacRAG, XProvence, "Less Is More" compression paper, LLMLingua-2/LongLLMLingua, PruningRAG (closely related) — one-line core idea each (pull from references list above).
8. **Literature review — Cluster B table** — van Dijk 2026 (base paper), Farquhar et al. 2024 *Nature*, Kuhn et al. 2023 ICLR, Kossen et al. 2024, UQ Suite 2025, Hallucination Survey 2025 — one-line core idea each.
9. **Research gap** — the comparison table from Chapter 6.3 (HAARAG vs. PruningRAG vs. this project), plus the closing line about isolating a clean causal test.
10. **Proposed methodology — pipeline diagram** — the five-stage pipeline diagram (native PowerPoint shapes/connectors): Chunking → Embedding+Indexing → Retrieval → [Evidence Pruning, highlighted in amber, "skipped in baseline"] → Generation+Confidence. Show both a dashed baseline path (skips pruning) and a solid amber treatment path (through pruning), as two distinguishable arrow routes.
11. **Proposed methodology — IGP pruning mechanism** — the 5-step list from Chapter 7.2 (baseline confidence, per-chunk confidence, info gain formula, rank & keep, final generation).
12. **Proposed methodology — confidence signal** — two cards, "(a) Token-level entropy" and "(b) 2-sample consistency", plus the confidence formula and the frozen-threshold line.
13. **System / module design** — a real table of the 7 modules from Chapter 8.4, plus a stack line (Python 3.11, Qwen2.5-1.5B-Instruct 4-bit, sentence-transformers, FAISS, Streamlit, WSL2 Ubuntu).
14. **Evaluation plan** — two columns: eval-set composition (Chapter 8.1) and metrics list (Chapter 10.2).
15. **Feasibility & risk** — the risk/mitigation table from Chapter 11 (trim to the 4 most important rows for slide space).
16. **Timeline** — the 12-week table from Chapter 9, condensed to fit one slide, with the current week (3–4) marked.
17. **Contribution / what this adds** — 3 bullets: the combination (generator-utility pruning + internal confidence signal) as one coherent pipeline; the controlled causal experiment nobody else runs; full reproducibility on free-tier/low-VRAM hardware, ₹0 budget, no fine-tuning.
18. **Thank you / Q&A** — closing slide.

---

# Final checklist before you deliver
- [ ] PDF has a real, working, hyperlinked table of contents with correct page numbers.
- [ ] Every content page has a visible page number in the footer.
- [ ] Every chapter starts on a new page.
- [ ] All 17 references appear, formatted consistently.
- [ ] The glossary has all 18 terms listed above.
- [ ] The PPTX has exactly 18 slides matching the outline above, uses real native tables/shapes (not images), and uses the specified color palette rather than default PowerPoint styling.
- [ ] Both files are saved with the exact filenames given above.
- [ ] Skim both outputs once yourself and confirm nothing reads as a placeholder or is visibly cut off/overlapping.
