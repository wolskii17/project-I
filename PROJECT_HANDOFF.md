# Session Handoff

**If you are a new Claude instance picking this up: read `CLAUDE.md` at the repo root first.** It is the primary reference and links to `docs/PROJECT_SPEC.md` (what and why), `docs/ARCHITECTURE.md` (how), `docs/CHANGELOG.md` (dated log) and `docs/SETUP_AND_TESTING.md` (how to run things). This file is *not* authoritative. It is a disposable note rewritten at the end of each session. If anything here conflicts with `docs/`, trust `docs/`.

This file's job: say where the project stands and what is left to do.

---

## Where things stand (end of 2026-10-12)

- **Everything is on `main` and pushed** to the shared repository (`github.com/Kailash-Murali/project-I`, remote name `teammate`). The working tree is clean.
- **The system is complete and runs three ways:** the CLI (`backend/cli.py`), the Streamlit app (`backend/app.py`), and the React page (`frontend/`, through `backend/api.py`). The user tried the React page, approved its style, and had it widened and its text enlarged for a projector.
- **The method is fixed:** retrieve 10 chunks, IGP pruning keeps 3, generate, score confidence. An optional single retry exists and is off by default and off in every reported result.
- **The result the project rests on** (288 questions over four news articles published after the model's training cutoff):

  | | Baseline | Pruned |
  |---|---|---|
  | Answerable questions correct (of 178) | 165 | 165 |
  | Unanswerable: correctly declined (of 110) | 39 | 51 |
  | Unanswerable: invented an answer | 64 | 51 |
  | Total wrong answers (of 288) | 84 | 72 |
  | Words of context given to the generator | 671 | 198 |

  The drop in invented answers is statistically significant (p = 0.036). The confidence score rises only slightly under pruning and is a weak detector of wrong answers; the docs and the report say so.

## Settled, do not reopen without new information

- Novelty claim, base papers, dataset sources (see `CLAUDE.md`).
- Groundedness is dropped from the reported method. No more confidence-signal variants, evaluation sets or threshold searches. The 50-question synthetic set is not to be relabelled. The hand labels will not be cross-checked.
- **Regeneration stays a single optional retry.** A multi-round loop was built on 2026-10-12 at the user's request, tried by the user, and rejected.
- **`keep_k` stays 3.** Choosing the chunk count per question by entropy was built and evaluated on 2026-10-12 and did not help (82 and 74 wrong answers for its two versions, against 72).
- **Neither of those two experiments goes in the project report** (the user's decision). They are recorded in `docs/ARCHITECTURE.md` §12 only. Their code is on the local branches `regen-loop` and `adaptive-chunks`, which were not pushed.
- The CLI and both web interfaces label the entropy reading "Entropy", not "answer-start entropy".
- Ask before starting long GPU runs.

## What is left to do

### The report (`presentation/generate_report.py`, which builds `Project_Report_Chapters1-4.docx`)
1. **Section 4.6, Individual Contribution, is still a bracketed placeholder.** Each student has to write it in their own words. It is graded individually.
2. **The declaration date is still `[Date]`.**
3. **Page numbers** in the contents list and the list of tables are estimates; fix them in Word after the last regeneration.
4. **There is no concluding chapter.** The script builds Chapters 1 to 4 and the references, and Section 1.6 still calls Chapter 4 "new to this review". Check the college guidelines for what the final submission needs (conclusion and future work, appendices). The guidelines PDF is not in the repo.
5. **The React frontend is not mentioned in the report.** Section 4.1 describes the CLI and Streamlit app only. Decide whether to add a paragraph and a screenshot.
6. **Reliability diagram and Expected Calibration Error** were planned (`docs/ARCHITECTURE.md` §3) and never produced; the report lists this as a limitation. They can be computed from the saved runs without the GPU if wanted.
7. After any of these: regenerate the `.docx` (run `generate_report.py` from the WSL venv) and commit.

### The paper
8. **`report/IEEE_Access_Paper_Draft.tex` is out of date.** It still reports a six-question pilot and has unfilled placeholders where the final results go. It has not been checked against the news evaluation.

### The demo and the viva
9. **Done 2026-10-13: the interface is the React page**, on the 44 news paragraphs.
10. **Done 2026-10-13: the questions are chosen and rehearsed.** Five questions on which the score rises, the pruned answer is as good or better and finishes without being cut off, six spares, three answer-quality examples whose score does not rise, and a limitation with the retry are in `docs/SETUP_AND_TESTING.md` §4c, each checked over repeated unseeded runs (`backend/demo_rehearsal.py`). Still to do by the students: run through the sequence on the page themselves, out loud, on the machine and screen the demo will use, and rehearse it again there (`python demo_rehearsal.py --rounds 4`).
11. **Done 2026-10-13: questions for showing the retry are chosen** (four and three spares, `docs/SETUP_AND_TESTING.md` §4c, "Showing the retry"). Show them in IGP pruned mode by pressing "Retry with more evidence". Each was run only twice; rehearse them again before the demo (`python demo_rehearsal.py --retry --candidates demo_candidates_retry.json --out demo_rehearsal_retry --rounds 4`). The button is on branch `manual-retry`, not merged.
12. **Be ready to explain the code.** For the frontend path: `backend/api.py`, then `frontend/src/store.tsx`. For the method: `backend/src/pruner.py` and `backend/src/generator.py`, with `docs/ARCHITECTURE.md` §2, §3 and §7.

### The second teammate
13. **Kailash needs to pull `main`.** The React page needs Node.js 22 on Windows and `npm install` in `frontend/`.
14. **Kailash needs the article texts.** `data/raw/` is still gitignored, so the four `.txt` files and `news_demo_files/` have to be sent to him separately. The user asked whether committing them has consequences and was told there are none in practice for a private repo, but has not said to commit them. If they say yes: remove the two `data/raw` lines from `.gitignore`, commit, push, and update the docs that say the texts are ignored.
15. **`TEAMMATE_HANDOFF_PROMPT.md`:** the status block at its top is current; the body below it is still the August snapshot. Regenerate it fully if it is going to be used.

### Housekeeping, optional
16. **Older result files were produced with the previous confidence score** and not re-run: `eval_calibration_results.*`, `k_sweep_results_*`, `eval_results.*`. Their scripts use the new defaults. Re-running needs the GPU; ask first.
17. **No automated test suite.** Testing is manual, as described in `docs/SETUP_AND_TESTING.md` §5.
18. **Local branches that can be deleted when no longer wanted:** `regen-loop`, `adaptive-chunks` (the two dropped experiments), `frontend-api`, `regen-evidence-display`, `news-eval-calibration` (all merged), and the older `chat-template-fix`, `groundedness-check`, `pre-groundedness-backup`.
19. **The index in `indexes/`** currently holds the 44 news paragraphs (the user indexed them while testing the page). The Kinaxis demo corpus can be restored with `python setup_demo_corpus.py` in `backend/`.

## Natural next steps (offer, don't assume)
1. Write Section 4.6 and sort out the report's missing parts (items 1 to 5).
2. Rehearse the demo (items 9 to 11).
3. Get Kailash set up (items 13 and 14).

Ask which the user wants to do.
