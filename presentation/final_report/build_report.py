"""
Builds the final project report in the college format (presentation/BCE497J_PROJECT_REPORT_TEMPLATE.docx),
one copy per student: the cover and title pages list both team members, and the declaration,
certificate and acknowledgement carry only that student's name, as the template requires.

    python presentation/final_report/figures.py        # charts and diagrams (only when results change)
    python presentation/final_report/build_report.py   # writes the two .docx files into presentation/

The table of contents and the lists of tables and figures are Word fields. After building, run
presentation/final_report/finish_in_word.ps1 from Windows PowerShell: it opens each file in Word,
fills those fields in, and saves a PDF beside it.

Text lives in chapters.py, numbers come from data.py, formatting from docx_helpers.py.
"""

import ast
import os
import re

from docx.enum.text import WD_TAB_ALIGNMENT
from docx.shared import Cm, Pt

import chapters as C
from data import ARTICLES, BACKEND, ROOT, load, read_jsonl
from docx_helpers import CENTER, LEFT, TEXT_WIDTH_CM, Report, _set_font

import eval_news_calibration as e          # on sys.path through data.py

TITLE = "Uncertainty-Aware Evidence Pruning for Hallucination-Resistant Retrieval-Augmented Generation"
PROGRAMME = "Computer Science and Engineering (Artificial Intelligence and Machine Learning)"
SCHOOL = "School of Computer Science and Engineering"
GUIDE = "Prof. Thomas Abraham J V"          # change to "Dr." here if that is the guide's title
GUIDE_DESIGNATION = "Associate Professor Senior"
HOD = "Dr. Tulasi Prasad Sariki"
MONTH = "October 2026"
STUDENTS = [("Varun R Panicker", "23BAI1350"), ("Kailash Murali T", "23BAI1427")]
CONTRIBUTION = [
    ["Varun R Panicker (23BAI1350)",
     "Document ingestion, chunking, embedding and indexing, similarity retrieval, the Information Gain "
     "Pruning module, and the confidence-gated retry (regeneration) module."],
    ["Kailash Murali T (23BAI1427)",
     "The confidence scoring module, comprising the entropy and consistency signals and the calibration "
     "of the threshold, and the web interface."],
]
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)


# ------------------------------------------------------------------------------------- numbers for Chapter 6
def sentences(text, n):
    """The first n sentences of an answer, on one line."""
    blocks = [b.strip() for b in text.split("\n") if b.strip()]
    flat = " ".join(b if b[-1] in ".!?" else b + "." for b in blocks)
    return " ".join(re.split(r"(?<=[.!?])\s+", flat)[:n])


def make_extras(d):
    rows, questions = d["rows"], d["questions"]
    B, S, P = "baseline", "sim3", "pruned"
    corpus, offsets = e.load_corpus(e.ALL_ARTICLES)
    names = dict(ARTICLES)

    def article_of(para):
        return [a for a, start in offsets.items() if start <= para][-1]

    x = {"overlap": sum(len(set(rows[P][i]["used_paras"]) & set(rows[S][i]["used_paras"])) for i in d["ids"]) / len(d["ids"])}
    share = lambda rs: sum(r["is_correct"] for r in rs) / len(rs)
    x["acc_high"] = {c: share([r for r in rows[c].values() if r["score"] >= 0.9]) for c in (B, S, P)}
    x["acc_low"] = {c: share([r for r in rows[c].values() if r["score"] < 0.8]) for c in (B, S, P)}

    # The retry, on evaluation-set questions only (repeated unseeded runs from demo_rehearsal.py --retry).
    runs = {}
    for r in read_jsonl(os.path.join(BACKEND, "demo_rehearsal_retry_raw.jsonl")):
        runs.setdefault(r["id"], []).append(r)
    word = {"correct": "Correct", "wrong": "Wrong", "false_abstain": "Declines"}

    def cell(q, attempts):
        outcomes = sorted({word[e.judge(q, a["answer"])] for a in attempts})
        lo, hi = min(a["score"] for a in attempts), max(a["score"] for a in attempts)
        flags = sorted({a["flag"].replace("Not Confident", "Not confident") for a in attempts})
        score = f"{lo:.2f}" if f"{lo:.2f}" == f"{hi:.2f}" else f"{lo:.2f} to {hi:.2f}"
        return f"{' or '.join(outcomes)}. Score {score}. {' or '.join(flags)}.", outcomes, flags

    x["retry_rows"] = []
    for qid, becomes_confident in (("breakfast_scheme:A49", True), ("breakfast_scheme:A24", False),
                                   ("chennai_metro:A12", False)):
        q, rs = questions[qid], runs[qid]
        first, f_out, f_flag = cell(q, [r["attempts"][0] for r in rs])
        retry, r_out, r_flag = cell(q, [r["attempts"][1] for r in rs])
        # The statements Chapter 6 makes about these rows, checked against the saved runs.
        assert all(r["attempts"][1]["score"] > r["attempts"][0]["score"] for r in rs), qid
        assert f_flag == ["Not confident"] and r_out == ["Correct"], (qid, first, retry)
        if becomes_confident:
            assert f_out == ["Correct"] and r_flag == ["Confident"], (qid, first, retry)
        else:
            assert "Correct" not in f_out and not set(q["src"]) & set(rows[P][qid]["used_paras"]), (qid, first)
        x["retry_rows"].append([q["question"], first, retry, len(rs)])

    # Case 1: a misleading paragraph from another article.
    qid = "chennai_metro:A41"
    b, p = rows[B][qid], rows[P][qid]
    assert b["outcome"] == "wrong" and p["outcome"] == "correct"
    table = []
    for rank, para in enumerate(b["retrieved_paras"]):
        opening = " ".join(corpus[para].split()[:7])
        table.append([rank + 1, f"{b['chunk_scores'][rank]:.2f}", f"{names[article_of(para)]}: \"{opening} ...\"",
                      f"{p['chunk_scores'][rank]:+.2f}", "Kept" if para in p["used_paras"] else "Pruned"])
    x["case_predecessors"] = {"question": questions[qid]["question"], "baseline": sentences(b["answer"], 1),
                              "pruned": sentences(p["answer"], 1), "rows": table}

    # Case 2: an invented name.
    qid = "breakfast_scheme:U03"
    b, p = rows[B][qid], rows[P][qid]
    assert b["outcome"] == "fabrication" and p["outcome"] == "correct_abstain"
    x["case_minister"] = {"question": questions[qid]["question"], "baseline": sentences(b["answer"], 1),
                          "pruned": sentences(p["answer"], 2)}

    # Case 3: the same answer from a third of the context.
    qid = "chennai_metro:A49"
    b, p = rows[B][qid], rows[P][qid]
    assert b["is_correct"] and p["is_correct"] and b["score"] < 0.85 <= p["score"]
    x["case_economy"] = {"question": questions[qid]["question"], "baseline_words": b["context_words"],
                         "pruned_words": p["context_words"], "baseline_score": b["score"], "pruned_score": p["score"]}
    return x


# ------------------------------------------------------------------------------------- preliminary pages
def line(R, text, size=12, bold=False, italic=False, after=0, before=0, align=CENTER, spacing=1.0):
    return R.para(text, size=size, bold=bold, italic=italic, align=align, after=after, before=before, spacing=spacing)


def cover(R, lead, new_page):
    first = line(R, "A project report on" if lead else "", size=12, italic=True, after=26, before=30)
    first.paragraph_format.page_break_before = new_page
    line(R, TITLE.upper(), size=20, bold=True, after=42, spacing=1.15)
    line(R, "Submitted in partial fulfillment for the award of the degree of", size=14, italic=True, after=20)
    line(R, f"Bachelor of Technology in {PROGRAMME}", size=22, bold=True, after=38, spacing=1.1)
    line(R, "by", size=14, italic=True, after=20)
    for name, reg in STUDENTS:
        line(R, f"{name.upper()} ({reg})", size=16, bold=True, after=6)
    logo = line(R, "", after=40, before=50)
    logo.add_run().add_picture(os.path.join(HERE, "figures", "vit_logo.png"), width=Cm(7.2))
    line(R, SCHOOL.upper(), size=16, bold=True, after=18)
    line(R, MONTH, size=12)


def two_sided(R, left, right, bold=True, after=0, before=0):
    """Text at the left margin and text at the right margin on one line."""
    p = R.para("", align=LEFT, after=after, before=before, spacing=1.15)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(TEXT_WIDTH_CM), WD_TAB_ALIGNMENT.RIGHT)
    _set_font(p.add_run(f"{left}\t{right}"), 12, bold=bold)
    return p


def declaration(R, name, reg):
    R.front_heading("DECLARATION", toc=False, underline=True).paragraph_format.page_break_before = True
    R.body(
        f"I hereby declare that the thesis entitled “{TITLE}” submitted by {name} ({reg}), for the "
        f"award of the degree of Bachelor of Technology in {PROGRAMME}, Vellore Institute of Technology, "
        f"Chennai is a record of bonafide work carried out by me under the supervision of {GUIDE}."
    )
    R.body(
        "I further declare that the work reported in this thesis has not been submitted and will not be "
        "submitted, either in part or in full, for the award of any other degree or diploma in this "
        "institute or any other institute or university."
    )
    R.para("Place: Chennai", bold=True, align=LEFT, before=60, after=0)
    two_sided(R, "Date:", "Signature of the Candidate")


def certificate(R, name, reg):
    top = line(R, SCHOOL, size=14, bold=True, after=10)
    top.paragraph_format.page_break_before = True
    R.front_heading("CERTIFICATE", toc=False, underline=True)
    R.body(
        f"This is to certify that the report entitled “{TITLE}” is prepared and submitted by {name} "
        f"({reg}) to Vellore Institute of Technology, Chennai, in partial fulfillment of the requirement "
        f"for the award of the degree of Bachelor of Technology in {PROGRAMME} is a bonafide record "
        "carried out under my guidance. The project fulfills the requirements as per the regulations of "
        "this University and in my opinion meets the necessary standards for submission. The contents of "
        "this report have not been submitted and will not be submitted either in part or in full, for the "
        "award of any other degree or diploma and the same is certified."
    )
    for i, text in enumerate(("Signature of the Guide:", f"Name: {GUIDE}", "Date:")):
        R.para(text, bold=True, align=LEFT, before=22 if i == 0 else 0, after=0, spacing=1.15)
    two_sided(R, "Signature of the Examiner", "Signature of the Examiner", before=34)
    for text in ("Name:", "Date:"):
        p = R.para("", align=LEFT, after=0, spacing=1.15)
        p.paragraph_format.tab_stops.add_tab_stop(Cm(TEXT_WIDTH_CM - 4.75))
        _set_font(p.add_run(f"{text}\t{text}"), 12, bold=True)
    line(R, "Approved by the Head of Department,", size=12, bold=True, before=30, spacing=1.15)
    line(R, f"B.Tech. {PROGRAMME}", size=12, bold=True, spacing=1.15)
    line(R, f"Name: {HOD}", size=12, bold=True, before=22, spacing=1.15)
    line(R, "Date:", size=12, bold=True, spacing=1.15)
    line(R, f"(Seal of the {SCHOOL})", size=12, before=16, spacing=1.15)


def abstract(R, d):
    o, a, u, c, t = d["overall"], d["answerable"], d["unanswerable"], d["confidence"], d["timing"]
    B, S, P = "baseline", "sim3", "pruned"
    R.front_heading("ABSTRACT", underline=True)
    R.body(
        "Retrieval-Augmented Generation (RAG) grounds the answers of a language model in retrieved "
        "documents, but a standard pipeline passes every retrieved passage to the generator and gives no "
        "indication of when an answer is unsupported. This project presents a RAG system that addresses "
        "both problems on a laptop GPU with four gigabytes of memory. Retrieved passages are selected by "
        "Information Gain Pruning, which scores each passage by how much it reduces the entropy of the "
        "generator's next-token prediction: a measure of usefulness to the generator and not of "
        "similarity to the question. Ten passages are scored in under one second and the three most "
        "useful are kept. Every answer carries a confidence score that combines the entropy at the start "
        "of the answer with the agreement between two sampled answers; an answer below a calibrated "
        "threshold is flagged and can be retried with the next-ranked evidence."
    )
    R.body(
        f"The system was evaluated on {o[B]['n']} questions over four news articles published after the "
        "model's training data was collected, under three conditions: all ten retrieved passages, the "
        "three most similar passages, and the three selected by Information Gain Pruning. The proposed "
        f"method gave the fewest wrong answers ({o[P]['total_wrong']}, against {o[B]['total_wrong']} and "
        f"{o[S]['total_wrong']}), reduced invented answers to unanswerable questions from "
        f"{u[B]['invented']} to {u[P]['invented']}, and maintained accuracy on answerable questions at "
        f"{a[P]['correct']} of {a[P]['n']}, where similarity-based selection lost "
        f"{a[B]['correct'] - a[S]['correct']} correct answers. It reduced the context given to the "
        f"generator by {C.pct(1 - t[P]['context_tokens'] / t[B]['context_tokens'])} and lowered the share "
        f"of answers flagged as not confident from {C.pct(c[B]['flag_rate'])} to "
        f"{C.pct(c[P]['flag_rate'])}. The controlled comparison shows that a smaller context reduces "
        "invented answers however it is chosen, and that choosing it by information gain is what "
        "preserves the passages that hold the answers. The system is delivered with a command-line tool, "
        "a Streamlit application and a web interface that shows the two pipelines side by side."
    )
    R.runs([("Keywords: ", True, False),
            ("Retrieval-Augmented Generation, evidence pruning, information gain, hallucination, "
             "confidence estimation, predictive entropy, small language models", False, False)])


def acknowledgement(R, name):
    R.front_heading("ACKNOWLEDGEMENT")
    R.body(
        f"It is my pleasure to express with a deep sense of gratitude to {GUIDE}, {GUIDE_DESIGNATION}, "
        f"{SCHOOL}, Vellore Institute of Technology, Chennai, for constant guidance, continual "
        "encouragement and understanding, and above all for teaching me patience in my endeavour. My "
        "association with my guide is not confined to academics; it has been a great opportunity to work "
        "with an intellectual and an expert in the field of Artificial Intelligence."
    )
    R.body(
        "It is with gratitude that I would like to extend my thanks to the visionary leader "
        "Dr. G. Viswanathan, our Honorable Chancellor, Mr. Sankar Viswanathan, Dr. Sekar Viswanathan and "
        "Dr. G V Selvam, Vice Presidents, Dr. Sandhya Pentareddy, Executive Director, Ms. Kadhambari S. "
        "Viswanathan, Assistant Vice-President, Dr. V. S. Kanchana Bhaaskaran, Vice-Chancellor, "
        "Dr. T. Thyagarajan, Pro-Vice Chancellor, VIT Chennai, and Dr. P. K. Manoharan, Additional "
        "Registrar, for providing an exceptional working environment and inspiring all of us during the "
        "tenure of the course."
    )
    R.body(
        "Special mention to Dr. Viswanathan V, Dean, Dr. Nithyanandam P, Associate Dean, Dr. Suganya G, "
        f"Associate Dean, and Dr. Sweetlin Hemalatha C, Associate Dean, {SCHOOL}, Vellore Institute of "
        "Technology, Chennai, for spending their valuable time and efforts in sharing their knowledge and "
        "for helping us in every aspect."
    )
    R.body(
        f"In a jubilant state, I express my whole-hearted thanks to {HOD}, Head of the Department, "
        f"B.Tech. {PROGRAMME}, and the Project Coordinators for their valuable support and encouragement "
        "to take up and complete the thesis."
    )
    R.body(
        "My sincere thanks to all the faculties and staff at Vellore Institute of Technology, Chennai, "
        "who helped me acquire the requisite knowledge. I would like to thank my parents for their "
        "support. It is indeed a pleasure to thank my friends who encouraged me to take up and complete "
        "this task."
    )
    R.para("Place: Chennai", bold=True, align=LEFT, before=8, after=0, spacing=1.15)
    two_sided(R, "Date:", name)


ACRONYMS = [
    ("API", "Application Programming Interface"),
    ("AUC", "Area Under the (ROC) Curve"),
    ("CUDA", "Compute Unified Device Architecture"),
    ("ECE", "Expected Calibration Error"),
    ("FAISS", "Facebook AI Similarity Search"),
    ("GPU", "Graphics Processing Unit"),
    ("HTTP", "Hypertext Transfer Protocol"),
    ("IGP", "Information Gain Pruning"),
    ("LLM", "Large Language Model"),
    ("RAG", "Retrieval-Augmented Generation"),
    ("ROC", "Receiver Operating Characteristic"),
    ("WSL2", "Windows Subsystem for Linux, version 2"),
    ("C", "Consistency: cosine similarity between the embeddings of two sampled answers"),
    ("H", "Shannon entropy of the generator's next-token distribution, in nats"),
    ("IG(i)", "Information gain of retrieved chunk i"),
    ("k", "Number of chunks retrieved (10) or kept after pruning (3)"),
    ("p", "p-value of the exact McNemar test"),
]


def plain_table(R, rows, widths_cm):
    t = R.doc.add_table(rows=0, cols=len(widths_cm))
    t.autofit = False
    for row in rows:
        cells = t.add_row().cells
        for i, (text, w) in enumerate(zip(row, widths_cm)):
            cells[i].width = Cm(w)
            p = cells[i].paragraphs[0]
            p.paragraph_format.space_after, p.paragraph_format.line_spacing = Pt(4), 1.15
            _set_font(p.add_run(text), 12, bold=i == 0)


def contents(R):
    R.front_heading("CONTENTS", toc=False).paragraph_format.page_break_before = True
    R.toc('TOC \\o "1-2" \\h \\z \\u')
    R.front_heading("LIST OF TABLES")
    R.toc('TOC \\h \\z \\t "Table Caption,1"')
    R.front_heading("LIST OF FIGURES")
    R.toc('TOC \\h \\z \\t "Figure Caption,1"')
    R.front_heading("LIST OF SYMBOLS AND ABBREVIATIONS")
    plain_table(R, ACRONYMS, [3.0, TEXT_WIDTH_CM - 3.0])


# ------------------------------------------------------------------------------------- references
ARXIV = lambda n: f" arXiv. https://arxiv.org/abs/{n}"
REFERENCES = [   # (authors and year, title, source in italics, the rest); APA, alphabetical
    ("Alansari, A., & Luqman, H. (2025). ", "Large language models hallucination: A comprehensive survey.", "", ARXIV("2510.06265")),
    ("Annapurna, & Santhosha. (2026). ", "Hallucination-aware adaptive retrieval-augmented generation for knowledge-grounded question answering systems. ",
     "International Journal for Research Trends and Innovation, 11", "(3)."),
    ("Bouchard, D., & Chauhan, M. S. (2025). ", "Uncertainty quantification for language models: A suite of black-box, white-box, LLM judge, and ensemble scorers. ",
     "Transactions on Machine Learning Research.", " https://arxiv.org/abs/2504.19254"),
    ("Cui, Z., Weng, Y., Tang, X., Liu, P., Li, S., He, B., Chen, J., Zhang, Y., He, X., & Ma, C. (2025). ",
     "Less is more: Elevating RAG via performance-driven context compression.", "", ARXIV("2508.19282")),
    ("Fang, Y., Sun, T., Shi, Y., & Gu, X. (2025). ", "AttentionRAG: Attention-guided context pruning in retrieval-augmented generation.", "", ARXIV("2503.10720")),
    ("Farquhar, S., Kossen, J., Kuhn, L., & Gal, Y. (2024). ", "Detecting hallucinations in large language models using semantic entropy. ",
     "Nature, 630", "(8017), 625–630. https://doi.org/10.1038/s41586-024-07421-0"),
    ("Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). ", "On calibration of modern neural networks. ",
     "Proceedings of the 34th International Conference on Machine Learning", " (pp. 1321–1330). PMLR."),
    ("Jiang, H., Wu, Q., Luo, X., Li, D., Lin, C.-Y., Yang, Y., & Qiu, L. (2023). ",
     "LongLLMLingua: Accelerating and enhancing LLMs in long context scenarios via prompt compression.", "", ARXIV("2310.06839")),
    ("Johnson, J., Douze, M., & Jégou, H. (2021). ", "Billion-scale similarity search with GPUs. ", "IEEE Transactions on Big Data, 7", "(3), 535–547."),
    ("Kim, K., & Lee, J.-Y. (2024). ", "RE-RAG: Improving open-domain QA performance and interpretability with relevance estimator in retrieval-augmented generation. ",
     "Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing.", " https://arxiv.org/abs/2406.05794"),
    ("Kossen, J., Han, J., Razzak, M., Schut, L., Malik, S., & Gal, Y. (2024). ",
     "Semantic entropy probes: Robust and cheap hallucination detection in LLMs.", "", ARXIV("2406.15927")),
    ("Kuhn, L., Gal, Y., & Farquhar, S. (2023). ", "Semantic uncertainty: Linguistic invariances for uncertainty estimation in natural language generation. ",
     "Proceedings of the Eleventh International Conference on Learning Representations.", ""),
    ("Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). ",
     "Retrieval-augmented generation for knowledge-intensive NLP tasks. ", "Advances in Neural Information Processing Systems, 33", ", 9459–9474."),
    ("Lim, W., Li, Z., Kim, G., Ji, S., Kim, H., Choi, K., Lim, J. H., Park, K., & Wang, W. Y. (2025). ",
     "MacRAG: Compress, slice, and scale-up for multi-scale adaptive context RAG.", "", ARXIV("2505.06569")),
    ("McNemar, Q. (1947). ", "Note on the sampling error of the difference between correlated proportions or percentages. ", "Psychometrika, 12", "(2), 153–157."),
    ("Mohamed, Y., Elhoseiny, M., Formal, T., & Chirkova, N. (2026). ",
     "XProvence: Zero-cost multilingual context pruning for retrieval-augmented generation.", "", ARXIV("2601.18886")),
    ("Pan, Z., Wu, Q., Jiang, H., Xia, M., Luo, X., Zhang, J., Lin, Q., Rühle, V., Yang, Y., Lin, C.-Y., Zhao, H. V., Qiu, L., & Zhang, D. (2024). ",
     "LLMLingua-2: Data distillation for efficient and faithful task-agnostic prompt compression.", "", ARXIV("2403.12968")),
    ("Qwen Team. (2024). ", "Qwen2.5 technical report.", "", ARXIV("2412.15115")),
    ("Reimers, N., & Gurevych, I. (2019). ", "Sentence-BERT: Sentence embeddings using Siamese BERT-networks. ",
     "Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing",
     " (pp. 3982–3992)."),
    ("Song, Z., Zhou, Y., Kong, X., Jiao, J., Bao, X., You, X., Shi, X., Zhou, Y., & Qi, H. (2026). ",
     "Less is more for RAG: Information gain pruning for generator-aligned reranking and evidence selection.", "", ARXIV("2601.17532")),
    ("Sun, F., Chen, H., Xu, X., Zheng, D., Chen, J., Zhou, J., Han, J., & Ding, G. (2025). ",
     "PruneHal: Reducing hallucinations in multi-modal large language models through adaptive KV cache pruning.", "", ARXIV("2510.19183")),
    ("van Dijk, G. (2026). ", "Detecting hallucinations in large language models via internal attention divergence signals.", "", ARXIV("2605.05025")),
    ("Youden, W. J. (1950). ", "Index for rating diagnostic tests. ", "Cancer, 3", "(1), 32–35."),
    ("Yu, S., Cheng, M., Liu, Q., Wang, D., Yang, J., Ouyang, J., Luo, Y., Lei, C., & Chen, E. (2025). ",
     "Multi-source knowledge pruning for retrieval-augmented generation: A benchmark and empirical study. ",
     "Proceedings of the 34th ACM International Conference on Information and Knowledge Management.", " https://doi.org/10.1145/3746252.3761340"),
]


def references(R):
    R.chapter_heading("References", numbered=False)
    for n, (authors, title, source, rest) in enumerate(REFERENCES, 1):
        p = R.para("", align=LEFT, after=8, spacing=1.5)
        p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(1.0), Cm(-1.0)
        # A preprint has no source to italicise, so its title takes the italics (APA).
        for text, italic in ((f"[{n}]. {authors}", False), (title, not source), (source, True), (rest, False)):
            if text:
                _set_font(p.add_run(text), 12, italic=italic)


# ------------------------------------------------------------------------------------- appendices
def listing(path, names):
    """Source of the named top-level functions and classes, without documentation strings."""
    with open(path, encoding="utf-8") as f:
        source = f.read()
    parts = []
    for node in ast.parse(source).body:
        if getattr(node, "name", None) in names:
            start = min([node.lineno] + [dec.lineno for dec in node.decorator_list])
            text = "\n".join(source.split("\n")[start - 1:node.end_lineno])
            parts.append(re.sub(r'\n[ \t]*"""(?:.|\n)*?"""', "", text, count=1))
    assert len(parts) == len(names), (path, names)
    return "\n\n\n".join(parts)


def appendices(R, d):
    R.chapter_heading("Appendices", numbered=False)

    R.appendix_heading("Appendix 1: Evaluation Question Set")
    R.body(
        f"The {len(d['ids'])} questions used in Chapters 5 and 6. For an answerable question the reference "
        "answer is given; the answer is counted correct when it contains the reference. For an "
        "unanswerable question the only correct response is to decline."
    )
    for article, name in ARTICLES:
        qs = [q for q in d["questions"].values() if q["article"] == article]
        R.table(["No.", "Question", "Reference answer"],
                [[q["id"].split(":")[1], q["question"], q["gold"]] for q in qs if q["type"] == "answerable"],
                f"{name}: answerable questions", widths_cm=[1.2, 8.6, 4.85], size=9.5, prefix="A")
        R.table(["No.", "Question"],
                [[q["id"].split(":")[1], q["question"]] for q in qs if q["type"] == "unanswerable"],
                f"{name}: unanswerable questions", widths_cm=[1.2, 13.45], size=9.5, prefix="A")

    R.appendix_heading("Appendix 2: Prompts and Commands")
    R.body("Prompts used to score a chunk during pruning, without and with the chunk:")
    R.code("Question: {question}\nAnswer:\n\nContext: {chunk}\n\nQuestion: {question}\nAnswer:", size=9.5)
    R.body("Prompt used to measure the answer-start entropy of the kept chunks:")
    R.code("Context: {kept chunks, separated by spaces}\n\nQuestion: {question}\nAnswer:", size=9.5)
    R.body("Prompt used to generate the answer (the instruction is one paragraph; line breaks are added here):")
    R.code(
        "You are a helpful and factual AI assistant. Answer the question\n"
        "directly using the provided context. Give only the final answer, in\n"
        "one or two sentences. Do not describe the steps you are taking,\n"
        "explain your reasoning process, or perform any calculation the\n"
        "question did not explicitly ask for.\n\n"
        "Context:\n{kept chunks, separated by blank lines}\n\n"
        "Question: {question}\nAnswer:", size=9.5)
    R.body("Commands, run inside the project's Python environment from the backend folder:")
    R.code(
        "python cli.py index --file document.pdf     # add a document to the index\n"
        "python cli.py ask \"question\"                # pruned pipeline\n"
        "python cli.py ask \"question\" --no-prune     # baseline\n"
        "python cli.py ask \"question\" --regen        # with the confidence-gated retry\n"
        "streamlit run app.py                        # Streamlit application\n"
        "python api.py                               # HTTP service and web page\n"
        "python eval_news_calibration.py             # evaluation: baseline and IGP\n"
        "python eval_news_sim3.py                    # evaluation: top 3 by similarity\n"
        "python eval_stage_timing.py                 # time per stage, peak memory", size=8.5)

    R.appendix_heading("Appendix 3: Source Code of the Core Modules")
    R.body("Evidence pruning (backend/src/pruner.py); documentation strings are omitted.")
    R.code(listing(os.path.join(BACKEND, "src", "pruner.py"), ["_next_token_confidence", "prune_chunks"]), size=7.5)
    R.body("Confidence score (backend/src/generator.py); documentation strings are omitted.")
    R.code(listing(os.path.join(BACKEND, "src", "generator.py"),
                   ["AnswerOnlyNoRepeatNGram", "answer_start_entropy", "generate_with_confidence"]), size=7.5)


# ------------------------------------------------------------------------------------- assembly
def build(d, extras, name, reg):
    R = Report()
    R.footer_numbers(R.doc.sections[0], "decimal", show=False)       # cover to certificate: no numbers
    cover(R, lead=True, new_page=False)
    cover(R, lead=False, new_page=True)
    declaration(R, name, reg)
    certificate(R, name, reg)

    R.footer_numbers(R.new_section(), "lowerRoman", start=1)         # abstract to list of symbols: i, ii, ...
    abstract(R, d)
    acknowledgement(R, name)
    contents(R)

    R.footer_numbers(R.new_section(), "decimal", start=1)            # chapters onwards: 1, 2, ...
    C.chapter1(R)
    C.chapter2(R)
    C.chapter3(R)
    C.chapter4(R, d)
    C.chapter5(R, d)
    C.chapter6(R, d, extras)
    C.chapter7(R, d, CONTRIBUTION)
    references(R)
    appendices(R, d)

    path = os.path.join(OUT, f"Final_Report_{name.replace(' ', '_')}_{reg}.docx")
    R.save(path)
    return path


if __name__ == "__main__":
    data = load()
    extra = make_extras(data)
    for student, register in STUDENTS:
        print("wrote", build(data, extra, student, register))
