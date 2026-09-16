# Session Handoff

**If you are a new Claude instance picking this up: read `CLAUDE.md` at the repo root first.** It's the primary reference and links to `docs/PROJECT_SPEC.md` (what/why), `docs/ARCHITECTURE.md` (how, including current implementation status in §7 and the Phase 2 stretch goal in §8), and `docs/LITERATURE_REVIEW.md` (full 17-paper review) for full detail. This file is *not* authoritative — it's a disposable per-session note rewritten at the end of each session. If anything here conflicts with `docs/`, trust `docs/`.

This file's only job: tell the next session what happened last time and what to do next, without re-explaining anything already captured in `docs/`.

---

## State as of end of session, 2026-09-16 (Review 3 day)

**This session was Review 3 prep, on the day of the review itself.** Prior session (2026-09-15) had already added a guide-suggested Phase 2 stretch goal (confidence-gated regeneration, `docs/PROJECT_SPEC.md` §11 / `docs/ARCHITECTURE.md` §8) — this session didn't touch that, it focused on making the existing interim results demo-able live and fixing a real issue found while dry-running it.

1. **Walked the user through the full project state and produced a Review 3 explanation + presentation script**, mapped against the actual 7-line rubric, using the real committed interim results (`backend/eval_results.md`) rather than inventing anything. Flagged clearly that `presentation/Review3_Presentation.pptx` does not exist yet — `presentation/review3_prompt.md` is only the handoff prompt for a separate session to build it, never run.
2. **Built a way to actually run the real Kinaxis-job-posting demo live**, since it previously only existed as a hardcoded Python list inside `backend/eval_quantitative.py` with no standalone loadable form:
   - `backend/demo_corpus_files/` — the same 6 chunks as 6 separate `.txt` files, for the Streamlit UI's multi-file uploader (upload all 6 at once → 6 clean chunks in one shot).
   - `backend/demo_corpus.txt` + `backend/setup_demo_corpus.py` — a CLI-side fallback (splits on `===`, calls `Pipeline.index_documents()` with 6 separate document strings directly).
   - Verified the two naive alternatives don't work and documented why: uploading the corpus as one combined file blends chunks via the sliding-window chunker, and repeatedly pasting one paragraph at a time doesn't accumulate since `index_documents()` replaces rather than appends.
   - Full usage instructions and the exact 6 questions (matching `eval_results.md`) are now in `docs/SETUP_AND_TESTING.md` §4a.
3. **Found and fixed a real bug/gap while dry-running the live demo**: the generation prompt in `backend/src/generator.py` told the model to "answer directly" but never told it not to narrate its reasoning steps, so Qwen2.5-1.5B-Instruct would sometimes preface simple factoid answers with "To answer this question, I will follow these steps: 1. ... 2. ...". Confirmed this happens even with IGP pruning on, not just baseline — generation is temperature-sampled (`do_sample=True, temperature=0.3`), so answer *style* isn't fully deterministic run to run even with identical evidence, which is a real, useful distinction to have ready if a panelist sees a rambling answer live: pruning controls which evidence reaches the generator, not the verbosity of the output. **Fixed** by adding an explicit instruction to the prompt ("Give only the final answer. Do not describe the steps..."). Does not eliminate the possibility (still sampled), just makes it much less likely. Deliberately did **not** re-run the interim eval or touch the numbers already in `eval_results.md`/the Review 3 report — those reflect the old prompt wording and are left as historical record; the fix only affects fresh/live runs from now on.
4. Logged both of the above in `docs/CHANGELOG.md` (2026-09-16 entry) and added the run instructions to `docs/SETUP_AND_TESTING.md`.

**Committed this session** (see `git log` for exact hashes): the pending 2026-09-15 Phase 2 stretch-goal doc changes (`docs/PROJECT_SPEC.md` §11, `docs/ARCHITECTURE.md` §8, `docs/CHANGELOG.md`) that were sitting uncommitted from the prior session, plus this session's demo-corpus files and the generator.py prompt fix, plus this handoff rewrite. Pushed to `main`.

## What has NOT been done yet
- No evaluation set started — still blocks real threshold calibration (`docs/ARCHITECTURE.md` §3). This is the single biggest gap between the current interim demo and the project's actual documented methodology, and is explicitly the "next immediate task" per the Review 3 materials.
- Recent-news topic for the custom domain corpus — still not chosen.
- `frontend/` (Figma Make scaffold) — still not wired to the backend; Streamlit remains the real demo.
- **The redesigned 10-question, confusable-entity eval corpus** (`backend/eval_quantitative.py`, redesigned 2026-09-14) has still never been run on real hardware — `eval_results.md`/`.json` in the repo still reflect the older, simpler 6-question/6-chunk corpus. Don't present the 10-question version's cases (TechNova/BrightPeak confusables, the Kinaxis amendment memo) as having real results yet; they don't.
- `Review3_Presentation.pptx` does not exist — only the handoff prompt (`presentation/review3_prompt.md`) to build it in a separate session does.
- Phase 2 stretch goal (confidence-gated regeneration, `docs/ARCHITECTURE.md` §8) remains unimplemented and explicitly gated behind the eval set + frozen calibration above — don't start it before those exist.
- The generator.py prompt fix from this session (item 3 above) has not been validated against a fresh full run of `eval_quantitative.py` — only spot-checked live during dry-run testing.

## Natural next steps (offer, don't assume)
1. **How did Review 3 actually go?** Worth asking directly next session — panel feedback should get logged the same way the 2026-09-15 guide feedback was (a changelog entry + a scoped response), not left informal.
2. **Run the full evaluation set construction** (`docs/PROJECT_SPEC.md` §5) — biggest real blocker left, unblocks calibration (`docs/ARCHITECTURE.md` §3), which unblocks both the final baseline-vs-pruned comparison and the Phase 2 stretch goal.
3. **Run the redesigned 10-question confusable-entity eval** (`backend/eval_quantitative.py`) for real, now that the corpus redesign has sat uncommitted-in-spirit (committed as code, but never executed) since 2026-09-14.
4. **Decide whether to actually build `Review3_Presentation.pptx`** now that Review 3 has happened — either run `presentation/review3_prompt.md` against a fresh session as originally planned, or decide it's no longer needed if the review is over.

Ask which the user wants to do rather than picking for them.
