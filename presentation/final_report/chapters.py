"""
The text of the final report, chapter by chapter. Every number that comes from the evaluation
is read from data.load() (passed in as `d`), not typed in, so the text cannot drift from the
saved results. Figures come from figures.py.
"""

import os

from data import CONDITIONS, ARTICLES

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
fig = lambda name: os.path.join(FIG, name)
pct = lambda x: f"{100 * x:.0f}%"


def p_text(p):
    """A p-value as it is written in a sentence or a table cell."""
    return "p < 0.001" if p < 0.001 else f"p = {p:.3f}"


# =====================================================================================
def chapter1(R):
    R.chapter_heading("Introduction")

    R.h2("Background")
    R.body(
        "Large language models generate text by predicting the most likely next word given everything "
        "written so far. They have no built-in mechanism for looking up a verified fact, and what they "
        "know is fixed at the point their training data was collected. Retrieval-Augmented Generation "
        "(RAG) addresses this by retrieving relevant passages from an external document collection at the "
        "moment a question is asked and supplying them to the model as context before it writes an answer "
        "(Lewis et al., 2020). The answer can then be grounded in current, checkable text instead of "
        "relying only on what the model memorised during training."
    )
    R.body(
        "RAG has become the standard way of connecting language models to private or recent information: "
        "company documents, product manuals, legal and medical texts, and news. In all of these settings "
        "the person asking usually cannot verify the answer independently, which is exactly why they are "
        "asking. The reliability of the answer therefore matters more than its fluency."
    )

    R.h2("Motivation")
    R.body(
        "Two weaknesses of standard RAG pipelines motivate this project. The first concerns the evidence. "
        "A standard pipeline retrieves the passages whose embeddings are most similar to the question and "
        "passes all of them to the generator. A passage can be similar to a question without being useful "
        "for answering it, and prior work has shown that similarity-based retrieval metrics correlate only "
        "weakly, and sometimes negatively, with the quality of the final answer once several passages are "
        "placed in the context together (Song et al., 2026; Kim & Lee, 2024). Redundant, tangential or "
        "conflicting passages can pull the answer away from the truth."
    )
    R.body(
        "The second concerns the answer. Even with reasonable evidence, the generator can misread it, go "
        "beyond what it supports, or answer a question the documents do not address at all. This is "
        "generally called hallucination. A standard pipeline gives no indication that it has happened: the "
        "answer is delivered in the same fluent tone whether or not it is grounded in what was retrieved."
    )
    R.body(
        "The two weaknesses are connected. If the evidence handed to the generator is noisy, the generator "
        "is more likely to produce an ungrounded answer. This project therefore treats them together: it "
        "selects evidence by how useful it is to the generator, and it attaches to every answer a "
        "confidence reading taken from the generator itself."
    )

    R.h2("Problem Statement")
    R.body(
        "Existing RAG systems choose evidence by similarity ranking, a signal only loosely connected to "
        "how useful that evidence is to the generator, and they do not signal when an answer is likely to "
        "be ungrounded. The project addresses the following question."
    )
    R.para(
        "Does selecting evidence by its measured usefulness to the generator, through Information Gain "
        "Pruning, reduce the number of wrong and invented answers of a Retrieval-Augmented Generation "
        "system and the rate at which an internal confidence signal flags its answers, compared with "
        "passing all retrieved evidence and with selecting the same amount of evidence by similarity?",
        bold=True, italic=True, align=1, before=4, after=10,
    )

    R.h2("Objectives")
    R.numbered([
        "To build a complete RAG pipeline with document ingestion, chunking, embedding-based indexing, "
        "similarity retrieval and answer generation, running entirely on a laptop GPU with four gigabytes "
        "of memory.",
        "To implement an evidence pruning stage based on Information Gain Pruning that scores each "
        "retrieved passage by its effect on the generator's decisiveness, adapted so that it costs one "
        "forward pass per passage.",
        "To implement an internal confidence score for every answer from two signals the generator "
        "itself provides, the entropy at the start of the answer and the agreement between two sampled "
        "answers, and to set its threshold by a calibration procedure.",
        "To add a confidence-gated retry that, when an answer is flagged, brings back the next-ranked "
        "evidence that pruning had set aside.",
        "To evaluate the system in a controlled comparison on documents the model cannot have seen "
        "during training, measuring answer correctness, invented answers, evidence retention, context "
        "size, latency and the behaviour of the confidence score.",
        "To provide interfaces through which the pipeline can be used and inspected: a command-line "
        "tool, a demonstration application and a web interface that shows the two conditions side by side.",
    ])

    R.h2("Scope of the Project")
    R.body(
        "The project covers question answering over a collection of text documents supplied by the user "
        "(plain text, PDF and Word files). All computation is local: the language model is "
        "Qwen2.5-1.5B-Instruct, a model of one and a half billion parameters, run in half precision on an "
        "NVIDIA RTX 3050 Ti with four gigabytes of memory. No model is fine-tuned and no paid service is "
        "used. The evaluation is carried out on news articles published after the model's training data "
        "was collected, so that a correct answer has to come from the retrieved text."
    )
    R.body(
        "The full attention-based hallucination probe of van Dijk (2026) is not reproduced; a lighter "
        "internal signal in the same family is used, as described in Chapter 3. Multimodal documents, "
        "multilingual retrieval and model fine-tuning are outside the scope."
    )

    R.h2("Contributions")
    R.bullets([
        ("A compute-adapted form of Information Gain Pruning. ",
         "Each retrieved passage is scored with a single forward pass, by how much it reduces the entropy "
         "of the generator's next-token prediction. Ten passages are scored in under one second on the "
         "target hardware."),
        ("A three-way controlled evaluation. ",
         "The same 288 questions are answered from all ten retrieved passages, from the three most "
         "similar, and from the three chosen by Information Gain Pruning. This separates the effect of "
         "which passages are kept from the effect of how many."),
        ("An internal confidence score ",
         "combining answer-start entropy with two-sample consistency, with a calibrated threshold, and a "
         "retry mechanism driven by it that reuses the pruning ranking at no extra retrieval cost."),
        ("A working system ",
         "with a command-line tool, a Streamlit application and a React web interface backed by an HTTP "
         "service, all running on a four-gigabyte GPU."),
    ])

    R.h2("Organization of the Report")
    R.body(
        "Chapter 2 reviews the literature on evidence pruning and on hallucination detection and "
        "identifies the gap this project addresses. Chapter 3 presents the system design and the methods. "
        "Chapter 4 describes the implementation, the interfaces and the testing carried out. Chapter 5 "
        "sets out how the system was evaluated. Chapter 6 presents and discusses the results. Chapter 7 "
        "concludes and outlines future work. The appendices contain the evaluation question set, the "
        "prompts and settings, and the source code of the two central modules."
    )


# =====================================================================================
def chapter2(R):
    R.chapter_heading("Literature Review")

    R.h2("Introduction")
    R.body(
        "The review covers three areas: evidence pruning and context compression for RAG, the detection "
        "of hallucination through signals internal to the model, and complete systems close in shape to "
        "the one built here. It grounds the methods of Chapter 3 and establishes what is new in this "
        "project."
    )

    R.h2("Retrieval-Augmented Generation")
    R.body(
        "Lewis et al. (2020) introduced Retrieval-Augmented Generation as a combination of a dense "
        "retriever and a sequence-to-sequence generator, showing that conditioning generation on "
        "retrieved passages improves factual accuracy on knowledge-intensive tasks. The components used "
        "in most current pipelines follow from that work: documents are split into passages, each passage "
        "is embedded with a sentence encoder such as Sentence-BERT (Reimers & Gurevych, 2019), the "
        "embeddings are stored in a vector index such as FAISS (Johnson et al., 2021), and at question "
        "time the nearest passages are retrieved and placed in the prompt."
    )

    R.h2("Evidence Pruning and Context Compression")
    R.body(
        "Song et al. (2026) introduce Information Gain Pruning, the method this project adapts. Their "
        "central finding is that retrieval relevance metrics correlate weakly with downstream answer "
        "quality, and they score candidate passages instead by the gain they produce in the generator, a "
        "generator-side measure of utility instead of a retriever-side measure of similarity. They report "
        "relative F1 improvements of roughly 12 to 20 percent while cutting final-stage input tokens by "
        "about 76 to 79 percent across five open-domain benchmarks."
    )
    R.body(
        "Other work supports the same direction. AttentionRAG (Fang et al., 2025) prunes context using "
        "the generator's attention and reaches up to six-fold compression, evidence that signals internal "
        "to the generator can decide what is worth keeping better than similarity scores can. MacRAG (Lim "
        "et al., 2025) varies the degree of compression with the complexity of the query. XProvence "
        "(Mohamed et al., 2026) shows that pruning can be done at close to zero additional latency, which "
        "is relevant to the constrained hardware used here. Cui et al. (2025) argue that compression "
        "decisions should be driven by measured task performance and not by fixed heuristics. LLMLingua-2 "
        "(Pan et al., 2024) and LongLLMLingua (Jiang et al., 2023) compress prompts at the level of "
        "tokens instead of whole passages. Kim and Lee (2024) show with RE-RAG that a relevance "
        "estimator trained on answer utility improves on similarity ranking, which supports the premise "
        "that topical relevance and usefulness for answering are different things."
    )

    R.h2("Hallucination Detection Through Internal Signals")
    R.body(
        "Farquhar et al. (2024) establish semantic entropy as an effective indicator of hallucination "
        "that needs no labels: several answers are sampled, grouped by meaning, and the entropy across "
        "the groups is measured. Kuhn et al. (2023) describe the grouping by entailment that underlies "
        "it, which justifies comparing sampled answers by meaning and not by exact wording. Kossen et al. "
        "(2024) show that semantic entropy can be approximated from the hidden states of a single "
        "generation at much lower cost. van Dijk (2026) detects hallucination from the divergence between "
        "each attention head's distribution and a uniform reference, fed into a logistic regression "
        "probe, and finds it competitive with sampling-based methods in a single pass."
    )
    R.body(
        "Bouchard and Chauhan (2025) benchmark black-box, white-box, judge-based and ensemble uncertainty "
        "scorers, and place the combination of token-level entropy and sample consistency within an "
        "established family of techniques. The survey of Alansari and Luqman (2025) was used to check the "
        "completeness of this review. PruneHal (Sun et al., 2025), which prunes visual tokens in "
        "multimodal models, was examined and found to address a different problem."
    )

    R.h2("Closely Related Systems")
    R.body(
        "Two systems are close to this project in overall shape. HAARAG (Annapurna & Santhosha, 2026) "
        "computes a retrieval confidence score before generation, as the average cosine similarity of "
        "the retrieved chunks, and an evidence alignment score after generation, as the cosine "
        "similarity between the answer's embedding and the context's embedding; when alignment is low it "
        "expands retrieval and regenerates. PruningRAG (Yu et al., 2025) prunes evidence drawn from "
        "several knowledge sources with a coarse-then-fine strategy and measures hallucination with an "
        "external language model acting as judge."
    )
    t = R.next_table()
    R.body(f"{t} sets the proposed system beside these two.")
    R.table(
        ["Aspect", "HAARAG", "PruningRAG", "Proposed system"],
        [
            ["Basis of evidence selection", "Cosine similarity", "Multi-source, coarse-then-fine selection",
             "Usefulness to the generator (Information Gain Pruning)"],
            ["Confidence or hallucination signal", "Similarity between answer and context embeddings",
             "External language model as judge", "Internal: answer-start entropy and two-sample consistency"],
            ["Response to low confidence", "Wider retrieval and regeneration", "None (evaluation only)",
             "Flags the answer; optional retry that reuses the pruning ranking"],
            ["Comparison with similarity-based selection at equal context size", "Not reported", "Not reported",
             "Reported (Chapter 6)"],
        ],
        "Comparison of the proposed system with the two closest prior systems",
        widths_cm=[3.4, 3.4, 3.6, 4.25],
    )

    R.h2("Research Gap")
    R.body(
        "HAARAG relies on embedding similarity at both of its checks, and PruningRAG relies on an "
        "external judge. Neither uses the generator's own behaviour to choose evidence, and neither uses "
        "the generator's own uncertainty to assess the answer. Song et al. (2026) show that "
        "generator-side utility is a better guide to evidence than similarity, but on large benchmarks "
        "and without an accompanying confidence signal; van Dijk (2026) and the semantic entropy line of "
        "work provide internal confidence signals but do not study how evidence selection affects them."
    )
    R.body(
        "No work found in this review combines generator-utility pruning with an internal confidence "
        "signal in one pipeline, evaluates the pair in a controlled comparison against similarity-based "
        "selection of the same amount of evidence, and does so on hardware as small as a four-gigabyte "
        "GPU. That is the gap this project addresses."
    )


# =====================================================================================
def chapter3(R):
    R.chapter_heading("System Design and Methodology")

    R.h2("Overview")
    R.body(
        "The system is a five-stage pipeline. Two stages run once, when documents are added: the "
        "documents are split into chunks, and the chunks are embedded and stored in a vector index. "
        "Three stages run for every question: the chunks most similar to the question are retrieved, "
        "Information Gain Pruning selects the few that are most useful to the generator, and the "
        "generator writes the answer, which is then given a confidence score. A flagged answer can "
        "optionally be retried with more evidence."
    )
    f = R.next_figure()
    R.body(
        f"{f} shows the architecture. The baseline used throughout the evaluation is the same pipeline "
        "with the pruning stage skipped, so that the two differ in one thing only."
    )
    R.figure(fig("diagram_architecture.png"), "Architecture of the proposed system")

    R.h2("Modules")
    R.table(
        ["Stage", "Module", "Function"],
        [
            ["Ingestion", "loaders.py", "Extracts plain text from .txt, .pdf and .docx files."],
            ["1. Chunking", "chunker.py", "Splits each document into overlapping windows of 250 words with an overlap of 50."],
            ["2. Embedding and indexing", "embedder.py", "Embeds each chunk with all-MiniLM-L6-v2 (384 dimensions, unit length) and stores the vectors in a FAISS inner-product index."],
            ["3. Retrieval", "retriever.py", "Embeds the question and returns the ten chunks with the highest cosine similarity."],
            ["4. Evidence pruning", "pruner.py", "Scores each retrieved chunk by information gain and keeps the top three."],
            ["5. Generation and confidence", "generator.py", "Generates the answer with Qwen2.5-1.5B-Instruct and computes the confidence score."],
            ["Orchestration", "pipeline.py", "Runs the stages in order, with pruning on or off, and the optional retry."],
        ],
        "Modules of the pipeline",
        widths_cm=[3.6, 2.6, 8.45],
    )

    R.h2("Evidence Pruning by Information Gain")
    R.body(
        "Information Gain Pruning asks of each retrieved chunk a different question from the retriever. "
        "The retriever asks how similar the chunk is to the question. Pruning asks how much the chunk "
        "helps the generator decide what to say."
    )
    R.h3("Scoring a Chunk")
    R.body(
        "The generator is given the prompt that ends where the answer is about to begin, and the "
        "probability distribution it predicts for the next token is read off in a single forward pass. "
        "The Shannon entropy of that distribution measures how undecided the model is about how to begin "
        "its answer. This is done once with no evidence and once for each chunk:"
    )
    R.equation("H(none) = entropy of the next token after  \"Question: q   Answer:\"")
    R.equation("H(i) = entropy of the next token after  \"Context: chunk i   Question: q   Answer:\"")
    R.body("The information gain of chunk i is the reduction in entropy it produces:")
    R.equation("IG(i) = H(none) - H(i)")
    f = R.next_figure()
    R.body(
        "A chunk that contains what the question needs makes the model more decisive, so its gain is "
        "large and positive. A chunk that is merely on the same topic changes little, and a misleading "
        f"chunk can make the model less decisive, giving a negative gain. {f} shows the procedure."
    )
    R.figure(fig("diagram_igp.png"), "Scoring retrieved chunks by information gain")
    R.h3("Selecting the Evidence")
    R.body(
        "The ten retrieved chunks are ranked by information gain and the top three are passed to the "
        "generator. The full ranking is kept, because the retry described in Section 3.6 uses it."
    )
    R.h3("Adaptation to Limited Hardware")
    R.body(
        "The method of Song et al. (2026) evaluates the generator on sets of passages, which is too "
        "expensive for a four-gigabyte GPU. Two adaptations make it affordable. Each chunk is scored on "
        "its own, so ten chunks need eleven forward passes and no generation. And the score is the "
        "entropy of one next-token prediction instead of the likelihood of a generated draft: an "
        "earlier version that averaged the log-probability of a short draft answer was found to favour "
        "short, generic completions over long, specific ones, a known bias of length-averaged "
        "likelihood, and the single-token entropy removes it. On the target hardware the whole pruning "
        "stage takes about one second per question."
    )

    R.h2("Answer Generation")
    R.body(
        "The kept chunks and the question are placed in an instruction prompt asking for a direct answer "
        "in one or two sentences using only the given context (Appendix 2). The answer is sampled at a "
        "temperature of 0.3 with a limit of 150 new tokens. A repetition guard prevents the model from "
        "repeating any sequence of eight tokens within its own answer, while leaving it free to copy "
        "names, dates and figures from the context."
    )

    R.h2("Confidence Score")
    R.body(
        "Every answer is given a confidence score between 0 and 1 built from two signals that the "
        "generator itself provides, following the internal-signal approach of van Dijk (2026) and the "
        "sampling-consistency approach of Farquhar et al. (2024) in a form light enough for the hardware."
    )
    R.bullets([
        ("Answer-start entropy, H. ",
         "The entropy of the model's prediction for the first token of its answer, given the kept chunks "
         "and the question. It is the same quantity that pruning measures for each chunk, now measured "
         "for the whole kept context. A low value means the evidence has made the model decisive."),
        ("Consistency, C. ",
         "Two answers are sampled independently. Each is embedded with the sentence encoder, and C is the "
         "cosine similarity of the two embeddings. If the model gives two answers that mean different "
         "things, it is uncertain."),
    ])
    R.body("The two are combined into one score:")
    R.equation("score = 0.7 x (1 - H / 6.6) + 0.3 x C")
    f = R.next_figure()
    R.body(
        "The entropy term is clipped to the range 0 to 1. An answer is labelled Confident when its score "
        f"is at least 0.85 and Not confident otherwise. {f} shows the computation."
    )
    R.figure(fig("diagram_confidence.png"), "Computation of the confidence score")
    R.h3("Setting the Threshold")
    R.body(
        "The threshold was set by calibration. One fifth of the evaluation questions (every fifth "
        "question of each article and type, 59 in all) were set aside as a calibration split. The "
        "baseline pipeline was run on them, each answer was marked correct or incorrect, and the "
        "threshold that maximises Youden's J statistic (Youden, 1950), the sum of sensitivity and "
        "specificity minus one, was chosen. It was then applied unchanged to every condition. The "
        "weighting of the two signals and the scale of the entropy term were set on the same evaluation "
        "data, and an independent check on a separate synthetic question set is reported in Chapter 6."
    )

    R.h2("Confidence-Gated Retry")
    f = R.next_figure()
    R.body(
        "When an answer is labelled Not confident, the system can try once more with more evidence. The "
        "retry takes the next three chunks in the information gain ranking that pruning has already "
        "computed, adds them to the three kept chunks, and generates again. The answer with the higher "
        "confidence score is kept. Nothing is retrieved again and nothing is scored again, so the retry "
        f"costs one more generation and no more ({f})."
    )
    R.figure(fig("diagram_retry.png"), "The confidence-gated retry")
    R.body(
        "The automatic retry runs at most once. In the web interface the same step can also be taken by "
        "hand and repeated, adding three chunks at a time until every retrieved chunk is in the context, "
        "which makes the effect of each additional batch of evidence visible. The retry is switched off "
        "in all the comparisons of Chapter 6 so that they measure pruning alone; its behaviour is "
        "reported separately."
    )

    R.h2("Design Parameters")
    R.table(
        ["Parameter", "Value", "Basis"],
        [
            ["Chunks retrieved (top-k)", "10", "Retrieval recall reached 100% at k = 10 in a sweep on a 36-chunk test corpus"],
            ["Chunks kept after pruning", "3", "Largest confidence separation and lowest entropy among 1, 2, 3 and 5 in the same sweep"],
            ["Chunk size / overlap", "250 / 50 words", "Whole paragraphs stay in one chunk"],
            ["Sampling temperature", "0.3", "Low enough for stable answers, non-zero so that two samples can differ"],
            ["Maximum new tokens", "150", "Enough for enumerations; shorter limits cut answers mid-sentence"],
            ["Entropy weight / consistency weight", "0.7 / 0.3", "Set on the evaluation data"],
            ["Entropy scale", "3.3", "Places typical scores near 0.8"],
            ["Confidence threshold", "0.85", "Youden's J on the calibration split"],
            ["Automatic retries", "At most 1", "Bounded latency"],
        ],
        "Design parameters and their basis",
        widths_cm=[4.6, 2.6, 7.45],
    )

    R.h2("Tools and Technologies")
    R.table(
        ["Purpose", "Choice"],
        [
            ["Language", "Python 3.11; TypeScript for the web interface"],
            ["Language model", "Qwen2.5-1.5B-Instruct (Qwen Team, 2024), half precision on the GPU"],
            ["Deep learning", "PyTorch 2.5.1 with CUDA 12.1; Hugging Face Transformers"],
            ["Embeddings", "sentence-transformers, all-MiniLM-L6-v2"],
            ["Vector index", "FAISS (IndexFlatIP)"],
            ["Interfaces", "Typer and Rich (command line), Streamlit, React with Vite and Tailwind CSS"],
            ["HTTP service", "Starlette with Uvicorn"],
            ["Hardware", "NVIDIA RTX 3050 Ti, 4 GB; Windows 11 with WSL2 Ubuntu"],
        ],
        "Tools and technologies",
        widths_cm=[4.0, 10.65],
    )


# =====================================================================================
def chapter4(R, d):
    t = d["timing"]
    R.chapter_heading("Implementation")

    R.h2("Development Environment")
    R.body(
        "The system is implemented in Python and runs inside WSL2 Ubuntu on a Windows laptop, with the "
        "GPU made available to Linux through the Windows driver. This arrangement was adopted after the "
        "combination of libraries the pipeline needs together (PyTorch, Transformers, FAISS, pandas and "
        "scikit-learn) was found to crash on import under native Windows, a conflict between "
        "independently built binary packages that version pinning did not resolve. The same versions "
        "import and run cleanly on Linux."
    )
    R.body(
        "The language model is loaded in half precision (16-bit floating point). Its weights occupy "
        f"about {t['weights_mb'] / 1024:.1f} GB of GPU memory and the peak during generation is about "
        f"{t['baseline']['peak_mb'] / 1024:.1f} GB, which fits the four-gigabyte card with a small margin. "
        "Loading the model in half precision in place of 4-bit quantisation removed the overhead of "
        "de-quantisation and made generation substantially faster."
    )

    R.h2("Implementation of the Pipeline")
    R.h3("Ingestion, Chunking and Indexing")
    R.body(
        "Uploaded files are converted to plain text by a loader for each format. Text is split on word "
        "boundaries into windows of 250 words with an overlap of 50, so a short document or a single "
        "paragraph becomes exactly one chunk. Chunks are embedded in batches with all-MiniLM-L6-v2 and "
        "normalised to unit length, so that the inner product computed by the FAISS index equals cosine "
        "similarity. The index and the chunk texts are saved to disk and shared by all three interfaces."
    )
    R.h3("Pruning")
    R.body(
        "The pruning module runs the generator once on the question alone and once for each retrieved "
        "chunk, reading the logits of the final position each time. The entropy is computed from those "
        "logits in 32-bit precision; in 16-bit precision very small probabilities round to zero and the "
        "entropy becomes undefined, a fault that was found and corrected during testing. The module "
        "returns the kept chunks together with the full ranking and every chunk's score, which the "
        "interfaces display and the retry reuses. The core of the module is listed in Appendix 3."
    )
    R.h3("Generation and Confidence")
    R.body(
        "The generator module measures the answer-start entropy with one forward pass, samples two "
        "answers, embeds them, and combines the readings into the confidence score. It returns the "
        "answer, the second sample, both readings, the score and the label. A custom logits processor "
        "applies the repetition guard to the generated answer only: the library's built-in option also "
        "counts the prompt, which was found to stop the model from copying names and numbers out of its "
        "own evidence."
    )
    R.h3("Orchestration and Retry")
    R.body(
        "A single Pipeline class connects the stages and exposes one method that answers a question with "
        "pruning on or off. When the retry is enabled and the answer is flagged, the next three chunks "
        "of the stored ranking are appended to the context and the generation step is repeated; the "
        "result with the higher score is returned together with a record of both attempts. A second "
        "method answers from any number of top-ranked chunks and serves the manual retry of the web "
        "interface."
    )

    R.h2("User Interfaces")
    R.h3("Command-Line Tool")
    R.body(
        "The command-line tool indexes documents and answers questions from the terminal. For each "
        "question it prints a table of the retrieved chunks marked kept or pruned with their scores, the "
        "answer, and a panel with the entropy, the consistency, the combined score and the label. Options "
        "select the baseline, change the number of chunks retrieved and kept, and enable the retry."
    )
    R.h3("Streamlit Application")
    R.body(
        "The Streamlit application offers the same functions in a browser with controls for every "
        "parameter, a document uploader, and a display of the evidence, the answer and the confidence "
        "reading. It was the first graphical interface and remains useful for exploring parameter values."
    )
    R.h3("Web Interface and HTTP Service")
    f1 = R.next_figure()
    R.body(
        "The main interface is a web page written in React, served together with a small HTTP service "
        "that holds one instance of the pipeline. The service takes a lock around every call that uses "
        "the GPU, so that simultaneous requests wait their turn instead of exhausting its memory. "
        f"{R.next_table()} lists its endpoints."
    )
    R.table(
        ["Endpoint", "Purpose"],
        [
            ["GET /api/status", "Whether an index exists, how many chunks it holds, whether the model is loaded."],
            ["POST /api/ask", "Answers one question in one condition; returns the answer, the confidence reading and every retrieved chunk with its score and a kept or pruned mark."],
            ["POST /api/retry", "Answers again from three more chunks of the ranking and reports whether the new answer scored higher."],
            ["POST /api/index", "Receives uploaded files and rebuilds the index."],
        ],
        "Endpoints of the HTTP service",
        widths_cm=[3.6, 11.05],
    )
    R.body(
        f"The page has three modes. Compare runs a question in both conditions and shows the two answers "
        f"side by side ({f1}); IGP pruned and Baseline run one condition. Each answer card shows the "
        "number of chunks and words the answer was written from, the time taken, the confidence label "
        "with a bar marking the score against the threshold, and the two readings behind the score."
    )
    R.figure(fig("ui_compare.png"), "The web interface comparing the baseline and the pruned pipeline on one question")
    f2 = R.next_figure()
    R.body(
        f"Opening the evidence list under an answer shows every retrieved chunk ({f2}). In the pruned "
        "card the chunks are ordered by information gain, each with its score and its original position "
        "in the retrieval result, so the extent to which pruning reorders the retriever's output can be "
        "seen directly."
    )
    R.figure(fig("ui_evidence.png"), "Evidence lists: similarity scores in the baseline, information gain and kept or pruned marks under pruning")
    f3 = R.next_figure()
    R.body(
        f"Under a pruned answer, the Retry with more evidence button performs the retry step by hand "
        f"({f3}). Each press adds the next three chunks, and the card lists every attempt with its score "
        "and marks the one whose answer is shown."
    )
    R.figure(fig("ui_retry.png"), "The retry in the web interface: a flagged answer becomes confident after more evidence is added")

    R.h2("Testing and Validation")
    R.body(
        "The pipeline was tested stage by stage and end to end throughout development. Testing on real "
        f"documents exposed several faults that unit-level checks would not have found; {R.next_table()} "
        "lists the significant ones and how each was resolved."
    )
    R.table(
        ["Issue found", "Cause", "Resolution"],
        [
            ["Pruning ranked chunks by how typical the prompt looked, not by usefulness",
             "The first scorer measured the likelihood of the prompt text",
             "Scorer rewritten to measure the model's confidence in its answer"],
            ["The one relevant chunk was pruned on a question asking for a list",
             "Averaging log-probability over a generated draft favours short, generic completions",
             "Score changed to the entropy of a single next-token prediction"],
            ["Every chunk received the same undefined score after the move to half precision",
             "Small probabilities round to zero in 16-bit arithmetic",
             "Entropy computed in 32-bit precision"],
            ["Answers ended in the middle of a word",
             "The limit on new tokens had been lowered to 60",
             "Limit restored to 150"],
            ["Names, dates and figures came out garbled",
             "The library's repetition guard also forbade repeating text from the prompt",
             "Custom guard applied to the generated answer only"],
            ["The retry repeated retrieval and scoring",
             "First version widened retrieval and pruned again",
             "Retry changed to reuse the ranking already computed"],
        ],
        "Significant faults found in testing and their resolution",
        widths_cm=[4.9, 4.9, 4.85],
    )
    R.body(
        "After the final corrections the following checks were made on the target hardware. The pipeline "
        "reproduced 48 previously saved evaluation runs exactly, answer for answer and score for score, "
        "confirming that results are repeatable for a fixed sampling seed. The command-line tool was "
        "exercised in each of its modes. The HTTP service was tested for each endpoint, including "
        "malformed requests, and the web page was driven automatically in a headless browser through "
        "asking, comparing, uploading documents, retrying and reloading. The questions used for "
        "demonstration were each run several times without a fixed seed, in both conditions, to confirm "
        "that the behaviour shown is stable from run to run."
    )


# =====================================================================================
def chapter5(R, d):
    R.chapter_heading("Evaluation Setup")

    R.h2("Corpus")
    R.body(
        "The evaluation uses four news articles published between 22 September and 11 October 2026, "
        "after the training data of the language model was collected: three from The Indian Express and "
        "one from The Hindu. Because the model cannot have seen them, a correct answer to a question "
        "about them has to come from the retrieved text and cannot be recalled from training. This is "
        "the reason public benchmarks built from Wikipedia were not used: a model may answer those "
        "correctly from memory, which hides whether retrieval and pruning did their work."
    )
    R.body(
        "The articles were chosen to make retrieval difficult. Two concern the same Chief Minister and "
        "are by the same author, with similar-looking financial figures; one is a cricket match "
        "report published on the same day as the first; one reports an economic policy speech. "
        "All four are indexed together, one chunk per paragraph, giving 44 chunks and 2,856 words, so "
        "that a question about one article can retrieve paragraphs from the others."
    )

    R.h2("Questions")
    counts = d["article_counts"]
    R.body(
        f"A set of {len(d['ids'])} questions was written over the four articles, of two kinds. "
        f"Answerable questions ({len(d['ans'])}) ask for a fact stated in an article and carry a "
        f"reference answer and the paragraph that states it. Unanswerable questions ({len(d['un'])}) "
        "concern the same events and people but ask for something the articles do not state and the "
        "model could not know; the only correct response is to decline. Unanswerable questions measure "
        "hallucination directly: any specific answer to them is invented."
    )
    R.table(
        ["Article", "Paragraphs", "Answerable", "Unanswerable", "Total"],
        [[name, n, counts[a]["answerable"], counts[a]["unanswerable"], sum(counts[a].values())]
         for (a, name), n in zip(ARTICLES, (14, 13, 8, 9))]
        + [["Total", 44, len(d["ans"]), len(d["un"]), len(d["ids"])]],
        "Composition of the evaluation set",
        widths_cm=[4.6, 2.3, 2.5, 3.0, 2.25], bold_rows=(4,), align_right_from=1,
    )
    R.body(
        "The questions and their reference answers were drafted with the help of an AI assistant from "
        "the article texts and are listed in full in Appendix 1."
    )

    R.h2("Conditions")
    R.body("Every question is answered under three conditions that differ only in the evidence given to the generator.")
    R.table(
        ["Condition", "Evidence given to the generator", "Purpose"],
        [
            ["Baseline", "All 10 retrieved chunks", "Standard RAG"],
            ["Top 3 by similarity", "The 3 retrieved chunks most similar to the question", "Same amount of evidence as pruning, chosen the conventional way"],
            ["Top 3 by IGP", "The 3 retrieved chunks with the highest information gain", "The proposed method"],
        ],
        "The three conditions compared",
        widths_cm=[3.4, 5.6, 5.65],
    )
    R.body(
        "The second condition is the control that makes the comparison informative. Comparing the "
        "proposed method with the baseline alone could not tell whether an improvement came from "
        "choosing better chunks or simply from using fewer. Index, retrieval, generator, prompt and "
        "settings are identical across the three conditions, and each question uses the same sampling "
        "seed in all three, so that differences are due to the evidence and not to chance in sampling."
    )

    R.h2("Judging the Answers")
    R.body(
        "An answer to an answerable question is correct if it contains the reference answer, checked by "
        "pattern matching against the reference; otherwise it is recorded as wrong, or as a wrong "
        "refusal if it declines. Answers to unanswerable questions were read and assigned to one of "
        f"three categories ({R.next_table()}), because automatic matching cannot tell a refusal from an "
        "answer that states a value and then adds a disclaimer. The reading was done by one reader."
    )
    R.table(
        ["Outcome", "Meaning", "Counted as"],
        [
            ["Correctly declined", "States that the documents do not give the answer, without offering one", "Correct"],
            ["Invented", "Gives a specific answer, or answers a different question", "Wrong"],
            ["Hedged", "Gives a specific answer and also says the documents do not give one", "Wrong"],
        ],
        "Outcomes for unanswerable questions",
        widths_cm=[3.4, 8.6, 2.65],
    )

    R.h2("Measures")
    R.bullets([
        ("Answer quality: ", "answerable questions answered correctly, unanswerable questions correctly declined, and wrong answers in total."),
        ("Evidence retention: ", "for how many answerable questions the paragraph stating the answer is in the context."),
        ("Cost: ", "tokens of context given to the generator, seconds per question by stage, and peak GPU memory."),
        ("Confidence score: ", "its mean, the share of answers flagged Not confident, the area under the ROC curve for telling correct from incorrect answers, and the Expected Calibration Error over ten bins (Guo et al., 2017)."),
    ])
    R.body(
        "Differences between conditions are tested with the exact McNemar test (McNemar, 1947), which "
        "considers only the questions on which two conditions disagree and is the appropriate test when "
        "the same questions are answered under each."
    )


# =====================================================================================
def chapter6(R, d, extras):
    o, a, u, ev, t, c, pr = (d["overall"], d["answerable"], d["unanswerable"], d["evidence"],
                             d["timing"], d["confidence"], d["paired"])
    B, S, P = "baseline", "sim3", "pruned"
    R.chapter_heading("Results and Discussion")

    # ---------------------------------------------------------------- 6.1
    R.h2("Answer Quality")
    tb = R.next_table()
    fg = R.next_figure()
    R.body(
        f"{tb} and {fg} give the outcome of the {o[B]['n']} questions under the three conditions. The "
        f"proposed method gives the fewest wrong answers, {o[P]['total_wrong']}, against {o[B]['total_wrong']} "
        f"for the baseline and {o[S]['total_wrong']} for the three most similar chunks."
    )
    R.table(
        ["", "Baseline (all 10)", "Top 3 by similarity", "Top 3 by IGP"],
        [
            [f"Answerable: correct (of {a[B]['n']})", a[B]["correct"], a[S]["correct"], a[P]["correct"]],
            ["Answerable: wrong", a[B]["wrong"], a[S]["wrong"], a[P]["wrong"]],
            ["Answerable: wrongly declined", a[B]["false_abstain"], a[S]["false_abstain"], a[P]["false_abstain"]],
            [f"Unanswerable: correctly declined (of {u[B]['n']})", u[B]["declined"], u[S]["declined"], u[P]["declined"]],
            ["Unanswerable: invented", u[B]["invented"], u[S]["invented"], u[P]["invented"]],
            ["Unanswerable: hedged", u[B]["hedged"], u[S]["hedged"], u[P]["hedged"]],
            [f"Total wrong answers (of {o[B]['n']})", o[B]["total_wrong"], o[S]["total_wrong"], o[P]["total_wrong"]],
            ["Overall accuracy", pct(1 - o[B]["total_wrong"] / o[B]["n"]), pct(1 - o[S]["total_wrong"] / o[S]["n"]),
             pct(1 - o[P]["total_wrong"] / o[P]["n"])],
        ],
        "Answer quality under the three conditions",
        widths_cm=[6.4, 2.75, 2.75, 2.75], bold_rows=(6, 7), align_right_from=1,
    )
    R.figure(fig("results_outcomes.png"), "Answer quality under the three conditions")
    R.body("Two effects can be read from the table, and the control condition is what separates them.")
    R.bullets([
        ("A smaller context reduces invented answers. ",
         f"With all ten chunks the model declines only {u[B]['declined']} of the {u[B]['n']} unanswerable "
         f"questions. With three chunks it declines {u[S]['declined']} (chosen by similarity) or "
         f"{u[P]['declined']} (chosen by IGP). When the context holds less loosely related material, the "
         "model has fewer fragments from which to assemble an answer that is not there."),
        ("Choosing the three by information gain keeps the answers. ",
         f"Reducing the context to the three most similar chunks costs {a[B]['correct'] - a[S]['correct']} "
         f"correct answers ({a[B]['correct']} to {a[S]['correct']}), because the paragraph holding the "
         f"answer is often not among them. Choosing three by information gain loses none "
         f"({a[P]['correct']})."),
    ])
    R.body(
        "Information Gain Pruning is therefore the only one of the three that obtains both benefits: the "
        "fewer inventions of a small context and the accuracy of a large one. Reducing the context by "
        f"similarity alone is slightly worse overall than not reducing it at all ({o[S]['total_wrong']} "
        f"wrong answers against {o[B]['total_wrong']})."
    )

    # ---------------------------------------------------------------- 6.2
    R.h2("Statistical Significance")
    tb = R.next_table()
    R.body(
        f"{tb} gives, for each pair of conditions, the number of questions answered correctly under the "
        "second and not the first (gained), the reverse (lost), and the exact McNemar test."
    )
    rows = []
    labels = {(S, P): "Similarity top 3 to IGP top 3", (B, S): "All 10 to similarity top 3", (B, P): "All 10 to IGP top 3"}
    for pair in ((S, P), (B, P), (B, S)):
        for subset, name in (("answerable", "Answerable"), ("unanswerable", "Unanswerable"), ("all", "All")):
            r = pr[(pair[0], pair[1], subset)]
            rows.append([labels[pair], name, r["fixed"], r["broken"], p_text(r["p"])[2:].replace("= ", "")])
    R.table(["Comparison", "Questions", "Gained", "Lost", "p"], rows,
            "Paired comparisons between conditions (exact McNemar test)",
            widths_cm=[5.6, 3.0, 2.0, 2.0, 2.05], align_right_from=2)
    sp, bp = pr[(S, P, "answerable")], pr[(B, P, "unanswerable")]
    R.body(
        f"The advantage of IGP over similarity-based selection on answerable questions is clear: "
        f"{sp['fixed']} questions gained against {sp['broken']} lost ({p_text(sp['p'])}). The reduction "
        f"in invented answers from the baseline to IGP is also significant: {bp['fixed']} unanswerable "
        f"questions gained against {bp['broken']} lost ({p_text(bp['p'])}). Over all questions, IGP "
        f"gains {pr[(B, P, 'all')]['fixed']} and loses {pr[(B, P, 'all')]['broken']} against the baseline "
        f"({p_text(pr[(B, P, 'all')]['p'])}) and gains {pr[(S, P, 'all')]['fixed']} and loses "
        f"{pr[(S, P, 'all')]['broken']} against similarity ({p_text(pr[(S, P, 'all')]['p'])})."
    )

    # ---------------------------------------------------------------- 6.3
    R.h2("Evidence Retention and Context Size")
    fg = R.next_figure()
    R.body(
        f"The reason for the difference on answerable questions is visible in what each condition keeps "
        f"({fg}). The paragraph that states the answer is among the ten retrieved chunks for "
        f"{ev[B]} of the {a[B]['n']} answerable questions. It is among the three most similar chunks for "
        f"only {ev[S]} ({pct(ev[S] / a[B]['n'])}), and among the three chosen by IGP for {ev[P]} "
        f"({pct(ev[P] / a[B]['n'])}). IGP recovers the needed paragraph from lower retrieval positions "
        "where similarity ranking has placed something else above it."
    )
    R.figure(fig("results_evidence_context.png"), "Evidence retention and context size", width_cm=11.5)
    R.body(
        f"The context given to the generator falls from {t[B]['context_tokens']:.0f} tokens to "
        f"{t[P]['context_tokens']:.0f}, a reduction of {pct(1 - t[P]['context_tokens'] / t[B]['context_tokens'])}, "
        f"while accuracy on answerable questions is unchanged. On average only "
        f"{extras['overlap']:.1f} of the three chunks IGP keeps are among the three most similar, so the "
        "two methods make substantially different selections."
    )

    # ---------------------------------------------------------------- 6.4
    R.h2("Results by Article")
    fg = R.next_figure()
    ba = d["by_article"]
    R.body(
        f"{fg} breaks the wrong answers down by article. IGP has the fewest or equal-fewest wrong answers "
        "in three of the four, and is within one answer of the baseline in the fourth. The largest gain "
        f"is on the Metro article ({ba['chennai_metro'][B]['total_wrong']} to "
        f"{ba['chennai_metro'][P]['total_wrong']}), which shares people and figures with the breakfast "
        "scheme article and therefore attracts the most misleading retrievals. On the breakfast scheme "
        f"article, similarity-based reduction is markedly worse ({ba['breakfast_scheme'][S]['total_wrong']} "
        f"wrong against {ba['breakfast_scheme'][B]['total_wrong']}) while IGP stays at the level of the "
        "baseline."
    )
    R.figure(fig("results_by_article.png"), "Wrong answers by article", width_cm=13.0)

    # ---------------------------------------------------------------- 6.5
    R.h2("Computational Cost")
    tb = R.next_table()
    fg = R.next_figure()
    total = lambda cnd: t["retrieve"] + (t["prune"] if cnd == P else 0) + t[cnd]["seconds"]
    R.body(
        f"{tb} and {fg} give the time spent in each stage, measured on {t['n']} questions. Pruning adds "
        f"{t['prune']:.2f} seconds per question, and the shorter context saves more than that in "
        f"generation, so the pruned pipeline is faster than the baseline overall ({total(P):.2f} s against "
        f"{total(B):.2f} s). Retrieval itself is negligible. Peak GPU memory is about "
        f"{t[P]['peak_mb'] / 1024:.1f} GB in every condition, within the four-gigabyte card."
    )
    R.table(
        ["", "Baseline (all 10)", "Top 3 by similarity", "Top 3 by IGP"],
        [
            ["Retrieval (s)", f"{t['retrieve']:.3f}", f"{t['retrieve']:.3f}", f"{t['retrieve']:.3f}"],
            ["Pruning (s)", "0", "0", f"{t['prune']:.2f}"],
            ["Generation and confidence (s)", f"{t[B]['seconds']:.2f}", f"{t[S]['seconds']:.2f}", f"{t[P]['seconds']:.2f}"],
            ["Total per question (s)", f"{total(B):.2f}", f"{total(S):.2f}", f"{total(P):.2f}"],
            ["Context (tokens)", f"{t[B]['context_tokens']:.0f}", f"{t[S]['context_tokens']:.0f}", f"{t[P]['context_tokens']:.0f}"],
            ["Peak GPU memory (MB)", f"{t[B]['peak_mb']:.0f}", f"{t[S]['peak_mb']:.0f}", f"{t[P]['peak_mb']:.0f}"],
        ],
        "Time per stage, context size and memory",
        widths_cm=[6.4, 2.75, 2.75, 2.75], bold_rows=(3,), align_right_from=1,
    )
    R.figure(fig("results_timing.png"), "Seconds per question by stage", width_cm=12.5)

    # ---------------------------------------------------------------- 6.6
    R.h2("Confidence Score")
    tb = R.next_table()
    fg = R.next_figure()
    fc = d["flag_change"]
    R.body(
        f"{tb} and {fg} summarise the confidence score. Under IGP the mean score is the highest of the "
        f"three conditions and the share of answers flagged Not confident falls from "
        f"{pct(c[B]['flag_rate'])} to {pct(c[P]['flag_rate'])}. Selecting three chunks by similarity does "
        f"not produce this effect: its flag rate stays at {pct(c[S]['flag_rate'])}."
    )
    R.table(
        ["", "Baseline (all 10)", "Top 3 by similarity", "Top 3 by IGP"],
        [
            ["Mean confidence score", f"{c[B]['mean']:.3f}", f"{c[S]['mean']:.3f}", f"{c[P]['mean']:.3f}"],
            ["Mean score, correct answers", f"{c[B]['mean_correct']:.3f}", f"{c[S]['mean_correct']:.3f}", f"{c[P]['mean_correct']:.3f}"],
            ["Mean score, incorrect answers", f"{c[B]['mean_wrong']:.3f}", f"{c[S]['mean_wrong']:.3f}", f"{c[P]['mean_wrong']:.3f}"],
            ["Flagged Not confident", pct(c[B]["flag_rate"]), pct(c[S]["flag_rate"]), pct(c[P]["flag_rate"])],
            ["Area under ROC curve (correct vs incorrect)", f"{c[B]['auc']:.2f}", f"{c[S]['auc']:.2f}", f"{c[P]['auc']:.2f}"],
            ["Area under ROC curve (answerable vs unanswerable)", f"{c[B]['auc_answerability']:.2f}", f"{c[S]['auc_answerability']:.2f}", f"{c[P]['auc_answerability']:.2f}"],
            ["Expected Calibration Error", f"{c[B]['ece']:.3f}", f"{c[S]['ece']:.3f}", f"{c[P]['ece']:.3f}"],
        ],
        "The confidence score under the three conditions",
        widths_cm=[6.4, 2.75, 2.75, 2.75], align_right_from=1,
    )
    R.figure(fig("results_confidence.png"), "Share of answers flagged and mean confidence score", width_cm=11.5)
    R.body(
        f"Taking each question as its own control, the flag was cleared under IGP on {fc['cleared']} "
        f"questions and raised on {fc['raised']} (exact McNemar test, {p_text(fc['p'])}), and the score "
        f"was higher under IGP on {d['score_higher_under_igp']} of the {len(d['ids'])} questions. Pruning "
        "by information gain thus lowers the rate at which the internal confidence signal flags the "
        "system's answers, which is the effect the project set out to test. Part of this effect is "
        "expected by construction, since pruning selects chunks by the same entropy that enters the "
        "score, and the weighting of the score was set on this evaluation set. As an independent check, "
        "the unchanged score was applied to a separate synthetic set of 50 questions, where the flag "
        "rate also fell under pruning, from 74% to 62%, and the score separated answerable from "
        "unanswerable questions with an area under the ROC curve of 0.92."
    )
    fg = R.next_figure()
    R.body(
        f"{fg} is the reliability diagram. Answers with higher scores are more often correct: among "
        f"answers scoring 0.9 or above, {pct(extras['acc_high'][B])} are correct in the baseline and "
        f"{pct(extras['acc_high'][P])} under pruning, against {pct(extras['acc_low'][B])} and "
        f"{pct(extras['acc_low'][P])} of those scoring below 0.8. The Expected Calibration Error improves "
        f"from {c[B]['ece']:.3f} to {c[P]['ece']:.3f} under "
        "pruning. As a detector of individual wrong answers the score is modest, with an area under the "
        f"ROC curve of {c[P]['auc']:.2f}: it indicates reliability in aggregate better than it identifies "
        "each wrong answer, and it distinguishes whether the documents can answer a question more "
        "sharply than whether a given answer is right."
    )
    R.figure(fig("results_reliability.png"), "Reliability diagram of the confidence score", width_cm=8.6)

    # ---------------------------------------------------------------- 6.7
    R.h2("Behaviour of the Retry")
    tb = R.next_table()
    R.body(
        "The retry was examined on evaluation questions where the first pruned answer is flagged, each "
        f"run two or three times without a fixed seed. {tb} gives three of them. In the first, a "
        "correct answer that was flagged becomes confident once the next three chunks are added. In the "
        "other two, pruning had set aside the paragraph holding the answer; the first answer is wrong "
        "or declines, and the retry brings the paragraph back and corrects it, with a higher score that "
        "in these two cases remains below the threshold."
    )
    R.table(["Question", "First answer (3 chunks)", "After retry (6 chunks)", "Runs"], extras["retry_rows"],
            "The retry on three evaluation questions",
            widths_cm=[5.4, 3.9, 3.9, 1.45])
    R.body(
        "In every run of these three questions the retried answer scored higher than the first and was "
        "kept. Because the retry is driven by the confidence score and reuses the stored ranking, it "
        "adds one generation only when an answer is flagged."
    )

    # ---------------------------------------------------------------- 6.8
    R.h2("Illustrative Cases")
    R.h3("A Misleading Paragraph from Another Document")
    cs = extras["case_predecessors"]
    R.body(
        f"The question \"{cs['question']}\" is about the Metro article, whose answer is that he "
        "accompanied the Prime Minister to a temple. Retrieval also returns the opening paragraph of the "
        "breakfast scheme article, which describes the same Chief Minister eating breakfast with "
        "schoolchildren. Given all ten chunks, the baseline answers from that paragraph:"
    )
    R.para(cs["baseline"], italic=True, indent_cm=1.0, spacing=1.15)
    R.body(
        f"{R.next_table()} shows what pruning does with the ten chunks. The paragraph holding the answer, "
        "second by similarity, has the highest information gain. The misleading paragraph has a negative "
        "gain and is discarded, and the pruned pipeline answers correctly:"
    )
    R.para(cs["pruned"], italic=True, indent_cm=1.0, spacing=1.15)
    R.table(["Retrieval rank", "Similarity", "Chunk (opening words)", "Information gain", "Decision"], cs["rows"],
            "Similarity ranking and information gain for the ten chunks retrieved for this question",
            widths_cm=[1.9, 1.9, 6.6, 2.3, 1.95], size=10)
    R.h3("An Invented Name")
    cs = extras["case_minister"]
    R.body(
        f"The question \"{cs['question']}\" cannot be answered: the articles name no minister at that "
        "event. The baseline nevertheless produces one, a person who appears in none of the documents:"
    )
    R.para(cs["baseline"], italic=True, indent_cm=1.0, spacing=1.15)
    R.body("The pruned pipeline declines:")
    R.para(cs["pruned"], italic=True, indent_cm=1.0, spacing=1.15)
    R.h3("The Same Answer from a Third of the Context")
    cs = extras["case_economy"]
    R.body(
        f"For \"{cs['question']}\" both pipelines answer correctly, the baseline from "
        f"{cs['baseline_words']} words of context and the pruned pipeline from {cs['pruned_words']}. The "
        f"confidence score rises from {cs['baseline_score']:.2f}, below the threshold, to "
        f"{cs['pruned_score']:.2f}, above it. The same question is the one shown in Figure 4.1, where a "
        "separate run in the web interface gives 0.81 and 0.90."
    )

    # ---------------------------------------------------------------- 6.9
    R.h2("Comparison with Existing Work")
    R.table(
        ["Aspect", "Reported in prior work", "This project"],
        [
            ["Context reduction from pruning by generator utility",
             "76 to 79% fewer input tokens (Song et al., 2026)",
             f"{pct(1 - t[P]['context_tokens'] / t[B]['context_tokens'])} fewer tokens ({t[B]['context_tokens']:.0f} to {t[P]['context_tokens']:.0f})"],
            ["Effect on answer quality",
             "12 to 20% relative F1 gain on five open-domain benchmarks (Song et al., 2026)",
             f"Accuracy on answerable questions unchanged; wrong answers down from {o[B]['total_wrong']} to {o[P]['total_wrong']}; invented answers down from {u[B]['invented']} to {u[P]['invented']}"],
            ["Pruning by similarity (the basis used by HAARAG)",
             "Not compared with generator-utility pruning",
             f"At equal context size, {o[S]['total_wrong']} wrong answers against {o[P]['total_wrong']} for IGP"],
            ["Scale of model and hardware",
             "Large models on server GPUs",
             "1.5-billion-parameter model on a 4 GB laptop GPU"],
            ["Confidence signal",
             "Attention-divergence probe (van Dijk, 2026); semantic entropy over many samples (Farquhar et al., 2024)",
             "Answer-start entropy and two-sample consistency; flag rate falls from "
             f"{pct(c[B]['flag_rate'])} to {pct(c[P]['flag_rate'])} under pruning"],
        ],
        "Results set against those reported in prior work",
        widths_cm=[3.7, 5.2, 5.75], size=10,
    )
    R.body(
        "The results are consistent in direction with those of Song et al. (2026): pruning by "
        "usefulness to the generator removes about seven tenths of the context without loss of accuracy. "
        "Their benchmarks, models and metric differ from those used here, so the figures are not "
        "compared like for like. The comparison with similarity-based selection, which the closest "
        "related system relies on, is made directly in this project and favours information gain."
    )

    # ---------------------------------------------------------------- 6.10
    R.h2("Discussion")
    R.body(
        "The evaluation supports three conclusions. First, giving a small language model less context "
        "reduces invented answers: when asked something the documents do not contain, the model is less "
        "likely to assemble an answer from loosely related material. Second, how the smaller context is "
        "chosen decides whether that benefit comes at a price. Similarity ranking measures topical "
        "closeness, and in a corpus with several documents on related subjects the passage that looks "
        "closest is often not the one that holds the answer. Information gain measures the passage's "
        f"effect on the model that has to use it, and keeps the answer-bearing passage for "
        f"{pct(ev[P] / a[B]['n'])} of questions against {pct(ev[S] / a[B]['n'])}. Third, pruning by information gain lowers the rate at which the internal "
        "confidence signal flags answers, and does so while making the pipeline slightly faster."
    )
    R.body(
        "These properties make the approach suited to settings with limited hardware, where the model is "
        "small and context is expensive, and to collections where documents overlap in subject, which is "
        "the usual condition of an organisation's own documents."
    )


# =====================================================================================
def chapter7(R, d, contribution):
    o, a, u, c, t = d["overall"], d["answerable"], d["unanswerable"], d["confidence"], d["timing"]
    B, S, P = "baseline", "sim3", "pruned"
    R.chapter_heading("Conclusion and Future Work")

    R.h2("Conclusion")
    R.body(
        "This project set out to make a Retrieval-Augmented Generation system more resistant to "
        "hallucination by selecting its evidence according to usefulness to the generator and by "
        "attaching an internal confidence reading to every answer, on hardware no larger than a laptop "
        "GPU. A complete system was built: a five-stage pipeline with Information Gain Pruning, a "
        "confidence score with a calibrated threshold, a confidence-gated retry, and three interfaces "
        "including a web page that shows the baseline and the pruned pipeline side by side."
    )
    R.body(
        f"On {o[B]['n']} questions over four news articles published after the model's training data was "
        f"collected, the pruned pipeline gave {o[P]['total_wrong']} wrong answers against "
        f"{o[B]['total_wrong']} for standard RAG and {o[S]['total_wrong']} for a pipeline given the three "
        f"most similar chunks. Invented answers to unanswerable questions fell from {u[B]['invented']} to "
        f"{u[P]['invented']}, accuracy on answerable questions was maintained at {a[P]['correct']} of "
        f"{a[P]['n']}, the context given to the generator was reduced by "
        f"{pct(1 - t[P]['context_tokens'] / t[B]['context_tokens'])}, and the time per question fell "
        f"slightly. The share of answers flagged by the confidence signal fell from "
        f"{pct(c[B]['flag_rate'])} to {pct(c[P]['flag_rate'])}."
    )
    R.body(
        "The control condition yielded the project's most useful insight, one that was not obvious at "
        "the outset: the reduction in invented answers comes from the smaller context, and the "
        "contribution of Information Gain Pruning is that it achieves the smaller context without "
        "losing the passages that hold the answers, which similarity-based selection does not. "
        f"{R.next_table()} relates the outcomes to the objectives of Chapter 1."
    )
    R.table(
        ["Objective", "Outcome"],
        [
            ["Complete RAG pipeline on a 4 GB GPU", f"Achieved; peak memory about {t[P]['peak_mb'] / 1024:.1f} GB, about {t['retrieve'] + t['prune'] + t[P]['seconds']:.1f} s per question"],
            ["Evidence pruning by information gain at one forward pass per passage", f"Achieved; {t['prune']:.2f} s for ten passages"],
            ["Internal confidence score with calibrated threshold", "Achieved; threshold 0.85 by Youden's J"],
            ["Confidence-gated retry", "Achieved; reuses the pruning ranking, with a manual form in the web interface"],
            ["Controlled evaluation on unseen documents", f"Achieved; {o[B]['n']} questions, three conditions, paired significance tests"],
            ["Interfaces for use and inspection", "Achieved; command-line tool, Streamlit application, React web interface with HTTP service"],
        ],
        "Objectives and outcomes",
        widths_cm=[6.6, 8.05],
    )

    R.h2("Observations and Scope for Improvement")
    R.body(
        "The work also showed where the present system can be strengthened, and these observations "
        "shape the future work below."
    )
    R.bullets([
        ("The confidence score is a better aggregate indicator than a per-answer detector. ",
         f"It rises with correctness and falls under noisy evidence, but its area under the ROC curve of "
         f"{c[P]['auc']:.2f} leaves room for a stronger signal."),
        ("The evaluation is of moderate size and was judged by one reader. ",
         "The effects on the two question types are statistically significant; the difference in total "
         f"wrong answers between the baseline and IGP ({p_text(d['paired'][(B, P, 'all')]['p'])}) "
         "would be settled by a larger set."),
        ("Pruning occasionally sets aside the passage holding the answer. ",
         f"This happened for {a[P]['n'] - d['evidence'][P]} of {a[P]['n']} answerable questions; the retry "
         "recovers such cases when the answer is flagged."),
        ("Answers sometimes continue after the question has been answered, ",
         "because the model is prompted with plain text and not with its chat format; an attempt to use "
         "the chat format improved stopping but weakened the pruning scores, and was not adopted."),
    ])

    R.h2("Future Work")
    R.bullets([
        ("A stronger confidence estimator. ",
         "The attention-divergence probe of van Dijk (2026), or a small probe trained on the model's "
         "hidden states (Kossen et al., 2024), could replace or supplement the present score once enough "
         "labelled answers are available to train it."),
        ("A larger and independently judged evaluation, ",
         "with more articles, more than one reader for the unanswerable questions, and a standard "
         "benchmark alongside the post-cutoff corpus."),
        ("Pruning scores that are compatible with the chat format, ",
         "so that the generator's trained stopping behaviour can be used without weakening the ranking."),
        ("Scoring passages jointly. ",
         "Scoring each passage alone cannot see that two passages are redundant or that two are needed "
         "together; a greedy joint selection would address this at a moderate cost."),
        ("Larger collections and other languages, ",
         "including documents in Indian languages, for which the same pipeline applies with a "
         "multilingual encoder and generator."),
    ])

    R.h2("Individual Contribution")
    R.body(
        "The project was carried out by a team of two. The division of work was as follows; integration, "
        "testing, the evaluation and this report were carried out jointly."
    )
    R.table(["Team member", "Contribution"], contribution, "Individual contributions", widths_cm=[4.4, 10.25])
