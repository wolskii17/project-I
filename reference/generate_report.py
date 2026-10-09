"""
Generates Project_Report_Chapters1-4.docx: the Review 3 update to the Review 2
report (Project_Report_Chapters1-3.docx, generated in an earlier session and not
stored in this repo). Chapters 1-3 are revised for consistency and to reflect
that implementation now exists; Chapter 4 (Implementation and Results) is new.

Run with the project's venv active (python-docx is already a dependency):
    python3 generate_report.py
Produces Project_Report_Chapters1-4.docx in this directory.
"""

import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = "Times New Roman"

STUDENT1, REG1 = "Varun R Panicker", "23BAI1350"
STUDENT2, REG2 = "Kailash Murali T", "23BAI1427"
GUIDE_NAME, GUIDE_DESIG = "Thomas Abraham J V", "Associate Professor Senior"
MONTH_YEAR = "September 2026"
DATE_PLACEHOLDER = "[Date]"  # fill in with the actual submission date once this report is finalized for a specific review

doc = Document()

# ---------------------------------------------------------------------------
# Base styles
# ---------------------------------------------------------------------------
normal = doc.styles["Normal"]
normal.font.name = FONT
normal.font.size = Pt(12)
normal.paragraph_format.line_spacing = 1.5
normal.paragraph_format.space_after = Pt(8)
rpr = normal.element.get_or_add_rPr()
rFonts = rpr.find(qn("w:rFonts"))
if rFonts is None:
    rFonts = OxmlElement("w:rFonts")
    rpr.append(rFonts)
rFonts.set(qn("w:eastAsia"), FONT)

sections = doc.sections
for s in sections:
    s.left_margin = Inches(1.5)
    s.right_margin = Inches(1)
    s.top_margin = Inches(1)
    s.bottom_margin = Inches(1)


def add_page_number_field(paragraph):
    run = paragraph.add_run()
    fld1 = OxmlElement("w:fldChar")
    fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld2 = OxmlElement("w:fldChar")
    fld2.set(qn("w:fldCharType"), "end")
    run._r.append(fld1)
    run._r.append(instr)
    run._r.append(fld2)


def set_footer_page_number(section):
    footer = section.footer
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.text = ""
    add_page_number_field(p)


def set_section_number_format(section, fmt="decimal", restart_at=None):
    sectPr = section._sectPr
    pgNumType = sectPr.find(qn("w:pgNumType"))
    if pgNumType is None:
        pgNumType = OxmlElement("w:pgNumType")
        sectPr.append(pgNumType)
    pgNumType.set(qn("w:fmt"), fmt)
    if restart_at is not None:
        pgNumType.set(qn("w:start"), str(restart_at))


def new_page_break():
    doc.add_page_break()


def para(text="", size=12, bold=False, italic=False, align=None, space_after=8,
         space_before=0, style=None):
    p = doc.add_paragraph(style=style)
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = 1.5
    if text:
        run = p.add_run(text)
        run.font.name = FONT
        run.font.size = Pt(size)
        run.bold = bold
        run.italic = italic
    return p


def chapter_title(text):
    p = para(text, size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=24)
    return p


def section_heading(text):
    return para(text, size=14, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                space_before=12, space_after=8)


def subsection_heading(text):
    return para(text, size=13, bold=True, italic=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                space_before=10, space_after=6)


def body(text):
    p = para(text, size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=10)
    return p


def numbered_list(items):
    for item in items:
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(item)
        run.font.name = FONT
        run.font.size = Pt(12)


def bullet_list(items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(item)
        run.font.name = FONT
        run.font.size = Pt(12)


def add_table(headers, rows, caption=None, table_number=""):
    if caption:
        cap = para(f"Table {table_number}: {caption}", size=11, bold=True,
                   align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=4)
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = ""
        r = hdr_cells[i].paragraphs[0].add_run(h)
        r.font.name = FONT
        r.font.size = Pt(11)
        r.bold = True
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(str(val))
            r.font.name = FONT
            r.font.size = Pt(11)
    para("", size=4, space_after=10)
    return t


def caption_below(text, number):
    para(f"Figure {number}: {text}", size=11, bold=True,
         align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=12)


# ---------------------------------------------------------------------------
# PRELIMINARY PAGES (roman numeral page numbers)
# ---------------------------------------------------------------------------

# --- Title page ---
para("", size=12)
para("", size=12)
para("", size=12)
para("VELLORE INSTITUTE OF TECHNOLOGY, CHENNAI", size=14, bold=True,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
para("SCHOOL OF COMPUTER SCIENCE AND ENGINEERING (SCOPE)", size=13, bold=True,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=40)

para("Uncertainty-Aware Evidence Pruning for", size=18, bold=True,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("Hallucination-Resistant Retrieval-Augmented Generation", size=18, bold=True,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=40)

para("A Project Report submitted in partial fulfilment of the requirements for the course",
     size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("BCSE497J - Project I", size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=30)

para("by", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)
para(f"{STUDENT1} - {REG1}", size=13, bold=True,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para(f"{STUDENT2} - {REG2}", size=13, bold=True,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=30)

para("in partial fulfilment for the award of the degree of", size=12,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("BACHELOR OF TECHNOLOGY", size=13, bold=True,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("in", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("COMPUTER SCIENCE AND ENGINEERING", size=13, bold=True,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=30)

para("Under the guidance of", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para(f"{GUIDE_NAME}, {GUIDE_DESIG}", size=13, bold=True,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=40)

para(MONTH_YEAR, size=12, align=WD_ALIGN_PARAGRAPH.CENTER)

new_page_break()

# --- Bonafide certificate ---
para("BONAFIDE CERTIFICATE", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=24)
body(
    f"This is to certify that the project report titled \"Uncertainty-Aware Evidence Pruning "
    f"for Hallucination-Resistant Retrieval-Augmented Generation\" is a bonafide record of work "
    f"carried out by {STUDENT1} ({REG1}) and {STUDENT2} "
    f"({REG2}) in partial fulfilment of the requirements for the course BCSE497J, "
    f"Project I, during the academic year 2026-2027, under my guidance."
)
para("", size=12, space_after=40)
para("Guide", size=12, align=WD_ALIGN_PARAGRAPH.LEFT)
para(GUIDE_NAME, size=12, align=WD_ALIGN_PARAGRAPH.LEFT)
para(GUIDE_DESIG, size=12, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=30)
para("Reviewed by", size=12)
para("Head of the Department / Panel Reviewers, SCOPE", size=12)

new_page_break()

# --- Declaration ---
para("DECLARATION", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=24)
body(
    f"We hereby declare that the project report titled \"Uncertainty-Aware Evidence Pruning "
    f"for Hallucination-Resistant Retrieval-Augmented Generation\" submitted by us for the "
    f"course BCSE497J, Project I, is a record of original work carried out by us under the "
    f"guidance of {GUIDE_NAME}. The work reported has not been submitted, in part or in full, "
    f"for the award of any other degree or diploma at this or any other institution. Any use of "
    f"artificial intelligence assistance in the preparation of code, analysis, or this report has "
    f"been carried out under our direction and is acknowledged where applicable, and we remain "
    f"fully able to explain and defend every design decision described in this report."
)
para("", size=12, space_after=30)
para("Place: Chennai", size=12)
para(f"Date: {DATE_PLACEHOLDER}", size=12, space_after=20)
para(STUDENT1, size=12)
para(STUDENT2, size=12)

new_page_break()

# --- Acknowledgement ---
para("ACKNOWLEDGEMENT", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=24)
body(
    f"We would like to express our sincere gratitude to our guide, {GUIDE_NAME}, for the "
    f"consistent direction, patience, and technical insight extended to us throughout the course "
    f"of this project. Their feedback at every review shaped the direction of our work and "
    f"helped us correct our approach at several important points."
)
body(
    "We are thankful to the School of Computer Science and Engineering, VIT Chennai, for "
    "providing the academic environment and the opportunity to pursue a project of this scope "
    "as part of the BCSE497J curriculum. We also thank the panel members who reviewed our work "
    "at each stage for their constructive comments, which we have tried to reflect faithfully "
    "in this report."
)
body(
    "Finally, we thank our families and peers for their steady support and encouragement during "
    "the course of this project."
)

new_page_break()

# --- Abstract ---
para("ABSTRACT", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=24)
body(
    "Retrieval-Augmented Generation (RAG) systems ground large language model outputs in "
    "retrieved external text, but two weaknesses limit their reliability. First, retrieval "
    "ranks passages by embedding similarity to the query, a signal that correlates weakly with "
    "whether a passage actually helps the generator produce a correct answer, so irrelevant or "
    "redundant passages are routinely passed into the generation context. Second, once an "
    "answer is generated, standard RAG systems have no internal mechanism to signal whether "
    "that answer is well grounded in the retrieved evidence or is a hallucination. This project "
    "proposes and implements a RAG pipeline that addresses both weaknesses directly. Evidence "
    "pruning is performed using a compute-adapted form of Information Gain Pruning, which "
    "scores each retrieved passage by how much it actually increases the generator's measured "
    "decisiveness about an answer, rather than by how similar it looks to the question. A "
    "second mechanism, adapted from attention-divergence-based hallucination detection, "
    "combines token-level predictive entropy with a two-sample generation-consistency check "
    "into a single internal confidence score, used to flag likely unreliable answers without "
    "requiring an external judge model or an expensive multi-sample consistency loop. The "
    "central research question is whether evidence pruning measurably changes the rate at which "
    "this internal confidence signal has to flag an answer, evaluated as a controlled, causal "
    "before and after comparison on identical questions. As of this report, all five pipeline "
    "stages, chunking, embedding and indexing, retrieval, pruning, and generation with "
    "confidence scoring, are implemented and running end to end through both a command line "
    "interface and a Streamlit demonstration application. Interim testing on a small, real "
    "mixed-relevance document set shows that pruning reliably reduces the proportion of "
    "irrelevant passages reaching the generator, while also surfacing a concrete limitation in "
    "the current, uncalibrated confidence signal that motivates the calibration work planned "
    "for the remainder of the project. The full evaluation, built on a held out set of "
    "approximately 250 to 350 question answer pairs, is planned for completion ahead of the "
    "final review."
)

new_page_break()

# --- Table of Contents ---
para("TABLE OF CONTENTS", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=20)
toc_entries = [
    ("Bonafide Certificate", "ii"),
    ("Declaration", "iii"),
    ("Acknowledgement", "iv"),
    ("Abstract", "v"),
    ("List of Figures", "vii"),
    ("List of Tables", "viii"),
    ("List of Abbreviations", "ix"),
    ("Chapter 1: Introduction", "1"),
    ("  1.1 Background and Motivation", "1"),
    ("  1.2 Problem Statement", "2"),
    ("  1.3 Objectives", "3"),
    ("  1.4 Scope", "3"),
    ("  1.5 Expected Outcomes and Progress", "4"),
    ("  1.6 Organization of the Report", "4"),
    ("Chapter 2: Literature Review", "5"),
    ("  2.1 Introduction", "5"),
    ("  2.2 Evidence Pruning and Context Compression in RAG", "5"),
    ("  2.3 Hallucination Detection via Internal Model Signals", "6"),
    ("  2.4 Comparison of Existing Approaches", "7"),
    ("  2.5 Identified Research Gap", "8"),
    ("Chapter 3: Methodology / System Design", "9"),
    ("  3.1 Overview of Proposed Methodology", "9"),
    ("  3.2 System Architecture", "9"),
    ("  3.3 Module Description", "10"),
    ("  3.4 Algorithms and Workflow", "11"),
    ("  3.5 Tools, Technologies, and Datasets", "13"),
    ("  3.6 Implementation Notes and Deviations", "14"),
    ("  3.7 Summary", "14"),
    ("Chapter 4: Implementation and Results", "15"),
    ("  4.1 Implementation Overview", "15"),
    ("  4.2 Testing and Validation", "16"),
    ("  4.3 Interim Quantitative Results", "17"),
    ("  4.4 Comparison and Analysis", "19"),
    ("  4.5 Limitations Identified So Far", "20"),
    ("  4.6 Individual Contribution", "21"),
    ("References", "22"),
]
for label, page in toc_entries:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(2)
    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Inches(6.0))
    run = p.add_run(f"{label}\t{page}")
    run.font.name = FONT
    run.font.size = Pt(12)

new_page_break()

# --- List of Figures / Tables / Abbreviations ---
para("LIST OF FIGURES", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=20)
for f in ["Figure 3.1: System architecture and five-stage pipeline flow (page 10)"]:
    body(f)

new_page_break()
para("LIST OF TABLES", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=20)
for t in [
    "Table 2.1: Comparison of the proposed system with the two most closely related prior systems (page 7)",
    "Table 3.1: Module description (page 10)",
    "Table 3.2: Tools and technologies (page 13)",
    "Table 3.3: Evaluation dataset composition (page 13)",
    "Table 4.1: Correctness bugs identified and fixed during implementation (page 16)",
    "Table 4.2: Interim baseline versus treatment comparison on a real mixed-relevance corpus (page 17)",
]:
    body(t)

new_page_break()
para("LIST OF ABBREVIATIONS", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=20)
abbrevs = [
    ("RAG", "Retrieval-Augmented Generation"),
    ("IGP", "Information Gain Pruning"),
    ("LLM", "Large Language Model"),
    ("FAISS", "Facebook AI Similarity Search"),
    ("ECE", "Expected Calibration Error"),
    ("ROC", "Receiver Operating Characteristic"),
    ("NDCG", "Normalized Discounted Cumulative Gain"),
    ("VRAM", "Video Random Access Memory"),
    ("GPU", "Graphics Processing Unit"),
    ("API", "Application Programming Interface"),
    ("SQuAD", "Stanford Question Answering Dataset"),
    ("F1", "F1 Score, the harmonic mean of precision and recall"),
    ("EM", "Exact Match"),
    ("CLI", "Command Line Interface"),
    ("UI", "User Interface"),
]
add_table(["Abbreviation", "Expansion"], abbrevs)

new_page_break()

print("Preliminary pages done")

# ---------------------------------------------------------------------------
# Section break: switch from roman numerals to arabic page numbers from here
# ---------------------------------------------------------------------------
from docx.enum.section import WD_SECTION

prelim_section = doc.sections[0]
set_section_number_format(prelim_section, fmt="lowerRoman", restart_at=1)

main_section = doc.add_section(WD_SECTION.NEW_PAGE)
main_section.left_margin = Inches(1.5)
main_section.right_margin = Inches(1)
main_section.top_margin = Inches(1)
main_section.bottom_margin = Inches(1)
main_section.footer.is_linked_to_previous = False
set_footer_page_number(main_section)
set_section_number_format(main_section, fmt="decimal", restart_at=1)
# Re-fetch section 0 rather than reusing the pre-add_section() reference --
# doc.add_section() relocates the original sectPr under the hood, and writing
# through the stale `prelim_section` object silently failed to persist.
set_footer_page_number(doc.sections[0])

# ===========================================================================
# CHAPTER 1: INTRODUCTION
# ===========================================================================
chapter_title("CHAPTER 1\nINTRODUCTION")

section_heading("1.1 Background and Motivation")
body(
    "Large language models generate text by predicting the most statistically likely next "
    "word given everything written so far. They have no built in mechanism to look up a "
    "verified fact, and whatever they know is frozen at the point their training data was "
    "collected. Retrieval-Augmented Generation, commonly shortened to RAG, addresses this by "
    "retrieving relevant passages from an external document collection at the moment a "
    "question is asked, and supplying those passages to the model as context before it writes "
    "an answer. This allows a system to ground its response in current, checkable text instead "
    "of relying only on what the model memorized during training."
)
body(
    "Despite this improvement, RAG systems still carry two weaknesses that motivate this "
    "project. The first is that standard RAG pipelines retrieve the top few passages ranked "
    "purely by how similar their embeddings are to the question, and hand all of them to the "
    "generator without further judgment. A passage can look similar to a question in embedding "
    "space without actually being useful for answering it. Prior work has shown that "
    "similarity-based retrieval metrics such as Normalized Discounted Cumulative Gain correlate "
    "weakly, and at times negatively, with the quality of the final answer once several "
    "passages are placed in the generation context together [1], [16]. Redundant, tangential, "
    "or conflicting passages can measurably drag answer quality down instead of lifting it up. "
    "The second weakness is that even when the retrieved evidence is reasonably good, the "
    "generator can still misread it, stretch beyond what the evidence supports, or fall back on "
    "outdated knowledge from training. This behaviour is generally called hallucination. "
    "Standard RAG systems have no internal way of detecting when this has happened. The system "
    "produces its answer in the same fluent and confident tone whether or not that answer is "
    "actually grounded in what was retrieved."
)
body(
    "This project is built on the observation that these two weaknesses are connected. If the "
    "evidence given to the generator is of poor or inconsistent value, the generator is more "
    "likely to produce ungrounded output. The project therefore investigates whether fixing the "
    "first weakness, through a principled evidence pruning mechanism based on how useful a "
    "passage actually is to the generator rather than how similar it looks, has a measurable "
    "effect on the second, specifically on how often an internal, model derived uncertainty "
    "signal has to flag a generated answer as unreliable."
)

section_heading("1.2 Problem Statement")
body(
    "The situations where Retrieval-Augmented Generation is most valuable, those needing "
    "grounding in current, specific, or specialised information, are also the situations most "
    "exposed to the cost of an undetected hallucination, because the user in that situation "
    "often has no independent way to check the answer. Existing RAG systems retrieve evidence "
    "using similarity based ranking, a signal only weakly connected to how useful that evidence "
    "actually is to the generator, and they have no principled way to signal when an answer is "
    "likely ungrounded. This project addresses the following research question."
)
p = para(
    "“Does generator-utility-based evidence pruning, specifically Information Gain "
    "Pruning, measurably reduce the rate at which an internal, model-derived uncertainty "
    "signal flags a Retrieval-Augmented Generation system's answers, when evaluated as a "
    "controlled, causal before-and-after comparison?”",
    size=12, bold=True, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=8
)

section_heading("1.3 Objectives")
numbered_list([
    "To design and implement a baseline Retrieval-Augmented Generation pipeline comprising "
    "document chunking, embedding based indexing, similarity based retrieval, and answer "
    "generation.",
    "To implement an evidence pruning module based on Information Gain Pruning, adapted for "
    "feasible computation on constrained four gigabyte VRAM local hardware, that scores "
    "retrieved passages by their measured effect on generator decisiveness rather than by "
    "similarity to the query.",
    "To implement an internal confidence signal, combining token level predictive entropy and "
    "a two sample generation consistency check, adapted from attention divergence based "
    "hallucination detection methods, to flag generated answers likely to be unreliable.",
    "To establish a principled, calibration based threshold for the confidence signal, derived "
    "independently of the experimental comparison to preserve its validity as a causal test.",
    "To conduct a controlled comparative evaluation of the system with and without evidence "
    "pruning across a held out evaluation set of approximately two hundred and fifty to three "
    "hundred and fifty question answer pairs, measuring answer accuracy, hallucination flag "
    "rate, calibration quality, and computational cost.",
])

section_heading("1.4 Scope")
body(
    "The scope of the project is deliberately bounded to keep the causal claim in the problem "
    "statement testable within the project timeline, running through November 2026, and within "
    "the available hardware, a single laptop with an RTX 3050 Ti GPU carrying four gigabytes of "
    "VRAM, with no fine tuning of any language model and only quantized models of one to one "
    "and a half billion parameters in use."
)
body("The following are explicitly in scope for this project.")
bullet_list([
    "A baseline and a pruned Retrieval-Augmented Generation pipeline, built so both share every "
    "stage except the pruning step, to keep the comparison between them controlled.",
    "Evidence pruning through a compute adapted Information Gain Pruning method.",
    "An internal confidence signal built from token entropy and a two sample consistency check.",
    "A calibration based thresholding procedure for that confidence signal.",
    "Evaluation on a combination of public benchmark data such as SQuAD and TriviaQA, alongside "
    "a hand constructed domain specific evaluation set.",
])
body("The following are explicitly out of scope.")
bullet_list([
    "Fine tuning of any language model.",
    "An automatic answer regeneration loop triggered by low confidence. This is a deliberate "
    "design decision discussed fully in Chapter 3, not an oversight.",
    "Reproduction of the full attention matrix based hallucination detection method from the "
    "literature. A lighter proxy is used instead, and this substitution is documented "
    "explicitly rather than left implicit.",
    "Use of any private, proprietary, or institutionally restricted data source.",
])

section_heading("1.5 Expected Outcomes and Progress")
body(
    "The project is expected to produce a working, evaluable RAG pipeline that supports both a "
    "baseline and a pruned mode, a quantified comparison of hallucination flag rate between the "
    "two modes across a shared evaluation set, a calibration analysis showing whether the "
    "confidence signal is meaningfully correlated with actual answer correctness, and a "
    "documented, reproducible methodology suitable for the final report and defence."
)
body(
    "As of this review, the first of these outcomes is substantially complete. All five "
    "pipeline stages run end to end through both a command line interface and a Streamlit "
    "demonstration application, and three real correctness issues found during testing have "
    "already been identified and corrected, described in Chapter 4. A first, small scale "
    "quantitative comparison between the baseline and pruned conditions has also been carried "
    "out on a real document set and is reported in Chapter 4. The full calibration procedure "
    "and the complete evaluation across the target evaluation set remain in progress and are "
    "planned for the weeks ahead of the final review."
)

section_heading("1.6 Organization of the Report")
body(
    "The remainder of this report is organised as follows. Chapter 2 reviews the literature "
    "relevant to evidence pruning and context compression in Retrieval-Augmented Generation, "
    "hallucination detection through internal model signals, and closely related prior systems, "
    "and identifies the specific gap this project addresses. Chapter 3 presents the proposed "
    "methodology and system design, including the overall architecture, the evidence pruning "
    "and confidence scoring modules, the threshold calibration procedure, and the tools and "
    "datasets used, along with notes on where the actual implementation refined the originally "
    "proposed design. Chapter 4, new to this review, describes the implementation carried out "
    "so far, the testing performed, the interim quantitative results obtained, and the "
    "limitations identified to date, along with a statement of individual contribution."
)

new_page_break()

print("Chapter 1 done")

# ===========================================================================
# CHAPTER 2: LITERATURE REVIEW
# ===========================================================================
chapter_title("CHAPTER 2\nLITERATURE REVIEW")

section_heading("2.1 Introduction")
body(
    "A review of seventeen papers was carried out, spanning three thematic areas relevant to "
    "this project: evidence pruning and context compression in Retrieval-Augmented Generation, "
    "hallucination detection through internal model signals, and closely related "
    "retrieval-augmented systems. This review both grounds the methodology adopted in Chapter 3 "
    "and establishes the novelty of this project relative to existing work."
)

section_heading("2.2 Evidence Pruning and Context Compression in RAG")
body(
    "Song et al. [1] introduce Information Gain Pruning, the method this project adapts for "
    "its own pruning stage. Their central finding is that retrieval relevance metrics correlate "
    "weakly with downstream answer quality, and they propose scoring candidate passages instead "
    "by the actual gain they produce in the generator, a generator utility approach rather than "
    "a retriever side similarity approach. AttentionRAG [8] corroborates this direction "
    "independently, using attention guided pruning to achieve up to six times context "
    "compression, evidence that signals internal to the generator can outperform similarity "
    "scores at deciding what evidence is worth keeping. MacRAG [9] varies its compression "
    "aggressiveness with query complexity, a design idea that motivates an ablation on pruning "
    "aggressiveness planned for later in this project. XProvence [10] demonstrates near zero "
    "latency context pruning, which is directly relevant given this project's own computational "
    "cost constraints on a four gigabyte GPU. A further paper on performance driven context "
    "compression [11] argues that compression decisions should be driven by measured downstream "
    "task performance rather than fixed heuristics, a position this project's pruning method "
    "shares. LLMLingua-2 [12] and LongLLMLingua [13] compress prompts at the token level rather "
    "than the whole passage level used here, offering a useful contrast in granularity. "
    "PruningRAG [14] prunes across multiple knowledge sources and is evaluated using an external "
    "judge model, and is discussed further as a closely related system in Section 2.4."
)

section_heading("2.3 Hallucination Detection via Internal Model Signals")
body(
    "van Dijk [2] proposes detecting hallucination through attention divergence, measuring the "
    "Kullback-Leibler divergence between a model's attention head distributions and a uniform "
    "reference, and feeding this signal into a logistic regression probe. This is the base "
    "method the confidence signal in this project is adapted from, substituting a "
    "computationally lighter proxy, token level entropy paired with a two sample consistency "
    "check, for the full attention hook extraction, in order to remain feasible on constrained "
    "hardware. Farquhar et al. [3], published in Nature, establish semantic entropy as the "
    "foundational internal uncertainty method that van Dijk's approach itself extends, showing "
    "that clustering several sampled generations by meaning and measuring entropy across those "
    "clusters is an effective, label free hallucination indicator. Kuhn et al. [4] describe the "
    "semantic clustering by entailment method underlying that result, which justifies this "
    "project's own choice to compare two generated answers using embedding based semantic "
    "similarity rather than exact string matching. Kossen et al. [5] show that semantic entropy "
    "can be approximated from the hidden states of a single generation instead of requiring "
    "several full generations, at much lower computational cost, a design philosophy this "
    "project follows directly. A benchmarking survey of black box, white box, judge based, and "
    "ensemble uncertainty quantification methods [6] situates the combination of entropy and "
    "consistency used here within a well established family of techniques rather than an ad hoc "
    "construction, and a broader 2025 survey of hallucination detection and mitigation methods "
    "[7] was used to confirm the completeness of this literature search."
)

section_heading("2.4 Comparison of Existing Approaches")
add_table(
    ["Dimension", "HAARAG [15]", "PruningRAG [14]", "Proposed System"],
    [
        ["Evidence pruning basis", "Cosine similarity threshold",
         "Multi-source, coarse-then-fine selection", "Generator utility (Information Gain Pruning)"],
        ["Hallucination or confidence signal", "Answer to context embedding similarity",
         "External LLM judge (GPT-3.5)", "Internal signal: token entropy and two sample consistency"],
        ["Response to low confidence", "Automatic retrieval expansion and regeneration",
         "Not applicable, post hoc evaluation only", "Flags the answer, no automatic regeneration"],
        ["Core evaluation question", "Does regeneration improve answer quality when alignment is low?",
         "Does multi source pruning reduce judge rated hallucination?",
         "Does evidence pruning reduce the flag rate of an internal uncertainty signal?"],
    ],
    caption="Comparison of the proposed system with the two most closely related prior systems",
    table_number="2.1"
)
body(
    "HAARAG [15] computes a pre generation retrieval confidence score as the average cosine "
    "similarity of the top retrieved chunks, and a post generation evidence alignment score as "
    "the cosine similarity between the generated answer's embedding and the retrieved context's "
    "embedding. When that alignment score is low, the system automatically expands retrieval "
    "and regenerates the answer. PruningRAG [14] prunes candidate evidence drawn from multiple "
    "knowledge sources, including web pages, structured APIs, and the language model's own "
    "parametric memory, using a coarse then fine strategy, and evaluates the resulting "
    "hallucination rate using an external large language model acting as a judge rather than a "
    "signal internal to the generating model. A further paper, RE-RAG [16], provides independent "
    "empirical support for the premise motivating this project, that similarity ranked "
    "retrieval conflates topical relevance with actual answer utility."
)

section_heading("2.5 Identified Research Gap")
body(
    "Both HAARAG [15] and PruningRAG [14] were judged close enough to this project's original "
    "scope to require explicit differentiation rather than a superficial reframing. The overlap "
    "with HAARAG is mainly in pipeline shape: both use a pre generation evidence check paired "
    "with a post generation reliability check. The two systems differ, however, at every "
    "mechanistic level. HAARAG's checks rely on surface level embedding similarity at both "
    "stages, while the system proposed here prunes evidence based on generator utility, "
    "following Song et al. [1], and derives its confidence signal from the generating model's "
    "own internal computation, following van Dijk [2], rather than from an external embedding "
    "comparison."
)
body(
    "A further, deliberate point of difference is the decision not to implement an automatic "
    "regeneration loop triggered by low confidence, unlike HAARAG. This is a scope decision "
    "rather than a limitation. If regeneration were included, any observed change in answer "
    "quality between the pruned and unpruned conditions could not be attributed to pruning "
    "alone, since regeneration would itself be a confounding factor. Leaving it out keeps the "
    "evaluation a single variable, causal comparison."
)
body(
    "No paper found in this review evaluates the specific causal claim this project "
    "investigates, namely whether a generator utility based pruning mechanism measurably "
    "reduces the flag rate of an internal, model derived confidence signal, under a controlled "
    "before and after experimental design. This is the gap the project addresses."
)

new_page_break()

print("Chapter 2 done")

# ===========================================================================
# CHAPTER 3: METHODOLOGY / SYSTEM DESIGN
# ===========================================================================
chapter_title("CHAPTER 3\nMETHODOLOGY / SYSTEM DESIGN")

section_heading("3.1 Overview of Proposed Methodology")
body(
    "The system is structured as a five stage pipeline executed for each user question, with "
    "the fourth stage, evidence pruning, conditionally active depending on the experimental "
    "condition. This allows a direct baseline versus treatment comparison using an otherwise "
    "identical pipeline. All five stages described below are now implemented and running end "
    "to end, and Chapter 4 reports on their behaviour in practice."
)

section_heading("3.2 System Architecture")
body("The pipeline flow is shown in Figure 3.1.")

fig_box = doc.add_paragraph()
fig_box.alignment = WD_ALIGN_PARAGRAPH.CENTER
fig_lines = [
    "Question",
    "|",
    "v",
    "[1] Chunking  (offline, on source documents)  -->  overlapping text passages",
    "|",
    "v",
    "[2] Embedding + Indexing  -->  vector representations stored in a FAISS index",
    "|",
    "v",
    "[3] Retrieval  -->  top-N candidate passages by cosine similarity",
    "|",
    "v",
    "[4] Evidence Pruning (Information Gain Pruning)  --  skipped in baseline condition  --",
    "|",
    "v",
    "[5] Generation + Confidence Scoring  -->  final answer + confidence flag",
]
for line in fig_lines:
    r = fig_box.add_run(line + "\n")
    r.font.name = "Consolas"
    r.font.size = Pt(10.5)
caption_below("System architecture and five-stage pipeline flow", "3.1")

body(
    "During evaluation, every question is processed twice, once with stage four skipped, the "
    "baseline condition, in which the top retrieved passages are passed directly to stage five, "
    "and once with stage four active, the treatment condition. Because stages one, two, three, "
    "and five are held identical between the two runs, any difference in the confidence flag "
    "rate at stage five can be attributed specifically to the pruning step, which supports the "
    "causal interpretation of the core experimental result."
)

section_heading("3.3 Module Description")
add_table(
    ["Module", "Responsibility"],
    [
        ["Chunking module", "Splits source documents into overlapping text passages of approximately two hundred to four hundred words each"],
        ["Embedding and indexing module", "Converts text passages into dense vector embeddings and builds a searchable FAISS index"],
        ["Retrieval module", "Given a question, retrieves the top candidate passages by cosine similarity"],
        ["Evidence pruning module", "Scores each retrieved candidate by its measured contribution to generator decisiveness, Section 3.4.1, and retains only the highest scoring candidates"],
        ["Generation and confidence scoring module", "Generates the final answer from the retrieved evidence, pruned or unpruned, and computes an internal confidence score for it, Section 3.4.2"],
        ["Evaluation harness", "Runs the full pipeline under both conditions across the evaluation set, recording accuracy, flag rate, calibration, and latency"],
    ],
    caption="Module description", table_number="3.1"
)

section_heading("3.4 Algorithms and Workflow")

subsection_heading("3.4.1 Evidence Pruning: Information Gain Pruning, Compute Adapted")
body(
    "The original Information Gain Pruning method proposed by Song et al. [1] evaluates "
    "generator utility across combinations of candidate passages together, which is "
    "computationally prohibitive on a single GPU with four gigabytes of video memory. This "
    "project instead adopts a single passage marginal scoring adaptation, implemented as "
    "follows."
)
numbered_list([
    "Given a question and N retrieved candidate passages, generate a short draft answer, "
    "capped at approximately twenty tokens, using no supporting context, and record the mean "
    "per token log probability of this generation as conf_none.",
    "For each candidate passage, generate a short draft answer using only that passage as "
    "context, and record the mean per token log probability as conf_chunk.",
    "Compute the information gain score for each candidate as conf_chunk minus conf_none.",
    "Rank all candidates by this score in descending order and retain the top scoring "
    "candidates up to the configured keep count.",
    "Pass only the retained passages, concatenated, as context to the final answer generation "
    "step.",
])
body(
    "This scores the model's confidence in an answer it actually produces, not the perplexity "
    "of the prompt text itself. During implementation, an early version of this module scored "
    "prompt perplexity instead, using the loss of the context and question text under the "
    "model, which measures how typical the input text looks to the model rather than whether a "
    "passage actually helped it decide on an answer. This was identified through code review "
    "against the intended algorithm and corrected before any results were generated. Section "
    "4.2 discusses this and the other issues found during implementation in more detail."
)

subsection_heading("3.4.2 Confidence Signal: Entropy and Consistency")
body("The confidence signal combines two components into a single score.")
bullet_list([
    "Token level predictive entropy, the mean entropy of the tokens in the final generated "
    "answer, computed from the same generation call that produces the answer.",
    "Two sample low temperature consistency, in which the answer is generated a second time at "
    "a low, non zero sampling temperature. Both generations are embedded and their cosine "
    "similarity is computed. A low similarity between the two samples, indicating the model "
    "produced meaningfully different answers under near deterministic sampling, is treated as "
    "an independent indicator of uncertainty.",
])
body(
    "The two components are combined as confidence equals one half times normalized entropy "
    "confidence plus one half times the consistency score. An answer is flagged as likely "
    "unreliable if this combined score falls below a threshold set by the calibration procedure "
    "in Section 3.4.3. The equal weighting is an initial value, to be revisited once empirical "
    "calibration data is available."
)
body(
    "An early implementation of this rule checked entropy and consistency against two separate "
    "thresholds joined by an OR condition, rather than checking the single combined score "
    "described above. Under that rule, either signal alone could trigger a flag regardless of "
    "the other, which does not match the intended single threshold design and made the flag "
    "rate difficult to reason about when adjusting either threshold. This was found during "
    "testing and corrected to use one threshold compared against the one combined score, "
    "described further in Section 4.2."
)

subsection_heading("3.4.3 Threshold Calibration Procedure")
numbered_list([
    "A calibration subset of approximately fifteen to twenty percent of the evaluation set is "
    "reserved and excluded from the final baseline versus treatment comparison.",
    "The baseline pipeline is run on the calibration subset only, and for each question the "
    "confidence score and the ground truth correctness of the generated answer are recorded.",
    "A threshold is chosen from the calibration data, either by maximising the Youden's J "
    "statistic across candidate thresholds from a Receiver Operating Characteristic analysis, "
    "or by fixing a target false flag rate and selecting the threshold that achieves it.",
    "The chosen threshold is frozen and applied unchanged to both the baseline and treatment "
    "pipelines on the remaining, non calibration portion of the evaluation set. It is not "
    "re-selected after treatment condition results are observed, which preserves the validity "
    "of the flag rate comparison as a causal measurement.",
    "Calibration quality is additionally reported through a reliability diagram and the "
    "Expected Calibration Error computed on the calibration subset.",
])
body(
    "This procedure has not yet been run, since it depends on the evaluation set described in "
    "Section 3.5, which is still under construction. The confidence threshold and the entropy "
    "normalisation scale currently used in the implementation, 0.5 and 0.3 respectively, are "
    "placeholder values chosen to sit in a reasonable range based on entropy values actually "
    "observed on the deployed model, not values derived from labelled calibration data. This is "
    "stated plainly here so that early demonstrations of the system are not mistaken for a "
    "calibrated result."
)

section_heading("3.5 Tools, Technologies, and Datasets")
add_table(
    ["Category", "Selection"],
    [
        ["Programming language", "Python 3.11"],
        ["Local language model", "Qwen2.5-1.5B-Instruct, 4-bit quantized"],
        ["Quantization library", "bitsandbytes"],
        ["Embedding model", "sentence-transformers, all-MiniLM-L6-v2, 384-dimensional"],
        ["Vector index", "FAISS (faiss-cpu)"],
        ["Document chunking", "Custom sliding-window word chunker"],
        ["Document ingestion", "Plain text, PDF (pypdf), and Word documents (python-docx)"],
        ["Evaluation data access", "HuggingFace datasets library"],
        ["Demonstration interface", "Streamlit, alongside a Typer-based command line interface"],
        ["Development environment", "WSL2 Ubuntu, adopted after a native Windows DLL conflict, Section 3.6"],
        ["Supplementary compute", "Google Colab free tier T4 GPU, used only if a computation exceeds local VRAM capacity"],
    ],
    caption="Tools and technologies", table_number="3.2"
)
add_table(
    ["Source", "Approximate size", "Purpose"],
    [
        ["SQuAD 2.0 / TriviaQA (public benchmark)", "150-200 pairs",
         "General domain evaluation, with SQuAD 2.0's unanswerable questions also testing correct abstention"],
        ["Custom domain corpus (recent news event)", "Part of 80-150 pairs",
         "Hand constructed pairs from a bounded, recent event postdating the model's training data"],
        ["Supplementary Wikipedia topic", "Remainder of 80-150 pairs",
         "Additional hand constructed pairs if required to reach the target evaluation set size"],
    ],
    caption="Evaluation dataset composition (planned, construction not yet started)", table_number="3.3"
)
body(
    "The target evaluation set size remains approximately two hundred and fifty to three "
    "hundred and fifty question answer pairs, with the custom corpus pairs to be constructed "
    "independently by each of the two project members and cross checked before use. This "
    "construction has not yet begun and is the single largest remaining item before the full "
    "calibration and evaluation described in Section 3.4.3 can be carried out."
)

section_heading("3.6 Implementation Notes and Deviations")
body(
    "The system is being developed inside WSL2 Ubuntu rather than natively on Windows. This "
    "followed a reproducible crash, an access violation, encountered when importing FAISS, "
    "PyTorch, Transformers, and scikit-learn together under native Windows Python, traced to a "
    "DLL level conflict between independently built Windows wheels rather than a version "
    "mismatch that could be pinned around. The same package combination imports cleanly under "
    "WSL2 with GPU passthrough to the same RTX 3050 Ti, and this has been the development "
    "environment since."
)
body(
    "The pruning module scores candidate passages sequentially rather than in a single batched "
    "generation call. This was a deliberate choice to keep peak VRAM usage predictable on a "
    "four gigabyte GPU. Batching the scoring calls into one pass is a valid future speed "
    "optimisation but was kept out of the first correctness focused implementation, since it "
    "changes memory behaviour in ways that are easier to reason about once the scoring logic "
    "itself is confirmed correct."
)
body(
    "A further deviation from the originally proposed baseline behaviour was found and fixed "
    "during testing. The baseline condition, evidence pruning switched off, was retrieving "
    "fewer passages than the treatment condition retrieves before pruning, rather than "
    "retrieving the same top-N passages and passing all of them through unfiltered. This meant "
    "the baseline was not actually naive top-N retrieval as intended, and any comparison against "
    "it would not have been a fair one. It has been corrected so that the baseline always "
    "retrieves the same top-N passages as the treatment condition and passes all of them to the "
    "generator without filtering."
)

section_heading("3.7 Summary")
body(
    "This chapter presented the five stage system architecture, the compute adapted "
    "Information Gain Pruning algorithm and confidence signal formulation that form the "
    "project's principal technical contribution, the calibration procedure planned for the "
    "confidence threshold, the tools and datasets in use, and a set of implementation notes "
    "describing where the working system was refined against the originally proposed design. "
    "Chapter 4 reports on the implementation carried out so far, the testing performed, and the "
    "interim results obtained."
)

new_page_break()

print("Chapter 3 done")

# ===========================================================================
# CHAPTER 4: IMPLEMENTATION AND RESULTS
# ===========================================================================
chapter_title("CHAPTER 4\nIMPLEMENTATION AND RESULTS")

section_heading("4.1 Implementation Overview")
body(
    "All five pipeline stages described in Chapter 3 are implemented and running end to end. "
    "The chunking, embedding, indexing, and retrieval stages were verified directly against "
    "their intended design, the chunker produces correctly overlapping windows, and the "
    "embedder's use of an inner product index over normalised vectors is mathematically "
    "equivalent to cosine similarity search, matching the documented method. The pruning and "
    "confidence scoring stages required correction during testing, described in Section 4.2."
)
body(
    "Two interfaces are available for interacting with the system. A command line interface, "
    "built with Typer, allows a single question to be run against the indexed corpus with "
    "explicit control over every pipeline parameter, useful for scripted or repeated testing. A "
    "Streamlit web application provides an interactive demonstration, showing the retrieved "
    "passages with their kept or pruned status and Information Gain score, the generated "
    "answer, and the entropy, consistency, and combined confidence values, alongside sliders "
    "for every tunable parameter. Both interfaces call the same underlying pipeline code, so "
    "behaviour is identical between them."
)
body(
    "Document ingestion supports plain text, PDF, and Microsoft Word files, extracted to plain "
    "text before chunking, so the system can be pointed at a real document, such as a job "
    "description or a policy document, rather than only short hand typed passages. This was "
    "added specifically to make testing and demonstration possible against realistic documents "
    "instead of synthetic text written only to exercise the pipeline."
)

section_heading("4.2 Testing and Validation")
body(
    "Testing to date has consisted of direct code review against the documented algorithms, "
    "manual end to end runs on real hardware with the real quantized model, and the small scale "
    "quantitative comparison reported in Section 4.3. This testing surfaced three genuine "
    "correctness issues, summarised in Table 4.1, each of which was identified, understood, and "
    "corrected before further results were produced."
)
add_table(
    ["Issue", "What was wrong", "Correction"],
    [
        ["Pruning scored the wrong quantity",
         "The pruning module scored prompt perplexity, how typical the context and question "
         "text looked to the model, rather than the model's confidence in an answer it "
         "actually generated. This does not test what Information Gain Pruning is meant to "
         "test.",
         "Rewritten to greedily generate a short draft answer with and without each candidate "
         "passage, and score the mean log probability of the generated tokens, matching the "
         "algorithm in Section 3.4.1."],
        ["Confidence flag used two separate thresholds instead of one",
         "The flag was computed as entropy above a threshold, or consistency below a "
         "threshold, two independently combined raw checks, while a separate combined score "
         "was displayed but never actually used in the flag decision. Either signal alone "
         "could trip the flag regardless of the other.",
         "Collapsed to the single combined score design in Section 3.4.2, one threshold "
         "compared against one score."],
        ["Baseline retrieved fewer passages than the treatment condition",
         "With pruning switched off, the pipeline retrieved only the smaller, post pruning "
         "passage count instead of the same top-N passages the treatment condition retrieves "
         "before pruning, so the baseline was not actually naive, unfiltered retrieval.",
         "Corrected so the baseline always retrieves the same top-N passages as the "
         "treatment condition and passes all of them to the generator unfiltered."],
    ],
    caption="Correctness bugs identified and fixed during implementation", table_number="4.1"
)
body(
    "Each of these was found by comparing the running code's actual behaviour against the "
    "algorithm as documented in Chapter 3, rather than by the system producing an obviously "
    "wrong answer. This is treated as an argument for keeping the documented algorithm "
    "specification and the implementation in close, continual comparison throughout the "
    "project, rather than as evidence the system is unreliable."
)

section_heading("4.3 Interim Quantitative Results")
body(
    "A first, small scale quantitative comparison was carried out to obtain real before and "
    "after numbers ahead of the full evaluation set described in Section 3.5, and to test the "
    "specific condition under which Information Gain Pruning is expected to help, a retrieval "
    "set that actually contains irrelevant material alongside relevant material. This is not a "
    "substitute for the planned evaluation, it is a small, real, hardware run intended to "
    "produce genuine interim evidence rather than only manual, ad hoc questioning."
)
body(
    "The test corpus combined three sections of a real internship job description, "
    "totalling seven passages after chunking, with three unrelated distractor paragraphs "
    "describing the water cycle, a cookie recipe, and the Eiffel Tower, topics with no "
    "connection to the job description. Retrieval was configured to return every indexed "
    "passage for every question, so that similarity based retrieval itself filtered nothing "
    "out, and any difference between conditions could be attributed to the pruning step alone "
    "rather than to retrieval. Six questions were asked against this corpus under both the "
    "baseline and treatment conditions, covering narrow factual questions, a broad listing "
    "question, and one question entirely unrelated to every indexed document, included to "
    "probe how the system behaves when nothing relevant has been retrieved. As Section 4.4 "
    "discusses, this last question turned out to test something narrower than intended, since "
    "the model could answer it correctly from pretrained knowledge alone."
)
add_table(
    ["ID", "Category", "Baseline distractors used", "Treatment distractors used",
     "Baseline score", "Treatment score"],
    [
        ["Q1", "In-corpus factoid", "3 of 3", "0 of 3", "0.823", "0.903"],
        ["Q2", "In-corpus factoid", "3 of 3", "1 of 3", "0.889", "0.797"],
        ["Q3", "In-corpus broad listing", "3 of 3", "2 of 3", "0.864", "0.815"],
        ["Q4", "In-corpus broad listing", "3 of 3", "1 of 3", "0.789", "0.773"],
        ["Q5", "In-corpus narrow factoid", "3 of 3", "1 of 3", "0.773", "0.767"],
        ["Q6", "Out-of-corpus, abstention test", "3 of 3", "1 of 3", "0.832", "0.864"],
    ],
    caption="Interim baseline versus treatment comparison on a real mixed-relevance corpus",
    table_number="4.2"
)
body(
    "Across the six questions, the baseline condition used all three distractor passages every "
    "time, since it passes every retrieved passage through unfiltered by design. The treatment "
    "condition reduced distractor use to an average of one passage out of three, a reduction of "
    "roughly two thirds, and eliminated distractor use entirely on Q1. Q1 is the clearest "
    "illustration of Information Gain Pruning working as intended, a direct salary question "
    "about the job posting. The baseline answer was correct but padded its reasoning with an "
    "explicit multi step structure despite none of the distractor material being relevant, "
    "while the treatment answer, with every distractor pruned out, gave the same correct figure "
    "directly and followed it with a short, accurate explanation of what the figure represents."
)

section_heading("4.4 Comparison and Analysis")
body(
    "The reduction in distractor use is a genuine, measurable effect and matches the design "
    "intent of Information Gain Pruning described in Chapter 3. Two further observations from "
    "this small run are reported here honestly, since they point directly at what remains to be "
    "done rather than at a failure of the method."
)
body(
    "First, the combined confidence score did not rise consistently with pruning. It increased "
    "for Q1, where the improvement in answer quality was clearest, but decreased slightly for "
    "four of the remaining five questions even as distractor use fell. This indicates that the "
    "confidence score, at its current, uncalibrated threshold and entropy scale, tracks "
    "something more specific than general answer quality, and that pruning's benefit is not "
    "guaranteed to show up as a higher confidence score on every question, particularly for "
    "broad listing questions where removing any passage, relevant or not, can shorten the "
    "answer and change its entropy profile. This is consistent with the point made in Section "
    "3.4.3, that the confidence threshold and entropy scale in use are placeholders and not yet "
    "calibrated against labelled correctness data."
)
body(
    "Second, Q6 initially appeared to expose a limitation of the confidence signal, since "
    "neither condition flagged it despite the question having no connection to any indexed "
    "document. On closer review this conclusion does not follow from the evidence. The model "
    "answered from its own pretrained knowledge, and the answer given, that Canberra is the "
    "capital of Australia, is correct. A correct answer produced from the model's own training "
    "is not a hallucination, so there was nothing here for a hallucination signal to correctly "
    "flag, and a signal that left it unflagged did the right thing. What this example actually "
    "demonstrates is a limitation of the test question rather than the signal. A question "
    "answerable from widely known pretrained knowledge cannot distinguish an answer that is "
    "properly grounded in retrieved evidence from one that is correct by coincidence of what "
    "the model already knew before retrieval was ever run, regardless of which confidence "
    "signal is used to judge it. This is precisely why the evaluation plan in Section 3.5 calls "
    "for a custom corpus built from events reported after the base model's training cutoff, so "
    "that any correct answer on that subset can only have come from retrieval, not memorised "
    "recall, making hallucination detection unambiguous in a way an out-of-corpus but "
    "pretraining-answerable question cannot. Q6 is kept in this report as a documented "
    "methodological correction rather than quietly removed, since recognising that a "
    "plausible-looking result does not support the conclusion it first appeared to support is "
    "itself part of testing the confidence signal honestly."
)
body(
    "Taken together, this small run supports a more precise version of the project's central "
    "claim than a blanket statement that pruning helps. Pruning measurably improves what "
    "evidence reaches the generator when the retrieval set actually contains irrelevant "
    "material, and this shows up clearly in the generated answer when the irrelevant material "
    "was substantial. It does not, on this evidence, reliably raise the current uncalibrated "
    "confidence score. The calibration procedure in Section 3.4.3, once the evaluation set "
    "exists, is where this project expects to measure whether pruning's benefit is visible in "
    "the flag rate once the threshold is set principled rather than guessed, and the "
    "recent-news subset of that evaluation set, once built, is where the signal's ability to "
    "catch a genuinely fabricated answer, as opposed to a correct answer that merely was not "
    "retrieved, can actually be measured."
)

section_heading("4.5 Limitations Identified So Far")
bullet_list([
    "The confidence threshold and entropy normalisation scale are placeholder values, not yet "
    "calibrated against labelled correct or incorrect answers.",
    "An out-of-corpus test question (Q6, capital of Australia) initially appeared to expose a "
    "blind spot in the confidence signal, but on review this reflected a flawed test question "
    "rather than a flawed signal. A question answerable from the model's own pretrained "
    "knowledge cannot distinguish proper grounding from correct recall regardless of which "
    "confidence signal is used. The evaluation plan in Section 3.5 already accounts for this "
    "with a recent-news corpus dated after the model's training cutoff for the subset of "
    "questions meant to test hallucination specifically.",
    "Information Gain Pruning scores each candidate passage on its own, not in combination "
    "with the other retained passages, so a passage that only helps when read together with "
    "another passage can be scored as low utility and pruned, a known limitation of the single "
    "passage marginal scoring adaptation described in Section 3.4.1.",
    "The evaluation set described in Section 3.5 has not yet been built, so every quantitative "
    "result reported here comes from a small, manually assembled corpus rather than the full "
    "planned evaluation.",
])

section_heading("4.6 Individual Contribution")
body(
    "[This section should state, in the student's own words, which parts of the pipeline, "
    "testing, and this report each team member led. For example: Student 1 led the initial "
    "baseline pipeline, corpus and document ingestion work, and the interim quantitative "
    "evaluation described in Section 4.3. Student 2 led the Streamlit interface, the pruning "
    "and confidence scoring modules, and their correction as described in Table 4.1. Both "
    "students contributed to testing, debugging, and this report. Replace this paragraph with "
    "an accurate account before submission, since this is graded individually and must reflect "
    "actual work carried out.]"
)

new_page_break()

print("Chapter 4 done")

# ===========================================================================
# REFERENCES
# ===========================================================================
chapter_title("REFERENCES")

references = [
    "[1] Z. Song, Y. Zhou, X. Kong, J. Jiao, X. Bao, X. You, X. Shi, Y. Zhou, and H. Qi, "
    "\"Less is More for RAG: Information Gain Pruning for Generator-Aligned Reranking and "
    "Evidence Selection,\" arXiv:2601.17532, 2026.",

    "[2] G. van Dijk, \"Detecting Hallucinations in Large Language Models via Internal "
    "Attention Divergence Signals,\" Utrecht University, arXiv:2605.05025, 2026.",

    "[3] S. Farquhar, J. Kossen, L. Kuhn, and Y. Gal, \"Detecting hallucinations in large "
    "language models using semantic entropy,\" Nature, vol. 630, pp. 625-630, 2024.",

    "[4] L. Kuhn, Y. Gal, and S. Farquhar, \"Semantic Uncertainty: Linguistic Invariances for "
    "Uncertainty Estimation in Natural Language Generation,\" in Proc. ICLR, 2023.",

    "[5] J. Kossen et al., \"Semantic Entropy Probes: Robust and Cheap Hallucination Detection "
    "in LLMs,\" arXiv:2406.15927, 2024.",

    "[6] \"Uncertainty Quantification for Language Models: A Suite of Black-Box, White-Box, "
    "LLM-Judge, and Ensemble Scorers,\" arXiv:2504.19254, 2025.",

    "[7] \"Large Language Models Hallucination: A Comprehensive Survey,\" arXiv:2510.06265, 2025.",

    "[8] \"AttentionRAG: Attention-Guided Context Pruning in Retrieval-Augmented Generation,\" "
    "arXiv:2503.10720, 2025.",

    "[9] \"MacRAG: Compress, Slice, and Scale-up for Multi-Scale Adaptive Context RAG,\" "
    "arXiv:2505.06569, 2025.",

    "[10] \"XProvence: Zero-Cost Multilingual Context Pruning for Retrieval-Augmented "
    "Generation,\" arXiv:2601.18886, 2026.",

    "[11] \"Less Is More: Elevating RAG via Performance-Driven Context Compression,\" "
    "arXiv:2508.19282, 2026.",

    "[12] H. Jiang et al., \"LLMLingua-2: Data Distillation for Efficient and Faithful "
    "Task-Agnostic Prompt Compression,\" arXiv:2403.12968, 2024.",

    "[13] H. Jiang et al., \"LongLLMLingua: Accelerating and Enhancing LLMs in Long Context "
    "Scenarios via Prompt Compression,\" arXiv:2310.06839, 2023.",

    "[14] S. Yu et al., \"Multi-Source Knowledge Pruning for Retrieval-Augmented Generation: A "
    "Benchmark and Empirical Study,\" in Proc. ACM CIKM, arXiv:2409.13694, 2025.",

    "[15] Annapurna and Santhosha, \"Hallucination-Aware Adaptive Retrieval-Augmented "
    "Generation for Knowledge-Grounded Question Answering Systems,\" IJRTI, vol. 11, no. 3, 2026.",

    "[16] \"RE-RAG: Improving Open-Domain QA Performance and Interpretability with Relevance "
    "Estimator,\" in Proc. EMNLP, 2024.",

    "[17] \"PruneHal: Reducing Hallucinations in Multimodal Large Language Models through "
    "Adaptive KV Cache Pruning,\" arXiv:2510.19183, 2025. Reviewed and determined not directly "
    "relevant, addresses multimodal and vision hallucination, outside the text retrieval domain "
    "of this project, retained in the list for completeness of the search record.",
]
for ref in references:
    p = para(ref, size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=8)
    p.paragraph_format.left_indent = Inches(0.3)
    p.paragraph_format.first_line_indent = Inches(-0.3)

import os

OUTPUT_NAME = "Project_Report_Chapters1-4.docx"
try:
    doc.save(OUTPUT_NAME)
    saved_as = OUTPUT_NAME
except PermissionError:
    # Target is open elsewhere (e.g. in Word) and locked for writing -- save under
    # a fallback name instead of failing outright.
    saved_as = "Project_Report_Chapters1-4_new.docx"
    doc.save(saved_as)

if os.path.exists("Project_Report_Chapters1-4_partial.docx"):
    os.remove("Project_Report_Chapters1-4_partial.docx")
print(f"Saved {saved_as}")
