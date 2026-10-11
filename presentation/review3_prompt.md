# Task for you (new Claude session)

Build one deliverable, a PowerPoint deck, from the content in this file alone. You have **no access** to the team's codebase, repository, or prior conversations. Do not invent facts, numbers, or results beyond what is given below. Where you need transition or framing language between facts, keep it plain and factual, matching the tone of the content given, not promotional or generic AI phrasing.

**Hard rule: no semicolons and no em dashes anywhere in the deck, in any text, on any slide.** Use periods, commas, or separate sentences instead. Check your own output for this before finishing.

**Hard rule: keep the slide count to what is listed below, do not add extra slides.** This deck is deliberately minimal, mapped against an official grading rubric (given in full below). Do not add an agenda slide, a literature review slide, a report progress slide, a team contribution slide, or any other slide not in the list.

---

## Context: what this is for

This is **Review 3** of a two person final year engineering capstone, course BCSE497J Project I, VIT Chennai, School of Computer Science and Engineering. Review 3 is a panel review worth 20 marks, on 16 September 2026. The full official rubric for this review is reproduced exactly below, so you understand what the panel is actually scoring, but the deck itself should read as a natural project update, not as a checklist working through the rubric line by line.

| No. | Evaluation Parameter | Marks | Assessment Focus |
|---|---|---|---|
| 1 | Follow-up on previous review feedback and progress against the approved plan | 3 | 1 mark for action taken on Review 2 comments, 2 marks for progress against approved milestones |
| 2 | Implementation and functional progress | 3 | Working modules representing approximately 50 percent of the approved project scope |
| 3 | Technical accuracy and use of best practices | 3 | Correct methods, algorithms, tools, parameters and implementation practices |
| 4 | Interim testing, results and analysis | 3 | Preliminary outputs, metrics, tables or graphs with appropriate interpretation |
| 5 | Problem-solving and technical refinement | 2 | Identification of technical challenges and evidence of corrective action or improvement |
| 6 | Progress of the project report and documentation | 3 | Updated Chapters 1 to 3 and initial Chapter 4 covering implementation, results and individual contribution |
| 7 | Presentation, teamwork and individual responsibility, response to questions | 3 | Logical presentation, technical understanding, contribution and satisfactory response to panel questions |

Note on this version of the deck: a dedicated report progress slide and a dedicated team contribution slide have been deliberately left out this time, by the team's own choice, since that content is better handled live and in the written report itself. Do not add them back in. Rubric lines 6 and 7 still get a light, honest touch inside other slides where it fits naturally, not as their own slides.

The project itself: **Uncertainty-Aware Evidence Pruning for Hallucination-Resistant RAG**. A Retrieval-Augmented Generation (RAG) system with two parts. Part one, Information Gain Pruning (IGP), selects retrieved evidence passages by how much each one actually improves the generator's confidence in an answer, instead of by embedding similarity alone. Part two, an internal confidence signal built from token entropy and a two sample consistency check, flags generated answers that look likely to be unreliable. The core research question, tested as a controlled before and after comparison: does pruning evidence this way measurably reduce how often that confidence signal has to flag an answer.

Team and identity, use exactly as given, do not invent alternatives:
- Student 1: Varun R Panicker, register number 23BAI1350
- Student 2: Kailash Murali T, register number 23BAI1427
- Guide: Thomas Abraham J V, Associate Professor Senior
- Review date: 16 September 2026

---

## Design requirements

A previous attempt at this exact deck, built directly with python-pptx, was rejected as messy, with spacing off all over the place. Diagnosed causes to avoid repeating:
- Too many decorative shapes per slide, numbered circles, multiple rounded rectangle panels, colored badges, all stacked together, competing for space.
- Text placed inside shapes without confirming it actually fits, causing overflow or cramped wrapping.
- Too many slides for the amount of real content, padding rather than density.

At the same review, the panel also asked for more visual elements, icons and widgets, since the deck had felt too text heavy. Both things are true at once, so balance them deliberately:
- **One clear focal element per slide.** A table, a diagram, a short bullet list, or a small set of icon plus label pairs, not several different kinds of elements competing on the same slide.
- **Add icons where they replace or support a label, not where they just decorate one.** For the pipeline stages, use one small, simple, consistent line style icon per stage (for example, a document icon for chunking, a grid or dot cluster icon for embedding and indexing, a magnifying glass for retrieval, a funnel icon for pruning, a chat bubble or checkmark icon for generation). Keep the icon set visually consistent in style and weight across every slide that uses one, and use the same accent color family throughout.
- **A "widget" is welcome in exactly one place, the results slide**, in the form of one or two small stat callouts (a large number with a short label underneath, in its own compact box) placed beside the table, not instead of it. Do not scatter stat callouts across multiple slides.
- No more than 4 to 5 bullet points on any bullet slide. Trim wording to fit rather than shrinking font size to cram more in.
- Before finalizing, check every text box against the shape or slide bounds it sits in and confirm nothing is cut off, overlapping, or forced into a tiny font to fit.
- Use a real, considered color palette, not default PowerPoint theme colors. Suggested: a dark navy or slate accent for headings, icons and diagram elements, a muted teal or amber for one secondary accent used sparingly (for example the callout widgets or the pruning stage box), off white or white background, dark grey body text. Keep it consistent across every slide.
- Use a clean, professional font pairing available in standard PowerPoint installs (for example Calibri, or a serif title paired with a sans body such as Georgia and Calibri). Consistent sizing, one size for titles, one for body text, used the same way on every slide.
- Every slide needs a small page number. No decorative eyebrow label system if it adds clutter, simplicity is preferred over the previous attempt's approach.
- Use real, native PowerPoint tables for tabular data, not images or text made to look like a table.
- Build the pipeline diagram with native shapes and connectors (rounded rectangles, arrows), not an image.
- 16:9 widescreen. Build with python-pptx, or any tool available in your environment that produces a genuinely well designed, editable .pptx, your judgment on tooling, but the output must be a real .pptx file, not an image or PDF.
- Save the file as `Review3_Presentation.pptx`.
- Once built, review your own output slide by slide and confirm nothing looks unfinished, overlapping, or like a placeholder, before calling it done.

---

## Slide by slide content (10 slides total, do not add more)

### Slide 1: Title
- Title: **Uncertainty-Aware Evidence Pruning for Hallucination-Resistant RAG**
- Subtitle: Review 3, implementation progress and interim results
- Team: Varun R Panicker (23BAI1350), Kailash Murali T (23BAI1427)
- Guide: Thomas Abraham J V, Associate Professor Senior
- Date: September 2026

### Slide 2: The Problem and Our Approach
(A plain, self contained project overview, written as a normal introduction to the work, not framed as a reminder or a recap of anything. Assume the audience wants to hear the problem and the solution stated cleanly before anything else.)

- Retrieval-Augmented Generation systems answer questions by retrieving passages from a document set and handing them to a language model to write the answer.
- Two things commonly go wrong. First, the retrieved passages are often only picked by surface similarity to the question, so irrelevant or conflicting passages get mixed in with the useful ones, which can confuse or mislead the generator. Second, once the model writes an answer, there is usually no good way to tell whether it is trustworthy or made up, since a fabricated answer can sound just as fluent and confident as a correct one.
- This project addresses both problems together. It prunes retrieved passages by how much each one actually helps the model answer with more confidence, instead of by similarity alone, and it computes an internal confidence signal from the model's own generation behavior to flag answers that look unreliable.
- The central question being tested, as a controlled experiment: does this kind of pruning measurably reduce how often the confidence signal has to raise a flag.
- Use one simple two part visual here if it helps, a rough before and after sketch showing a messy pile of retrieved passages narrowing down to a clean, relevant set before reaching the generator. Keep it simple, this is context setting, not the detailed architecture slide.

### Slide 3: Review 2 Feedback and Progress Against Plan
(Answers rubric line 1. Needs both the feedback and the concrete response, plus a one line statement of overall progress against the approved plan. Also carries a brief, honest note on report progress, in place of a dedicated report slide, satisfying part of rubric line 6 without giving it a full slide.)

Panel feedback received at Review 2, kept informal and simplified as it was recorded:
- The project needed more substance, panel felt it was not yet clearly solving a real problem worthy of the scope of a capstone project.
- The explanation needed to be simpler, less technical, for a general audience to follow.
- The presentation needed more visual elements, icons and widgets, to be easier to follow.
- The presentation needed to actually show the pipeline working, not just describe it.

Action taken for this review, use icon plus short label pairs here if it fits well, for example a checkmark icon beside each point:
- Sharpened the research question and backed it with a real, working, testable comparison instead of only a design description, see the results slide later in this deck.
- This presentation itself is built around plain, direct language, a visual pipeline diagram, and a walked through real example, addressing the simplicity, visual, and pipeline demonstration feedback directly.
- A further enhancement is now planned in direct response to the panel's request for more substance, covered later in this deck.

Progress against the approved plan, one line: all five stages of the pipeline are implemented and running end to end, ahead of the original week 11 demo milestone, and the written report (Chapters 1 through 3, and an initial Chapter 4) is being kept up to date alongside this progress rather than written in one pass later.

### Slide 4: System Architecture
(Answers part of rubric line 2. This is the one main diagram slide, use native shapes, arrows, and one small icon per stage.)

Five stage pipeline, show as five connected boxes left to right, each with a small icon and a short label:
1. Chunking. Splits source documents into overlapping text passages.
2. Embedding and Indexing. Converts passages into vectors, builds a FAISS index.
3. Retrieval. Fetches the top candidate passages by similarity for a given question.
4. Evidence Pruning (Information Gain Pruning). Scores each candidate by its actual effect on generator confidence, keeps only the best. Visually distinguish this box with the secondary accent color, it is the core novel contribution, and note underneath it "skipped in the baseline condition, active in the treatment condition".
5. Generation and Confidence Scoring. Produces the final answer and a confidence flag.

Below the diagram, a short status line, not a full list: All five stages run end to end through both a command line tool and a Streamlit web interface. Document ingestion supports plain text, PDF, and Word files. This represents approximately 50 percent or more of the approved project scope, ahead of the original timeline.

### Slide 5: The Pipeline in Action
(A concrete, real worked example, directly answering the earlier panel feedback that the pipeline needed to be shown working, not just described. Use real data exactly as given below, do not alter it. Lay this out as a simple left to right or top to bottom flow of four compact stages, each a short label plus a line or two of real content, not a wall of text.)

Real question run through the actual system: "What is the full-time CTC salary for the Associate Cloud Engineer role at Kinaxis?"

Corpus for this run: one real job description, split into passages, mixed with unrelated distractor passages (about the water cycle, a cookie recipe, and the Eiffel Tower), 7 passages total.

- Retrieved: all 7 passages returned, since retrieval was deliberately set to filter nothing, so only the pruning step could act.
- After pruning (treatment condition): 3 passages kept, all 3 unrelated distractor passages removed, none of the actual job description content lost.
- Generated answer (treatment): "INR14,03,046 per annum. The answer is correct according to the given information..." A direct, correctly stated figure.
- Confidence score: 0.823 without pruning, 0.903 with pruning. Flagged as Confident in both cases, but the pruned run is a noticeably more direct and better supported answer for the same confidence label.

One line underneath: without pruning, the same question produced a correct but padded, multi step answer that visibly worked around the irrelevant distractor passages instead of ignoring them outright.

### Slide 6: Technical Accuracy and Methodology
(Answers rubric line 3. Keep this concise, two short blocks, not a tutorial.)

Block one, Information Gain Pruning, adapted for constrained hardware (a single laptop GPU with 4 gigabytes of VRAM, no fine-tuning):
- For each candidate passage, the model generates a short draft answer using only that passage as context, and a baseline draft answer using no context at all.
- The difference in the model's confidence between the two is the passage's information gain score.
- Only the highest scoring passages are kept and passed to final answer generation.
- This is a compute-adapted, single-passage version of the original method, which normally scores whole combinations of passages together, documented explicitly as an adaptation.

Block two, the confidence signal:
- Combines two components into one score, token level predictive entropy of the generated answer, and a two sample consistency check, where the answer is generated twice at low temperature and the two versions are compared.
- Combined confidence equals one half times normalized entropy confidence plus one half times the consistency score. An answer is flagged when this combined score falls below a threshold.
- Currently, no automatic regeneration is triggered on a low confidence flag, which keeps the measured effect of pruning on the flag rate attributable to pruning alone. A planned change to this is covered later in this deck.

### Slide 7: Interim Testing, Results and Analysis
(Answers rubric line 4. This is the results slide, use a real native table plus one or two small stat callout widgets and a short interpretation line. This is real data, use it exactly as given, do not alter the numbers.)

Setup, one short line: A real internship job description, split into 3 passages, mixed with 3 unrelated distractor passages (about the water cycle, a cookie recipe, and the Eiffel Tower). Retrieval was set to return every passage every time, so only the pruning step could filter anything out. 6 real questions were run through both the baseline (no pruning) and treatment (pruning on) conditions on the same real, quantized language model.

Table, columns: Question, Baseline distractors used, Treatment distractors used, Baseline confidence, Treatment confidence.
| Question | Baseline distractors used | Treatment distractors used | Baseline confidence | Treatment confidence |
|---|---|---|---|---|
| Q1, salary figure | 3 of 3 | 0 of 3 | 0.823 | 0.903 |
| Q2, CGPA requirement | 3 of 3 | 1 of 3 | 0.889 | 0.797 |
| Q3, benefits list | 3 of 3 | 2 of 3 | 0.864 | 0.815 |
| Q4, skills list | 3 of 3 | 1 of 3 | 0.789 | 0.773 |
| Q5, monthly day off | 3 of 3 | 1 of 3 | 0.773 | 0.767 |
| Q6, out of corpus question | 3 of 3 | 1 of 3 | 0.832 | 0.864 |

Suggested stat callout widgets, place beside the table: "100 percent to about 33 percent, average distractor passages used, baseline versus pruned" and, if a second one is wanted, "0 of 3 distractors, on the clearest single factoid question, fully eliminated".

Interpretation line below the table: Across these questions, the baseline used all three distractor passages every time, since it filters nothing. The treatment condition reduced distractor use to an average of about one in three, and removed it completely on the clearest, most direct question. Confidence score movement was mixed rather than uniformly higher after pruning, which is itself an honest, reportable finding, not a hidden weak spot, and it is exactly what motivates the calibration and enhancement work planned next. This is a small, real, interim result, not yet the full planned evaluation.

### Slide 8: What Is Left, and How the Confidence Threshold Will Be Calibrated
(Answers rubric line 1's "progress against approved plan" component and gives the panel a concrete, credible view of the path to a finished result. Use a compact table for the remaining milestones, plus a short numbered explanation of the calibration method itself, since that is the one piece of the design not yet implemented and panels will likely ask about it directly.)

Table, columns: Remaining milestone, Status.
| Remaining milestone | Status |
|---|---|
| Full evaluation set, public benchmark questions plus a hand-written custom domain set, roughly 250 to 350 question and answer pairs total | Not yet started, next immediate task |
| Hold out a calibration split, about 15 to 20 percent of the evaluation set, kept separate from the final comparison | Depends on the evaluation set above |
| Calibrate and freeze the confidence threshold using only the calibration split | Method decided, not yet run, see below |
| Full scale baseline versus pruned comparison across the complete evaluation set, replacing today's small interim run | Depends on the two items above |
| Pruning aggressiveness ablations, and a calibration quality check | Planned after the full comparison |

How the threshold will be calibrated, stated plainly since this replaces a currently hardcoded, placeholder value:
1. Run the baseline, unpruned pipeline on the calibration split only, and record each question's confidence score alongside whether the answer was actually correct, using known answers.
2. Plot these as a reliability curve and choose the threshold that best separates correct from incorrect answers, using a standard statistical criterion (Youden's J statistic) rather than a guess.
3. Freeze that threshold. It is then applied unchanged to both the baseline and pruned runs on the remaining evaluation set, and is never adjusted again after seeing the pruned condition's results, which is what keeps the final flag rate comparison a fair, controlled measurement rather than a tuned one.
4. Report the calibration quality itself alongside the main result, specifically how well the confidence score actually tracks real correctness on the calibration split, not just assume it does.

One closing line: this is the last piece standing between the current interim demo and the full, final result the project is built to produce, and it is scheduled as the immediate next step ahead of the November deadline.

### Slide 9: Planned Enhancement, Confidence-Gated Regeneration
(A forward looking slide, framed as a direct response to feedback for more substance and depth beyond the core comparison. This is planned work, not yet built, and the deck should say so plainly rather than imply it already exists.)

- In response to feedback that the project needed more depth, the next planned addition is a bounded regeneration step that acts on the confidence signal already built.
- When an answer is flagged as unreliable, the system will automatically expand the evidence given to the generator, using the ranking Information Gain Pruning already computes, pulling in the next best passages that were previously left out, then generate the answer once more.
- This retry is capped at one attempt per question, to keep resource use predictable and the effect measurable rather than open ended.
- It will be measured as its own separate before and after step, layered on top of the existing pruning comparison rather than mixed into it, so the original pruning result stays clean and the added value of regeneration can be judged on its own.
- Sequenced deliberately after the full evaluation set and a properly calibrated confidence threshold are in place, since a stable baseline is needed before this addition can be shown to help.

### Slide 10: Thank You
- "Thank you"
- "Questions and discussion"
- Team and guide names again, small, bottom of slide: Varun R Panicker (23BAI1350), Kailash Murali T (23BAI1427), guide Thomas Abraham J V.

---

# Final checklist before you deliver
- [ ] Exactly 10 slides, matching the list above, no additions, no report progress slide, no team contribution slide.
- [ ] Zero semicolons and zero em dashes anywhere in any slide text.
- [ ] Slide 2 reads as a natural project introduction, not as a recap or reminder of anything.
- [ ] The pipeline diagram on slide 4 uses real native shapes, arrows, and one small consistent icon per stage, not images.
- [ ] Slide 5 uses the real example data exactly as given, laid out as a clear step by step flow, not a wall of paragraph text.
- [ ] The table on slide 7 is a real native PowerPoint table with the exact data given, not altered or rounded differently, plus one or two stat callout widgets beside it.
- [ ] The table on slide 8 lists the remaining milestones exactly as given, and the calibration steps below it are numbered and easy to follow at a glance.
- [ ] Icons are used consistently in the same style and color family everywhere they appear, and only where they support a label, not scattered for decoration.
- [ ] No slide has more than about 5 bullet points or feels visually crowded.
- [ ] You have personally reviewed every slide for text overflow, overlap, or cramped spacing before finishing.
- [ ] Saved as `Review3_Presentation.pptx`.
