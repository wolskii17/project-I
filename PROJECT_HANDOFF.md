# Session Handoff

**If you are a new Claude instance picking this up: read `CLAUDE.md` at the repo root first.** It's the primary reference and links to `docs/PROJECT_SPEC.md` (what/why), `docs/ARCHITECTURE.md` (how, including current implementation status in §7, the regen loop in §8, and the k-sweep in §9), and `docs/LITERATURE_REVIEW.md` (full 17-paper review) for full detail. This file is *not* authoritative — it's a disposable per-session note rewritten at the end of each session. If anything here conflicts with `docs/`, trust `docs/`.

This file's only job: tell the next session what happened last time and what to do next, without re-explaining anything already captured in `docs/`.

---

## State as of end of session, 2026-10-11

**This session reviewed and validated a large new push from the second teammate** (`Kailash-Murali/project-I`, commits merged via the `teammate` remote), which closed the single biggest gap from the previous session (no eval set / no calibration), then found and fixed four real bugs surfaced while validating it on the actual RTX 3050 Ti hardware.

1. **Reviewed the teammate's push before merging.** It included: a real 50-query eval set + ROC/Youden's J threshold calibration (froze `entropy_scale=0.16`, `confidence_threshold=0.82` — the project's biggest open blocker, now closed), an empirical k-sweep (settled `k_retrieve=10`, `k_keep=3`), a confidence-gated regeneration loop (Phase 2 stretch goal, now implemented), and a switch from 4-bit `bitsandbytes` quantization to native fp16 generation for speed. Also reorganized the repo (moved `CLAUDE.md`/`PROJECT_HANDOFF.md`/`presentation/` under a new `reference/` dir).
2. **Did the work on a `teammate-integration` branch, not directly on `main`**, specifically so there was always a safe rollback point while validating.
3. **Reverted the repo reorg** — moved `CLAUDE.md`, `PROJECT_HANDOFF.md`, `TEAMMATE_HANDOFF_PROMPT.md`, and `presentation/` back to their original root-level locations. Pure path restore, no content changes; the reorg conflicted with `CLAUDE.md`'s own docs map.
4. **Found and fixed four real bugs during hardware validation**, in order discovered:
   - **NaN IGP scores.** The fp16 switch exposed a latent bug in `pruner.py`'s entropy calculation: `1e-12` underflows to exactly 0 in fp16, so `log(0 + 1e-12)` still hit `log(0) = -inf`, and `0 * -inf = nan` poisoned every chunk's score. IGP was silently not pruning anything (nan-sorted list = retrieval order). Fixed by computing softmax/log in float32.
   - **Regen loop didn't match the documented mechanism.** The merged version re-retrieved `top_k*2` chunks and re-ran full IGP pruning on retry; `docs/ARCHITECTURE.md` §8 specifies reusing the already-computed ranking (pull the next-ranked previously-pruned chunks, no new retrieval/scoring pass) — important for the HAARAG-differentiation argument. Fixed to match, added `--regen` to the CLI (previously had no way to exercise it at all), fixed stale status messages in `app.py`.
   - **Enumeration answers cut off mid-word.** The fp16 push had also lowered `max_new_tokens` from 150 to 60 without noticing 150 was itself a previously-tuned value (2026-09-16). Restored to 150.
   - **Model then repeated itself verbatim** once there was enough token budget to loop within (not a regression — a pre-existing small-model sampling tendency, just newly visible). Added `no_repeat_ngram_size=3`.
5. **Smoke-tested all of the above end-to-end** on the real 3050Ti (demo corpus, baseline vs. treatment, the exact question that caused the original 2026-09-16 pruning bug, an out-of-corpus hallucination case). Confirmed clean. One nice finding for the report: the recalibrated threshold (0.82) now correctly flags a "capital of Australia" hallucination that the old placeholder threshold (0.5) missed in the 2026-09-13 interim run.
6. **Found, but deliberately deferred, a deeper root cause:** even after the token-budget fixes, the generator still occasionally rambled or fabricated plausible-but-ungrounded content (e.g. a fake "visit our website" link). Root cause: `generator.py` prompts the model with a plain string, not Qwen2.5-Instruct's ChatML chat template, so it doesn't reliably predict its own trained stop token. The real fix is `tokenizer.apply_chat_template()`. **Deferred to a separate branch** rather than fixed immediately, because it would likely shift the model's actual entropy/consistency behavior enough to invalidate the calibration just completed in step 1 — too risky to bundle with today's otherwise-validated fixes.
7. **Merged `teammate-integration` into `main`** after the full smoke pass, as the safe rollback point. Then branched off `main` to attempt the chat-template fix.

**All of the above is committed.** See `git log` on `main` for exact hashes (commits from today's session fixing the nan/regen/truncation/repetition bugs, plus doc updates to `docs/ARCHITECTURE.md`, `docs/PROJECT_SPEC.md`, `docs/SETUP_AND_TESTING.md`, `docs/CHANGELOG.md`).

## What has NOT been done yet
- **The chat-template fix itself** — identified and explained to the user, not yet attempted. Live on a branch off `main` (check `git branch` for the exact name if picking this up later) specifically so it's safe to abandon if it goes badly.
- **If the chat-template fix is attempted:** re-run `backend/eval_calibration.py` afterward — changing the prompt format will likely shift the model's entropy/consistency numbers enough that the frozen `entropy_scale=0.16`/`confidence_threshold=0.82` may no longer be the right calibrated values. Don't report new numbers under the old calibration if the prompt format changed.
- **The redesigned 10-question confusable-entity eval corpus** (`backend/eval_quantitative.py`, redesigned 2026-09-14) — still not confirmed run against the current (fp16, fixed-pruner) pipeline. The 50-query calibration benchmark from this session's merge is separate from this and does not supersede it.
- Final IEEE Access paper draft polish (`report/IEEE_Access_Paper_Draft.tex`, added in this session's merge) — exists as a draft, not reviewed in this session.
- `frontend/` (Figma Make scaffold) — still not wired to the backend; Streamlit remains the real demo.
- Whether to build `Review3_Presentation.pptx` — still open from prior sessions, not addressed this session.

## Natural next steps (offer, don't assume)
1. **Attempt the chat-template fix** (or decide it's not worth the recalibration risk right now, this close to using the calibrated numbers in a report).
2. **If the chat-template fix lands**, re-run calibration and the k-sweep, since both were calibrated against the old raw-prompt generation behavior.
3. **Run the redesigned 10-question confusable-entity eval** for real against the current pipeline — still pending since 2026-09-14.
4. **Push `main` to the `teammate` remote** if the user wants the teammate to see the validated/fixed state (not done automatically this session — ask first, since pushing is a shared-state action).

Ask which the user wants to do rather than picking for them.
