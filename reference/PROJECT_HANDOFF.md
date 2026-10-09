# Session Handoff

**If you are a new Claude instance picking this up: read `CLAUDE.md` at the repo root first.** It's the primary reference and links to `docs/PROJECT_SPEC.md` (what/why), `docs/ARCHITECTURE.md` (how, including current implementation status in §7 and the Phase 2 stretch goal in §8), and `docs/LITERATURE_REVIEW.md` (full 17-paper review) for full detail. This file is *not* authoritative — it's a disposable per-session note rewritten at the end of each session. If anything here conflicts with `docs/`, trust `docs/`.

This file's only job: tell the next session what happened last time and what to do next, without re-explaining anything already captured in `docs/`.

---

## State as of end of session, 2026-09-16 (Review 3 day)

**This session was Review 3 prep and live-testing, on the day of the review itself.** Prior session (2026-09-15) had already added a guide-suggested Phase 2 stretch goal (confidence-gated regeneration, `docs/PROJECT_SPEC.md` §11 / `docs/ARCHITECTURE.md` §8) — this session didn't touch that, it focused on making the existing interim results demo-able live, and found/fixed two more real bugs surfaced by actually running it live against the real corpus.

1. **Walked the user through the full project state and produced a Review 3 explanation + presentation script**, mapped against the actual 7-line rubric, using the real committed interim results (`backend/eval_results.md`) rather than inventing anything. Flagged clearly that `presentation/Review3_Presentation.pptx` does not exist yet — `presentation/review3_prompt.md` is only the handoff prompt for a separate session to build it, never run.
2. **Built a way to actually run the real Kinaxis-job-posting demo live**, since it previously only existed as a hardcoded Python list inside `backend/eval_quantitative.py` with no standalone loadable form:
   - `backend/demo_corpus_files/` — the same 6 chunks as 6 separate `.txt` files, for the Streamlit UI's multi-file uploader (upload all 6 at once → 6 clean chunks in one shot).
   - `backend/demo_corpus.txt` + `backend/setup_demo_corpus.py` — a CLI-side fallback (splits on `===`, calls `Pipeline.index_documents()` with 6 separate document strings directly).
   - Verified the two naive alternatives don't work and documented why: uploading the corpus as one combined file blends chunks via the sliding-window chunker, and repeatedly pasting one paragraph at a time doesn't accumulate since `index_documents()` replaces rather than appends.
   - Full usage instructions and the exact 6 questions (matching `eval_results.md`) are in `docs/SETUP_AND_TESTING.md` §4a.
3. **Found and fixed a real bug/gap while dry-running the live demo**: the generation prompt in `backend/src/generator.py` told the model to "answer directly" but never told it not to narrate its reasoning steps, so Qwen2.5-1.5B-Instruct would sometimes preface simple factoid answers with "To answer this question, I will follow these steps: 1. ... 2. ...". Confirmed this happens even with IGP pruning on, not just baseline — generation is temperature-sampled, so answer *style* isn't fully deterministic run to run even with identical evidence. **Fixed** by adding an explicit instruction to the prompt.
4. **Found and fixed a second, more serious bug live**: asking "list the benefits and perks offered for this role" against the real demo corpus caused IGP to prune away the *only* chunk containing the benefits list, keeping only irrelevant chunks — and the confidence signal then scored the resulting (correct, appropriate) refusal-to-answer as "Confident" (0.841). Root cause: the pruner's scorer (from 2026-09-12) generated a ~20-token draft answer per condition and averaged its per-token log-probability, which structurally rewards short generic completions (a fluent refusal) over long specific ones (a real enumeration), regardless of correctness. **Rewrote `backend/src/pruner.py`** to score the entropy of the model's single next-token prediction instead of a generated draft's average log-probability — removes the length bias entirely, and is also faster (one forward pass vs. a 20-token generation loop). Documented the full reasoning and an explicit trade-off (narrower signal, first-token-only) in `docs/ARCHITECTURE.md` §2.
5. **Tightened the final-answer prompt a second time**, after observing a self-contradicting, cut-off answer live: the model stated the correct CTC figure, then unprompted tried to "double-check" by incorrectly adding the internship stipend to it, producing a second wrong figure, and ran out of the 150-token generation budget mid-sentence. Added explicit constraints: answer in one or two sentences, no unrequested calculations.
6. Logged all of the above in `docs/CHANGELOG.md` (two 2026-09-16 entries) and updated `docs/ARCHITECTURE.md` §2 and `docs/SETUP_AND_TESTING.md` accordingly.

**Committed this session** (see `git log` for exact hashes, pushed to the `teammate` remote — no `origin` is configured, only `https://github.com/Kailash-Murali/project-I.git`): the pending 2026-09-15 Phase 2 stretch-goal doc changes that were sitting uncommitted from the prior session, the demo-corpus files, both generator.py prompt tightenings, the pruner.py rewrite, and this handoff.

**Not yet done as of this writing:** the pruner.py fix (item 4) and the second prompt fix (item 5) had not yet been re-tested live by the user at the time docs were updated — confirm with them next session whether the benefits question now keeps the right chunk and whether answers stop cutting off, and note the outcome here or in a follow-up changelog entry if something still isn't right.

## What has NOT been done yet
- No evaluation set started — still blocks real threshold calibration (`docs/ARCHITECTURE.md` §3). This is the single biggest gap between the current interim demo and the project's actual documented methodology, and is explicitly the "next immediate task" per the Review 3 materials.
- Recent-news topic for the custom domain corpus — still not chosen.
- `frontend/` (Figma Make scaffold) — still not wired to the backend; Streamlit remains the real demo.
- **The redesigned 10-question, confusable-entity eval corpus** (`backend/eval_quantitative.py`, redesigned 2026-09-14) has still never been run on real hardware — `eval_results.md`/`.json` in the repo still reflect the older, simpler 6-question/6-chunk corpus. Don't present the 10-question version's cases (TechNova/BrightPeak confusables, the Kinaxis amendment memo) as having real results yet; they don't.
- `Review3_Presentation.pptx` does not exist — only the handoff prompt (`presentation/review3_prompt.md`) to build it in a separate session does.
- Phase 2 stretch goal (confidence-gated regeneration, `docs/ARCHITECTURE.md` §8) remains unimplemented and explicitly gated behind the eval set + frozen calibration above — don't start it before those exist.
- Neither generator.py prompt fix (items 3 and 5 above) nor the pruner.py rewrite (item 4) have been validated against a fresh full run of `eval_quantitative.py` — only spot-checked live during dry-run testing. Re-running the interim eval with the new pruner would produce different (hopefully better) distractor-use and confidence numbers than `eval_results.md` currently shows — worth doing before citing any *new* numbers anywhere, and worth noting explicitly that the current report's numbers reflect the pre-fix pruner.

## Natural next steps (offer, don't assume)
1. **How did Review 3 actually go?** Worth asking directly next session — panel feedback should get logged the same way the 2026-09-15 guide feedback was (a changelog entry + a scoped response), not left informal.
2. **Run the full evaluation set construction** (`docs/PROJECT_SPEC.md` §5) — biggest real blocker left, unblocks calibration (`docs/ARCHITECTURE.md` §3), which unblocks both the final baseline-vs-pruned comparison and the Phase 2 stretch goal.
3. **Run the redesigned 10-question confusable-entity eval** (`backend/eval_quantitative.py`) for real, now that the corpus redesign has sat uncommitted-in-spirit (committed as code, but never executed) since 2026-09-14.
4. **Decide whether to actually build `Review3_Presentation.pptx`** now that Review 3 has happened — either run `presentation/review3_prompt.md` against a fresh session as originally planned, or decide it's no longer needed if the review is over.

Ask which the user wants to do rather than picking for them.
