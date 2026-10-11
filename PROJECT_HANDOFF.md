# Session Handoff

**If you are a new Claude instance picking this up: read `CLAUDE.md` at the repo root first.** It's the primary reference and links to `docs/PROJECT_SPEC.md` (what/why), `docs/ARCHITECTURE.md` (how, including current implementation status in §7, the regen loop in §8, the k-sweep in §9, and the groundedness check in §10), and `docs/LITERATURE_REVIEW.md` (full 17-paper review) for full detail. This file is *not* authoritative — it's a disposable per-session note rewritten at the end of each session. If anything here conflicts with `docs/`, trust `docs/`.

This file's only job: tell the next session what happened last time and what to do next, without re-explaining anything already captured in `docs/`.

---

## State as of end of session, 2026-10-11

**This was a long session**: validated and fixed a large teammate push, then chased a real finding through two further investigations. Everything below is committed to `main` unless stated otherwise.

### Part 1 — validated the teammate's push (merged to `main`)
The teammate (`Kailash-Murali/project-I`) had pushed real progress: a 50-query eval set + ROC/Youden's J calibration (the single biggest blocker from the prior session — now closed, `entropy_scale=0.16`/`confidence_threshold=0.82`), an empirical k-sweep (`k_retrieve=10`, `k_keep=3`), a confidence-gated regeneration loop (Phase 2 stretch goal), and a switch to native fp16 generation for speed. Reviewed it on a `teammate-integration` branch before merging, and found/fixed four real bugs surfaced by testing it on the actual RTX 3050 Ti:
1. **NaN IGP scores** — fp16 underflow in `pruner.py`'s entropy calc meant IGP was silently not pruning anything. Fixed (compute in float32), re-validated.
2. **Regen loop didn't match the documented design** — it re-retrieved and re-scored a wider pool instead of reusing the already-computed IGP ranking. Fixed, added `--regen` to the CLI (had no way to exercise it before), re-validated.
3. **Enumeration answers cut off mid-word** — `max_new_tokens` had been silently lowered 150→60. Restored to 150.
4. **Model then repeated itself verbatim** once there was budget to loop in. Added `no_repeat_ngram_size=3`.

Also reverted a repo reorg from the same push (`CLAUDE.md`/`PROJECT_HANDOFF.md`/`presentation/` had been moved under a new `reference/` dir — moved back to root, pure path restore).

### Part 2 — chat-template attempt, rolled back
While smoke-testing Part 1, found a deeper cause behind residual rambling/fabrication: the generator prompts Qwen2.5-Instruct with a plain string, not its ChatML template, so it doesn't reliably predict its own end-of-turn token. **Attempted the fix** (`tokenizer.apply_chat_template()` in both `generator.py` and `pruner.py`) on a `chat-template-fix` branch. It genuinely fixed the stopping behavior — but real-hardware testing showed it **compressed IGP's entropy signal and measurably degraded chunk-ranking quality** (on the out-of-corpus "capital of Australia" question, 2 of 3 kept chunks became distractors, where the original prompt format keeps all 3 real chunks cleanly). **Rolled back** — not worth trading a working core novelty signal for partial relief from a cosmetic issue. The branch still exists (abandoned, not deleted) if anyone wants to look at it later. The rambling/fabrication tendency is left as a documented, known limitation.

### Part 3 — recalibration investigation → groundedness check revived (merged to `main`)
Asked, as a direct follow-up: was the original calibration (Part 1) even valid, given the teammate never touched `pruner.py` and the nan bug was live during their run? **Re-ran `eval_calibration.py` on the fixed pipeline.** Result was dramatically worse (ROC AUC 0.3958, worse than random) — but digging into *why* surfaced the real finding: splitting the 20 "hallucination trap" questions by what the model actually did showed **75% were correct abstentions** (good behavior, mislabeled as "should be low confidence") and only **~4 were genuine fabrications** (an invented stock ticker, an invented sick-day count, etc.) — and those 4 fabrications scored the *highest* confidence of any group in the whole 50-question set. The entropy+consistency signal can't tell "confidently correct" from "confidently invented" apart; if anything it mildly favors the invention. **Did not adopt the new degenerate threshold** — reverted `eval_calibration_results.*` to the original values, code defaults unchanged (0.16/0.82).

**Real fix for this:** revived `backend/src/groundedness.py` (an NLI entailment check, built in September, abandoned then for an unrelated reason that doesn't apply to this project's synthetic-entity corpus). Wired in as an opt-in third confidence component (`use_groundedness=False` by default, `--groundedness` on the CLI), combined via weakest-link (`min()`) rather than averaging. **Validated on hardware**: the known fabrication cases crashed from 0.6-0.7 down to 0.02-0.11 with groundedness on; an isolated, deterministic test (bypassing generation sampling noise) showed correct claims scoring 0.217-0.220 vs. fabricated claims scoring 0.003-0.007 — clean ~30-70x separation. Merged to `main` since it's additive and off-by-default (zero risk to existing behavior).

**Two unrelated generation-quality issues found while testing this, deliberately not chased:** (a) the model failed to extract a known-correct, correctly-kept answer 6/6 times on the harder confusable-entity calibration corpus (hedged, then fabricated via fake arithmetic); (b) on the simpler demo corpus, some answers begin with a garbled false-start before any real content. Both are pre-existing small-model sampling behavior, not introduced by anything this session changed — documented as known limitations in `docs/ARCHITECTURE.md` §10.

### Backup branches that exist right now
- `pre-groundedness-backup` — points to the exact commit before the groundedness check was added, in case it needs to be rolled back later.
- `chat-template-fix` — the abandoned chat-template attempt, kept for reference.
- `groundedness-check` — the original September branch the revived module came from, now superseded (its other commits, around report-generation and prompt tightening, are already independently present on `main` via other means).

## What has NOT been done yet
- **Groundedness check has no calibration of its own.** `confidence_threshold=0.82` was calibrated for the two-component (entropy+consistency) average, not the three-component weakest-link combination `use_groundedness=True` produces. Treat `--groundedness` as a validated diagnostic, not a calibrated default, until a fresh calibration run is done with it enabled.
- **The redesigned 10-question confusable-entity eval corpus** (`backend/eval_quantitative.py`, redesigned back on 2026-09-14) — still never run against the current (fp16, fixed-pruner) pipeline. Separate from the 50-query calibration benchmark used this session.
- **The two generation-quality issues from Part 3** (CTC extraction failure on the hard corpus, garbled false-starts on the easy one) — documented, not investigated further.
- Final IEEE Access paper draft polish (`report/IEEE_Access_Paper_Draft.tex`, added by the teammate's push) — exists as a draft, not reviewed this session.
- `frontend/` (Figma Make scaffold) — still not wired to the backend; Streamlit remains the real demo.
- Whether to build `Review3_Presentation.pptx` — still open from prior sessions.

## Natural next steps (offer, don't assume)
1. **Decide whether to calibrate and ship `--groundedness` as a default**, or leave it as an opt-in diagnostic for now.
2. **Investigate the two generation-quality findings from Part 3** if they seem worth chasing, or decide they're acceptable documented limitations for the report.
3. **Run the redesigned 10-question confusable-entity eval** for real against the current pipeline.
4. **Push `main` to the `teammate` remote** if the user wants the teammate to see the validated/fixed state (not done automatically — ask first, pushing is a shared-state action).

Ask which the user wants to do rather than picking for them.
