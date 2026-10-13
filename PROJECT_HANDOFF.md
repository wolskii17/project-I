# Session Handoff

**If you are a new Claude instance picking this up: read `CLAUDE.md` at the repo root first.** It is the primary reference and links to `docs/PROJECT_SPEC.md` (what and why), `docs/ARCHITECTURE.md` (how), `docs/CHANGELOG.md` (dated log), `docs/SETUP_AND_TESTING.md` (how to run things) and `docs/DEMO_QUESTIONS.md` (what to ask in the demo). This file is *not* authoritative. It is a disposable note rewritten at the end of each session. If anything here conflicts with `docs/`, trust `docs/`.

This file's job: say where the project stands and what is left to do.

---

## Where things stand (end of 2026-10-13)

- **Everything is on `main` and pushed** to the shared repository (`github.com/Kailash-Murali/project-I`, remote name `teammate`). The working tree is clean. The session's work was done on the branches `demo-rehearsal` and `manual-retry`, both now merged.
- **The system is complete and runs three ways:** the CLI (`backend/cli.py`), the Streamlit app (`backend/app.py`), and the React page (`frontend/`, through `backend/api.py`).
- **The method is unchanged:** retrieve 10 chunks, IGP pruning keeps 3, generate, score confidence, flag below 0.85. The automatic retry is still a single optional retry, off by default and off in every reported result.
- **The result the project rests on** (288 questions over four news articles published after the model's training cutoff):

  | | Baseline | Pruned |
  |---|---|---|
  | Answerable questions correct (of 178) | 165 | 165 |
  | Unanswerable: correctly declined (of 110) | 39 | 51 |
  | Unanswerable: invented an answer | 64 | 51 |
  | Total wrong answers (of 288) | 84 | 72 |
  | Words of context given to the generator | 671 | 198 |

  The drop in invented answers is statistically significant (p = 0.036). The confidence score rises only slightly under pruning and is a weak detector of wrong answers; the docs and the report say so.

## What was done on 2026-10-13

All of it was preparation for the panel demo and changed nothing that is reported. Later the same day the similarity top-3 control and the stage timings were run (84, 87 and 72 wrong answers for all 10 chunks, top 3 by similarity and top 3 by IGP), and the final report was written in the college's format; see "The report" below.

- **The demo is planned on the React page**, with the 44 news paragraphs indexed.
- **The demo questions are chosen, rehearsed and approved.** `docs/DEMO_QUESTIONS.md` is the single list: 22 comparison questions where the confidence score rises under pruning, 7 where pressing the retry turns a Not confident answer Confident, 4 where the retry improves the answer without crossing the threshold, 3 answer-quality examples the user chose not to lead with, and a list of what to avoid. The user tested every question on the page and approved them.
- **How they were found:** the entropy part of the score involves no sampling, so the saved readings say in advance where the score must rise. Candidates were then run live several times with `backend/demo_rehearsal.py` and every answer read. Many candidates failed live.
- **Nine of the approved questions are demo-only.** The evaluation set ran out of questions that behave the way the user wanted (turn Confident, answers that finish), so 144 new questions were written about the same four articles (`backend/demo_extra_questions.json`) and screened with `backend/demo_retry_search.py`. They are not an evaluation set and no reported number may use them.
- **A manual "Retry with more evidence" button** was added to the React page (`Pipeline.answer_from_top_ranked()`, `POST /api/retry`). Each press adds the next three chunks until none are left and keeps the new answer only if it scores higher. `Pipeline.run()` does not call it.
- **The page uses the full width in every mode**, not only in Compare.
- **Tried and taken back the same day:** comparing the score with the threshold at two decimals. The flag is again the unrounded score against 0.85.

## Settled, do not reopen without new information

- Novelty claim, base papers, dataset sources (see `CLAUDE.md`).
- Groundedness is dropped from the reported method. No more confidence-signal variants, evaluation sets or threshold searches. The 50-question synthetic set is not to be relabelled. The hand labels will not be cross-checked.
- **The automatic retry stays a single optional retry.** A multi-round loop was built on 2026-10-12 at the user's request, tried by the user, and rejected. The manual button of 2026-10-13 is a separate thing the user asked for and approved; it does not reopen this.
- **`keep_k` stays 3.** Choosing the chunk count per question by entropy was built and evaluated on 2026-10-12 and did not help.
- **Neither of those two experiments goes in the project report.** They are recorded in `docs/ARCHITECTURE.md` §12 only. Their code is on the local branches `regen-loop` and `adaptive-chunks`, which were not pushed.
- **The flag is the unrounded score against 0.85.** Do not bring back the two-decimal comparison.
- The CLI and both web interfaces label the entropy reading "Entropy", not "answer-start entropy".
- Ask before starting long GPU runs, and before stopping the user's running `api.py` (it holds the card).

## What is left to do

### The report (built 2026-10-13 in the college format by `presentation/final_report/`)
Two copies exist, one per student: `presentation/Final_Report_<name>_<regno>.docx` and `.pdf`, 63 pages. The old `generate_report.py` report is superseded. To rebuild: `python presentation/final_report/build_report.py` in the WSL venv, then `presentation\final_report\finish_in_word.ps1` from Windows PowerShell (Word fills in the contents pages and writes the PDFs). Text is in `chapters.py`; every number comes from `data.py`.
1. **The user has not read it yet.** Both students have to be able to defend every sentence in the viva.
2. **Guide's title.** Written as "Prof. Thomas Abraham J V". If it should be "Dr.", change the constant `GUIDE` in `build_report.py` and rebuild.
3. **Kailash has to agree to Section 7.4.** The contribution split is the one Varun gave. The repository history shows the first pipeline, pruning included, arriving from Kailash's repository, so the two students should give the same account if asked.
4. **Dates and signatures** on the declaration, certificate and acknowledgement are left blank for signing.
5. **Acknowledgement:** the guide is described as an expert "in the field of Artificial Intelligence". Change it in `build_report.py` if another field fits better.
6. **What the report says about the weak points,** so nobody is surprised: Section 6.6 says the confidence settings were set on the evaluation set and that the score is a modest detector of individual wrong answers (AUC 0.61); Section 5.4 says the unanswerable answers were read by one reader; Section 7.2 lists four points for improvement. These are short, and they should stay.
7. After any change: rebuild both copies and commit.

### The paper
8. **`report/IEEE_Access_Paper_Draft.tex` is out of date.** It still reports a six-question pilot and has unfilled placeholders where the final results go. It has not been checked against the news evaluation.

### The demo and the viva
9. **Rehearse again on the machine and screen the demo will use.** The questions were approved on this laptop. Answers are sampled, so run the sequence once more shortly before the demo, and re-run the scripts if anything about the setup changes (commands at the foot of `docs/DEMO_QUESTIONS.md`).
10. **Be ready for "were these questions picked?"** They were. The evidence is the 288-question table, not the demo, and across all 288 the score rises only slightly (0.781 to 0.788). Nine of the demo questions are outside the evaluation set. `docs/DEMO_QUESTIONS.md`, "What to keep in mind", has the wording.
11. **Be ready to explain the code.** For the frontend path: `backend/api.py`, then `frontend/src/store.tsx`. For the method: `backend/src/pruner.py` and `backend/src/generator.py`, with `docs/ARCHITECTURE.md` §2, §3 and §7. For the manual retry: `answer_from_top_ranked` in `backend/src/pipeline.py` and `docs/ARCHITECTURE.md` §8.
12. **Offered and not taken up:** showing the score rounded down so a score just under the line never reads "0.85 / 0.85, Not confident", and dropping an unfinished last sentence on the page when an answer hits the token limit. Both are display-only. Do them only if the user asks.

### The second teammate
13. **Kailash needs to pull `main`.** The React page needs Node.js 22 on Windows, `npm install` in `frontend/`, and `npm run build` (or `npm run dev`).
14. **Kailash needs the article texts.** `data/raw/` is still gitignored, so the four `.txt` files and `news_demo_files/` have to be sent to him separately. The demo cannot be run without them. If the user decides to commit them: remove the two `data/raw` lines from `.gitignore`, commit, push, and update the docs that say the texts are ignored.
15. **`TEAMMATE_HANDOFF_PROMPT.md`:** the status block at its top is current as of 2026-10-13; the body below it is still the August snapshot. Regenerate it fully if it is going to be used.

### Housekeeping, optional
16. **Older result files were produced with the previous confidence score** and not re-run: `eval_calibration_results.*`, `k_sweep_results_*`, `eval_results.*`. Their scripts use the new defaults. Re-running needs the GPU; ask first.
17. **No automated test suite.** Testing is manual, as described in `docs/SETUP_AND_TESTING.md` §5.
18. **Local branches.** Merged and safe to delete: `demo-rehearsal`, `manual-retry`, `frontend-api`, `regen-evidence-display`, `news-eval-calibration`. Old and unused: `chat-template-fix`, `groundedness-check`, `pre-groundedness-backup`. **Keep `adaptive-chunks`**: it is the only place holding `backend/eval_adaptive_curves.jsonl`, the entropy readings for 1 to 10 chunks on all 288 questions, which the search for retry questions used. `regen-loop` holds the rejected loop.
19. **The index in `indexes/`** holds the 44 news paragraphs. The Kinaxis demo corpus can be restored with `python setup_demo_corpus.py` in `backend/`.

## Natural next steps (offer, don't assume)
1. Go through the report with the user and settle items 1 to 5.
2. Bring the IEEE draft up to date (item 8).
3. Get Kailash set up (items 13 and 14).

Ask which the user wants to do.
