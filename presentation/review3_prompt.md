# Task for you (new Claude session)

Build one deliverable, a PowerPoint deck, from the content in this file alone. You have **no access** to the team's codebase, repository, or prior conversations. Do not invent facts, numbers, or results beyond what is given below. Where you need transition or framing language between facts, keep it plain and factual, matching the tone of the content given, not promotional or generic AI phrasing.

**Hard rule: no semicolons and no em dashes anywhere in the deck, in any text, on any slide.** Use periods, commas, or separate sentences instead. Check your own output for this before finishing.

**Hard rule: keep the slide count to what is listed below, do not add extra slides.** This deck is deliberately minimal, mapped one-to-one against an official grading rubric (given in full below). Do not add a agenda slide, a motivation slide, a literature review slide, or any other slide not in the list. If something feels like it is missing, it is because that content belongs in the written report, not this deck.

---

## Context: what this is for

This is **Review 3** of a two-person final-year engineering capstone, course BCSE497J Project I, VIT Chennai, School of Computer Science and Engineering. Review 3 is a panel review worth 20 marks, on 16 September 2026. The full official rubric for this review is reproduced exactly below. Build the deck so a panel member can see, at a glance, which slide answers which rubric line.

| No. | Evaluation Parameter | Marks | Assessment Focus |
|---|---|---|---|
| 1 | Follow-up on previous review feedback and progress against the approved plan | 3 | 1 mark for action taken on Review 2 comments, 2 marks for progress against approved milestones |
| 2 | Implementation and functional progress | 3 | Working modules representing approximately 50 percent of the approved project scope |
| 3 | Technical accuracy and use of best practices | 3 | Correct methods, algorithms, tools, parameters and implementation practices |
| 4 | Interim testing, results and analysis | 3 | Preliminary outputs, metrics, tables or graphs with appropriate interpretation |
| 5 | Problem-solving and technical refinement | 2 | Identification of technical challenges and evidence of corrective action or improvement |
| 6 | Progress of the project report and documentation | 3 | Updated Chapters 1 to 3 and initial Chapter 4 covering implementation, results and individual contribution |
| 7 | Presentation, teamwork and individual responsibility, response to questions | 3 | Logical presentation, technical understanding, contribution and satisfactory response to panel questions |

The project itself: **Uncertainty-Aware Evidence Pruning for Hallucination-Resistant RAG**. A Retrieval-Augmented Generation (RAG) system with two parts. Part one, Information Gain Pruning (IGP), selects retrieved evidence passages by how much each one actually improves the generator's confidence in an answer, instead of by embedding similarity alone. Part two, an internal confidence signal built from token entropy and a two-sample consistency check, flags generated answers that look likely to be unreliable, without an automatic regeneration loop. The core research question, tested as a controlled before-and-after comparison: does pruning evidence this way measurably reduce how often that confidence signal has to flag an answer.

Team and identity, use exactly as given, do not invent alternatives:
- Student 1: Varun R Panicker, register number 23BAI1350
- Student 2: Kailash Murali T, register number 23BAI1427
- Guide: Thomas Abraham J V, Associate Professor Senior
- Review date: 16 September 2026

---

## Design requirements (read this carefully, a previous automated attempt at this exact deck failed on exactly these points)

A first attempt at this deck was built directly with python-pptx and rejected as messy, with spacing off all over the place. Diagnosed causes to avoid repeating:
- Too many decorative shapes per slide (numbered circles, multiple rounded rectangle panels, colored badges) stacked together, competing for space and causing visual clutter.
- Text placed inside shapes without confirming it actually fits, causing overflow or cramped wrapping.
- Too many slides for the amount of real content, padding rather than density.

To avoid this:
- **One clear focal element per slide.** A table, or a diagram, or a short bullet list, not several competing elements. Generous whitespace around the focal element, not filled to the edges.
- Limit decorative shapes (colored boxes, icons, numbered steps) to slides where they add real clarity, specifically the pipeline diagram and the results table. Most slides should be a clean title plus a short, readable bullet list or a native PowerPoint table, nothing more elaborate.
- No more than 4 to 5 bullet points on any bullet slide. Trim wording to fit rather than shrinking font size to cram more in.
- Before finalizing, check every text box against the shape or slide bounds it sits in and confirm nothing is cut off, overlapping, or forced into a tiny font to fit.
- Use a real, considered color palette, not default PowerPoint theme colors. Suggested: a dark navy or slate accent for headings and diagram elements, a muted teal or amber for one secondary accent used sparingly, off-white or white background, dark grey body text. Keep it consistent across every slide.
- Use a clean, professional font pairing available in standard PowerPoint installs (for example Calibri, or a serif title paired with a sans body such as Georgia and Calibri). Consistent sizing: one size for titles, one for body text, used the same way on every slide.
- Every slide needs a small page number. No slide needs a big decorative "eyebrow" label system if it adds clutter, use judgment, simplicity is preferred over the previous attempt's approach.
- Use real, native PowerPoint tables for tabular data, not images or text made to look like a table.
- Build the pipeline diagram with native shapes and connectors (rounded rectangles, arrows), not an image.
- 16:9 widescreen. Build with python-pptx, or any tool available in your environment that produces a genuinely well-designed, editable .pptx, your judgment on tooling, but the output must be a real .pptx file, not an image or PDF.
- Save the file as `Review3_Presentation.pptx`.
- Once built, review your own output slide by slide and confirm nothing looks unfinished, overlapping, or like a placeholder, before calling it done.

---

## Slide by slide content (9 slides total, do not add more)

### Slide 1: Title
- Title: **Uncertainty-Aware Evidence Pruning for Hallucination-Resistant RAG**
- Subtitle: Review 3, implementation progress and interim results
- Team: Varun R Panicker (23BAI1350), Kailash Murali T (23BAI1427)
- Guide: Thomas Abraham J V, Associate Professor Senior
- Date: September 2026

### Slide 2: Review 2 Feedback and Progress Against Plan
(Answers rubric line 1, 3 marks. Needs both the feedback and the concrete response, plus a one-line statement of overall progress against the approved plan.)

Panel feedback received at Review 2, kept informal and simplified as it was recorded:
- The project needed more substance, panel felt it was not yet clearly solving a real problem worthy of the scope of a capstone project.
- The explanation needed to be simpler, less technical, for a general audience to follow.
- The presentation needed more visual elements, icons and widgets, to be easier to follow.
- The presentation needed to actually show the pipeline working, not just describe it.

Action taken for this review:
- Sharpened the research question and backed it with a real, working, testable comparison instead of only a design description, see the results slide later in this deck.
- This presentation itself is built around plain, direct language and a visual pipeline diagram, addressing the simplicity and visual feedback directly.
- A concrete interim result, with a real before and after example, is included later in this deck, directly addressing the pipeline demonstration request.

Progress against the approved plan: all five stages of the pipeline are implemented and running end to end, ahead of the original week 11 demo milestone. Three real implementation issues were found during testing and corrected. A first interim quantitative comparison has been run on real hardware. Full detail on the following slides.

### Slide 3: System Architecture and Implementation Progress
(Answers rubric line 2, 3 marks. This is the one diagram slide, use native shapes and arrows.)

Five stage pipeline, show as five connected boxes left to right:
1. Chunking. Splits source documents into overlapping text passages.
2. Embedding and Indexing. Converts passages into vectors, builds a FAISS index.
3. Retrieval. Fetches the top candidate passages by similarity for a given question.
4. Evidence Pruning (Information Gain Pruning). Scores each candidate by its actual effect on generator confidence, keeps only the best. Visually distinguish this box, it is the core novel contribution, and note underneath it "skipped in the baseline condition, active in the treatment condition".
5. Generation and Confidence Scoring. Produces the final answer and a confidence flag.

Below the diagram, a short status line, not a full list: All five stages run end to end through both a command line tool and a Streamlit web interface. Document ingestion supports plain text, PDF, and Word files. This represents approximately 50 percent or more of the approved project scope, ahead of the original timeline.

### Slide 4: Technical Accuracy and Methodology
(Answers rubric line 3, 3 marks. Keep this concise, two short blocks, not a tutorial.)

Block one, Information Gain Pruning, adapted for constrained hardware (a single laptop GPU with 4 gigabytes of VRAM, no fine-tuning):
- For each candidate passage, the model generates a short draft answer using only that passage as context, and a baseline draft answer using no context at all.
- The difference in the model's confidence between the two is the passage's information gain score.
- Only the highest scoring passages are kept and passed to final answer generation.
- This is a compute-adapted, single-passage version of the original method, which normally scores whole combinations of passages together, documented explicitly as an adaptation.

Block two, the confidence signal:
- Combines two components into one score: token-level predictive entropy of the generated answer, and a two-sample consistency check, where the answer is generated twice at low temperature and the two versions are compared.
- Combined confidence equals one half times normalized entropy confidence plus one half times the consistency score. An answer is flagged when this combined score falls below a threshold.
- No automatic regeneration is triggered on a low confidence flag. This is a deliberate design choice, so that any measured effect of pruning on the flag rate can be attributed to pruning alone, not to a regeneration step acting as a confound.

### Slide 5: Interim Testing, Results and Analysis
(Answers rubric line 4, 3 marks. This is the results slide, use a real native table plus a short interpretation line. This is real data, use it exactly as given, do not alter the numbers.)

Setup, one short line: A real internship job description, split into 3 passages, mixed with 3 unrelated distractor passages (about the water cycle, a cookie recipe, and the Eiffel Tower). Retrieval was set to return every passage every time, so only the pruning step could filter anything out. 6 real questions were run through both the baseline (no pruning) and treatment (pruning on) conditions on the same real, quantized language model.

Table, columns: Question, Baseline distractors used, Treatment distractors used.
| Question | Baseline distractors used | Treatment distractors used |
|---|---|---|
| Q1, salary figure | 3 of 3 | 0 of 3 |
| Q2, CGPA requirement | 3 of 3 | 1 of 3 |
| Q3, benefits list | 3 of 3 | 2 of 3 |
| Q4, skills list | 3 of 3 | 1 of 3 |
| Q5, monthly day off | 3 of 3 | 1 of 3 |

Interpretation line below the table: Across these questions, the baseline used all three distractor passages every time, since it filters nothing. The treatment condition reduced distractor use to an average of about one in three, and removed it completely on the clearest, most direct question. On that question, the baseline gave a correct but padded, multi-step answer despite the irrelevant material, while the treatment gave the same correct figure directly with a short accurate explanation. This is a small, real, interim result, not yet the full planned evaluation.

### Slide 6: Problem-Solving and Technical Refinement
(Answers rubric line 5, 2 marks. Needs real evidence of a challenge found and fixed, use a compact table plus one line about a second, different kind of correction.)

Table, columns: Issue found, Correction made.
| Issue found | Correction made |
|---|---|
| Evidence pruning was scoring how typical the input text looked to the model, not the model's actual confidence in an answer it generated | Rewritten to score confidence in a short generated answer, produced with and without each candidate passage |
| The confidence flag combined two separate raw checks with an OR condition, so either one alone could trigger it | Collapsed to one combined score compared against one threshold, matching the intended design |
| With pruning turned off, the baseline condition was quietly retrieving fewer passages than the treatment condition sees before pruning, so it was not truly naive retrieval | Baseline now always retrieves the same number of passages as the treatment condition, unfiltered |

Below the table, one short paragraph, a different kind of correction, about catching a flawed assumption rather than a code bug: During testing, a question the model could answer correctly from its own general knowledge, despite that answer not being in the retrieved documents, briefly looked like it exposed a gap in the confidence signal. On review, this was identified as a flawed test question rather than a flawed signal, since a model correctly recalling a known fact is not the same as hallucinating. This was caught and corrected before being reported as a result, and it directly shaped the plan to use only post-training-date material for testing hallucination detection specifically going forward.

### Slide 7: Report and Documentation Progress
(Answers rubric line 6, 3 marks. Short status slide, bullet list, no table needed.)

- Chapter 1, Introduction. Updated, covers background, problem statement, objectives, and scope.
- Chapter 2, Literature Review. Complete from Review 2, covering the two base papers and the closest related systems.
- Chapter 3, Methodology and System Design. Updated to reflect the working implementation, including the algorithm descriptions used earlier in this deck.
- Chapter 4, Implementation and Results. Initial version drafted, covering the implementation overview, the testing and correction work, and the interim results shown in this deck.
- The report is maintained progressively, chapter by chapter, alongside a dated change log, rather than written in one pass before a deadline.

### Slide 8: Team Contribution
(Supports rubric line 7, 3 marks, individual responsibility component. Present this split, but note in your own output nothing extra, this is the actual intended content.)

- Varun R Panicker (23BAI1350): led the baseline pipeline, corpus and document ingestion work, and the interim quantitative evaluation shown in this deck.
- Kailash Murali T (23BAI1427): led the Streamlit interface, the pruning and confidence scoring modules, and their correction as described on the problem-solving slide.
- Both members contributed to testing, debugging, and the written report.

### Slide 9: Thank You
- "Thank you"
- "Questions and discussion"
- Team and guide names again, small, bottom of slide.

---

# Final checklist before you deliver
- [ ] Exactly 9 slides, matching the list above, no additions.
- [ ] Zero semicolons and zero em dashes anywhere in any slide text.
- [ ] The pipeline diagram on slide 3 uses real native shapes and arrows, not an image.
- [ ] The tables on slides 5 and 6 are real native PowerPoint tables with the exact data given, not altered or rounded differently.
- [ ] No slide has more than about 5 bullet points or feels visually crowded.
- [ ] You have personally reviewed every slide for text overflow, overlap, or cramped spacing before finishing.
- [ ] Saved as `Review3_Presentation.pptx`.
