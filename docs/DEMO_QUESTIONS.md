# Demo questions

The questions to ask in front of the panel, what each should show, and whether it has been confirmed. Last updated 2026-10-13, after you had tested every question on the page and approved them. Start-up steps for the demo are in `docs/SETUP_AND_TESTING.md` §4c.

**Setup these assume:** the React page, the 44 news paragraphs indexed, `top_k` 10, `keep_k` 3, "Retry when not confident" unticked.

**Status column**
- **Approved**: you tried it on the page and said it worked. If one is marked Approved that you did not actually try, change it.
- **Rehearsed**: run several times by script and every answer read, but you have not tried it yourself yet.
- **Avoid**: tried and rejected. Listed so it is not picked up again.

**How to read the numbers.** "5 of 5" is over the runs made so far, not a guarantee. Retrieval, the chunks kept and the entropy reading are the same on every run; the wording of the answer and the consistency reading change. An answer "finishes" when it stops by itself before the 150-token limit; about a quarter of all pruned answers do not, and no question is immune.

When you try a question, update its status and add a line to the log at the bottom.

---

## 1. Confidence rises under pruning

Mode: **Compare**. The pruned score was above the baseline score on every run of each of these.

| # | Question | Baseline | IGP pruned | Pruned answer finishes | Status |
|---|---|---|---|---|---|
| C1 | What size of economy did Vijay set as a target for Tamil Nadu? | 0.82 to 0.85, Not confident on 5 of 5. Correct, but runs on until cut off in 5 of 9. | 0.89 to 0.93, Confident on 5 of 5. Correct, one sentence in 7 of 9. | 8 of 9 | Approved 2026-10-13 |
| C2 | Which micronutrient deficiencies has research associated with poor dietary diversity? | 0.76 to 0.78, Not confident on 4 of 4. Correct. | 0.85 to 0.88, Confident on 4 of 4. Correct, shorter. | 6 of 6 | Approved 2026-10-13 |
| C3 | How many schools did the first phase of the Chief Minister's Breakfast Scheme cover? | 0.85 to 0.87, Confident. 2 of 7 open with "I'll follow these steps". | 0.94 to 0.95, Confident. Two clean sentences. | 6 of 6 | Approved 2026-10-13 |
| C4 | On which day of the week did Modi and Vijay take the first run on the new Chennai Metro stretch? | 0.82 to 0.88, Confident on 2 of 5. Correct 7 of 9. | 0.92 to 0.93, Confident on 5 of 5. Correct 9 of 9. | 8 of 8 | Approved 2026-10-13 |
| C5 | How many calories does each serving under the breakfast scheme provide? | 0.53 to 0.58. Not in the documents; invents a figure in 6 of 10. | 0.65 to 0.74. Declines in 9 of 10. Both Not confident. | 8 of 10 | Approved 2026-10-13 |

Backups, same pattern:

| # | Question | Baseline score | Pruned score | Pruned answer finishes | Status |
|---|---|---|---|---|---|
| C6 | At about what time did Modi offer prayers at the temple? | 0.82 to 0.86, Confident on 1 of 6 | 0.89 to 0.92, Confident on 6 of 6 | 10 of 10 | Approved 2026-10-13 |
| C7 | With whom did Abhishek Sharma share the 108-run second-wicket alliance? | 0.77 to 0.78, Not confident on 5 of 5 | 0.84 to 0.88, Confident on 4 of 5 | 9 of 10 | Approved 2026-10-13 |
| C8 | Around what time did Vijay leave his Neelankarai residence on Sunday? | 0.81 to 0.84, cannot be Confident | 0.86 to 0.87, Confident on 5 of 5 | 8 of 10 | Approved 2026-10-13 |
| C9 | According to Sitharaman, what sits at the centre of macroeconomic policy? | 0.80 to 0.83, Not confident on 5 of 5 | 0.83 to 0.87, Confident on 4 of 5 | 10 of 10 | Approved 2026-10-13 |
| C10 | For how many years was Chennai Metro Rail's Phase II in the making? | 0.82 to 0.85, Not confident on 5 of 5 | 0.83 to 0.88, Confident on 4 of 5 | 9 of 10 | Approved 2026-10-13 |
| C11 | Where did Vijay host Rahul Gandhi for lunch? | 0.85 to 0.88, Confident | 0.88 to 0.92, Confident | 16 of 16 | Approved 2026-10-13 |
| C12 | How many runs was the second-wicket alliance involving Abhishek Sharma worth? | 0.87 to 0.95, Confident | 0.90 to 0.97, Confident | 16 of 16 | Approved 2026-10-13 |
| C13 | At which station does the new Metro stretch connect with the existing network? | 0.75 to 0.80, Not confident | 0.83 to 0.84, Not confident | 10 of 10 | Approved 2026-10-13 |
| C14 | What had coverage of Classes 1 to 5 under the breakfast scheme more recently reached? | 0.66 to 0.77, cannot be Confident | 0.83 to 0.89, Confident on 5 of 6 | 9 of 10, long answers | Tried by you 2026-10-13: the pruned answer scored 0.83 and the retry's answer was cut off. Use only as a spare. |
| C15 | To which classes was the free breakfast programme extended? | 0.71 to 0.79, cannot be Confident | 0.83 to 0.88, Confident on 4 of 5 | 7 of 10 | Approved 2026-10-13 |
| C16 | With which two cities did Vijay want high-speed corridors connecting Chennai? | 0.54 to 0.58 | 0.69 to 0.71, both Not confident | 6 of 6 (baseline cut off in 5 of 6) | Approved 2026-10-13 |

More backups that go from Not confident to Confident, found on 2026-10-13. C17 to C21 are **demo only**: written about the same four articles, not part of the 288 evaluated questions, so do not quote evaluation figures for them. Three runs each (six for C20 and C21), two answers per run.

| # | Question | Baseline | IGP pruned | Pruned answer finishes | Set | Status |
|---|---|---|---|---|---|---|
| C17 | Which party's workers lined the route as Modi's convoy travelled towards Porur? | 0.71 to 0.76, Not confident on 3 of 3. Correct (BJP). | 0.94 to 0.95, Confident on 3 of 3. Correct, about 60 tokens. | 6 of 6 | Demo only | Approved 2026-10-13 |
| C18 | To which campus did the Prime Minister proceed by road from Porur? | 0.74 to 0.80, Not confident on 3 of 3. Opens with the wrong place ("Porur Bypass station", "Porur Campus") in 5 of 6. | 0.93 to 0.94, Confident on 3 of 3. Opens with "IIT Madras." in 6 of 6. | 6 of 6 | Demo only | Approved 2026-10-13 |
| C19 | With whom did Vijay sit for breakfast at the launch of the scheme? | 0.72 to 0.73, Not confident on 3 of 3. Correct; cut off in 2 of 6. | 0.87 to 0.89, Confident on 3 of 3. Correct ("school kids"). | 6 of 6 | Demo only | Approved 2026-10-13 |
| C20 | On which campus is the Jalakandeshwarar Temple where Modi offered prayers? | 0.79 to 0.86, Not confident on 5 of 6. Opens with "Porur" in 3 of 12. | 0.88 to 0.91, Confident on 6 of 6. "IIT Madras." in 12 of 12. | 12 of 12 | Demo only | Approved 2026-10-13 |
| C21 | Who stood beside Narendra Modi at the Metro station in western Chennai? | 0.78 to 0.83, Not confident on 6 of 6. Correct. | 0.85 to 0.93, Confident on 5 of 6 (once 0.849). Correct, often one sentence. | 12 of 12 | Demo only | Approved 2026-10-13 |
| C22 | What was the cost of the first phase of the Chief Minister's Breakfast Scheme? | 0.83 to 0.85, Not confident on 6 of 6. Correct. | 0.88 to 0.89, Confident on 6 of 6. Correct. | 7 of 12. The figure is printed as "Rs 33. 56 crore". | Evaluation | Approved 2026-10-13 |

On each of C17 to C22 the pruned score was higher than the baseline score in every round.

---

## 2. The retry turns a Not confident answer Confident

Mode: **IGP pruned** (not Compare). Ask the question, then press **"Retry with more evidence"** under the answer. Each press adds the next three chunks (6, then 9, then all 10) and keeps the new answer only if it scores higher.

"Set" says where the question comes from. **Evaluation** means it is one of the 288 evaluated questions. **Demo only** means it was written on 2026-10-13 about the same four articles to find more examples of this behaviour; it is not part of the evaluation, so do not quote evaluation figures for it.

| # | Question | First answer (3 chunks) | First press (6 chunks) | Further presses | Answers finish | Set | Status |
|---|---|---|---|---|---|---|---|
| T1 | Which government introduced variety meals in school lunches in 2013? | 0.79 to 0.80, Not confident on 3 of 3. Correct (J Jayalalithaa). | 0.87 to 0.88, Confident on 3 of 3. | Stay Confident; 9 chunks kept on 3 of 3, 10 chunks on 2 of 3. Safe to keep pressing. | 12 of 12 | Evaluation | Approved 2026-10-13 |
| T2 | Who received Modi at the Chennai airport? | 0.83 to 0.84, Not confident on 3 of 3. Correct (Vijay). | 0.87 to 0.89, Confident on 3 of 3. | 9 chunks 0.88 to 0.92, kept on 3 of 3; 10 chunks kept on 2 of 3. Safe to keep pressing. | 12 of 12 | Demo only | Approved 2026-10-13 |
| T3 | Who went with Modi to the Jalakandeshwarar Temple? | 0.83, Not confident on 3 of 3. Correct (Vijay and Arlekar). | 0.90 to 0.92, Confident on 3 of 3. One line in 2 of 3: "Vijay and Arlekar accompanied Modi to the temple." | Press once only. Later answers name only Vijay, and one was cut off. | 6 of 6 for the first answer and first press | Demo only | Approved 2026-10-13 |
| T4 | Who started meals for poor children in Chennai schools in 1922? | 0.83 to 0.85, Not confident on 3 of 3. Correct (P Theagaraya Chetty). | 0.88 to 0.89, Confident on 3 of 3. One sentence in 2 of 3. | Score lower, not kept. | 12 of 12 | Demo only | Approved 2026-10-13 |
| T5 | Who accompanied Modi for the temple visit? | 0.81 to 0.83, Not confident on 5 of 5. Names Vijay; Arlekar only in some answers. | 0.90 to 0.93, Confident on 5 of 5. | 9 chunks kept on 2 of 5; 10 chunks 0.94 to 0.95, kept on 5 of 5. | 12 of 12 counted | Evaluation | Approved 2026-10-13: turned Confident for you |
| T6 | Who introduced meals for underprivileged children in selected Chennai schools in 1922? | 0.83 to 0.85, Not confident on 5 of 6. Correct. Once it scored 0.851 and was Confident straight away, so there was nothing to retry. | 0.85 to 0.90, Confident on 4 of 5. | Mixed. On your run the 9-chunk answer was cut off. | 8 of 9 counted, plus your cut-off | Evaluation | Approved 2026-10-13: turned Confident for you. T4 is the same fact with shorter answers. |
| T7 | What is Gross Fixed Capital Formation a proxy for? | 0.75 to 0.77, Not confident on 3 of 3. Correct (investments). | 0.84 to 0.85, kept, still Not confident on 3 of 3. | Second press 0.85 to 0.88, Confident on 3 of 3. Third press 0.91 to 0.93. Every press kept on 3 of 3. | 10 of 12 | Demo only | Approved 2026-10-13. The one to use if asked to press several times and end Confident. |

Spare: "Who joined Modi for the temple visit at IIT Madras?" (demo only; 0.82 to 0.83 Not confident, then 0.87 to 0.89 Confident on 3 of 3, answers finish; one of the three retry answers names only Vijay).

Three runs per question is thin. T1 to T4 and T7 were chosen because the entropy part of the score makes the first answer unable to reach 0.85 unless the two sampled answers agree almost perfectly, and lets the retry reach it comfortably. That part does not change between runs.

## 3. The retry improves the answer but it stays Not confident

Mode: **IGP pruned**, press the button. You said on 2026-10-13 that these are fine to show but not what you want to lead with.

| # | Question | First answer | After pressing | Set | Status |
|---|---|---|---|---|---|
| N1 | According to government studies, why were some children reaching school without having eaten? | Wrong, 0.60 to 0.64. | Correct from the first press. Score climbs 0.64 to 0.66, then 0.75, then 0.75 to 0.78. First two presses kept on 3 of 3. | Evaluation | Approved 2026-10-13 as working |
| N2 | How did Vijay respond publicly to Rahul Gandhi's detention? | Declines, 0.50 to 0.54. | Correct answer on the first press, kept on 7 of 7 tries, 0.52 to 0.58. | Evaluation | Approved 2026-10-13 as working |
| N3 | Between which two places did Vijay seek support for an interstate Metro connection? | Wrong, 0.67 to 0.69. | First press names Hosur and Bommasandra, 0.76, kept on 2 of 2. Answers open with "To determine ...". | Evaluation | Approved 2026-10-13 |
| N4 | What post does Edappadi K Palaniswami hold in the AIADMK? | Correct, 0.70 to 0.72. | 0.77 to 0.78, then 0.83 to 0.84; both presses kept on 2 of 2. | Evaluation | Approved 2026-10-13 |

## 4. Pruning fixes the answer but the score does not rise

Mode: **Compare**. The strongest examples of pruning improving an answer. Not in the main sequence because you want the score to rise on every screen.

| # | Question | Baseline | IGP pruned | Score | Status |
|---|---|---|---|---|---|
| A1 | According to the article, what did Vijay do that his predecessors as Chief Minister never did? | Wrong 8 of 8 ("broke bread with school kids", from the other article). | Correct 8 of 8 (accompanied the Prime Minister to a temple). | Falls, 0.70 to 0.74 → 0.51 to 0.56 | Rehearsed, not used |
| A2 | Which minister accompanied Vijay at the Thiruvanmiyur launch of the breakfast scheme? | Not in the documents. Invents a name 8 of 8, usually "Arvind Kejriwal". | Declines 8 of 8. | Falls, 0.67 to 0.71 → 0.62 to 0.64 | Rehearsed, not used |
| A3 | What did TVK cadres blow as Modi spoke at the IIT Madras event? | Answers with the placards 8 of 8. | Correct 8 of 8 (the party's whistles). | About level, 0.56 to 0.60 | Rehearsed, not used |

## 5. Avoid

| Question | Why |
|---|---|
| Which classes were covered by the breakfast scheme before the expansion? | Score rises well, but the pruned answer was cut off in 8 of 8. |
| For which two cities did Vijay ask for reconsideration of Metro proposals? | Large score rise, but the pruned run answers "Chennai and Coimbatore" in 4 of 6, which is wrong. |
| Which company manufactured the trains running on the Poonamallee-Vadapalani stretch? | Went the opposite way to the evaluation in live runs. |
| Which contractor built the 3.7-km double-decker section? / Which agency detained Rahul Gandhi? / What is the top speed of the trains on the new Metro stretch? | The baseline mostly declines too, so there is nothing to contrast. |
| By which year is Chennai Metro Phase III expected to be completed? | The pruned run invented a year. |
| Who was India's skipper in the third T20I? (for the retry) | Turns Confident on only 2 of 5 runs. |
| Who led India in the third T20I against the West Indies? (demo only) | The pruned run is Confident and wrong: it answers "Abhishek and Arshdeep" in 6 of 6. The captain was Shreyas Iyer. |
| On which anniversary of his government did Stalin announce the breakfast scheme? | Score rises and turns Confident, but both answers open with "To determine ... I will follow these steps". |
| Which Justice Party leader introduced school meals in Chennai in 1922? / By what time were Modi and Vijay at Porur Bypass station? / Since when has credit growth picked up? (for the retry, demo only) | Answers cut off in most runs. |
| Pressing "Retry with more evidence" on the questions of section 1 | The pruned answer is already Confident there, so every retry scores lower and is thrown away. That is correct behaviour, but it shows nothing. |
| Ticking "Retry when not confident" for the whole demo | On A1 it replaced a direct correct answer with a vaguer one on 4 of 4 tries. |

---

## What to keep in mind

- **The questions were selected.** Across all 288 evaluated questions the score rises only slightly under pruning (mean 0.781 to 0.788, higher on 58%). If the panel asks whether the questions were picked, the answer is yes; the evidence is the 288-question table (84 wrong answers at baseline, 72 pruned), not the demo.
- **The retry helping is the exception.** At the default settings only three of the 178 answerable evaluation questions reliably go from Not confident to Confident on a retry (T1, T5, T6). The demo-only questions were found by writing 144 new ones, keeping the 9 whose entropy readings showed the same pattern or came close to it, and running those live.
- **A score just under the line can read "0.85 / 0.85, Not confident".** The flag compares the unrounded score with 0.85 and the page shows two decimals.
- **Cut-off answers.** An answer stops at 150 tokens whether or not the sentence is finished, because the model is prompted with plain text and does not always stop by itself (`docs/ARCHITECTURE.md` §7). The "finishes" columns show how often each question avoided this.
- **Why the score rises in section 1.** The three kept chunks hold the answer and little else, so the model is more decisive about its first word than with ten chunks. It is the same quantity pruning selects chunks by, so part of the rise is built in (`docs/ARCHITECTURE.md` §3).
- **Why the retry helps in section 2.** On those questions the three chunks IGP ranks highest leave the model undecided, and chunks four to six settle it. The entropy reading drops, and the score crosses the threshold.

## Where the numbers come from

| What | Script | Answers |
|---|---|---|
| Sections 1 and 4 | `python demo_rehearsal.py --candidates demo_candidates_rise.json --out demo_rehearsal_rise` | `backend/demo_rehearsal_rise.md`, `backend/demo_rehearsal.md` |
| C17 to C22 | `python demo_rehearsal.py --candidates demo_candidates_compare_extra.json --out demo_rehearsal_compare_extra` | `backend/demo_rehearsal_compare_extra.md` |
| Sections 2 and 3 | `python demo_rehearsal.py --retry --candidates demo_candidates_retry.json --out demo_rehearsal_retry` | `backend/demo_rehearsal_retry.md` |
| The demo-only questions | `backend/demo_extra_questions.json`, filtered by `python demo_retry_search.py` (add `--compare` for section 1) | `backend/demo_retry_search.jsonl` |

Add `--rounds N` to run more rounds (the scripts resume and only make the missing runs) and `--report` to rebuild the answers file without the GPU. A comparison question costs about 25 seconds per round, a retry question about 45. Stop `python api.py` first: the card cannot hold two copies of the model.

## Log

| Date | What |
|---|---|
| 2026-10-13 | C1 to C5 chosen (score rises, pruned answer as good or better, answer finishes). You tried the sequence and said the questions were good for showing the rise in confidence. |
| 2026-10-13 | C14 demoted after your run: pruned answer 0.83, retry answer cut off. |
| 2026-10-13 | Manual "Retry with more evidence" button added. You found every retry on the section 1 questions was thrown away; sections 2 and 3 added for that. |
| 2026-10-13 | You tried the retry questions: T5 and T6 turned Confident, N1 and N2 improved without turning Confident, and one T6 answer was cut off. T1 to T4 and T7 found and rehearsed in response. |
| 2026-10-13 | You tried T1 to T4 and T7 on the page: all five worked. On your T7 run the second press scored 0.85 and was Confident. |
| 2026-10-13 | The page now uses the full width in IGP pruned and Baseline modes too, at your request. |
| 2026-10-13 | C17 to C22 added at your request for more backups that turn Confident under pruning. |
| 2026-10-13 | You tested every question in sections 1 to 3 on the page and said they are good to go. All marked Approved. |
