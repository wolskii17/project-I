# Session Handoff

**If you are a new Claude instance picking this up: read `CLAUDE.md` at the repo root first.** It's the primary reference and links to `docs/PROJECT_SPEC.md` (what/why), `docs/ARCHITECTURE.md` (how, including current implementation status in §7), and `docs/LITERATURE_REVIEW.md` (full 17-paper review) for full detail. This file is *not* authoritative — it's a disposable per-session note rewritten at the end of each session. If anything here conflicts with `docs/`, trust `docs/`.

This file's only job: tell the next session what happened last time and what to do next, without re-explaining anything already captured in `docs/`.

---

## State as of end of session, 2026-09-13

**This session's big event: the second teammate's independent codebase surfaced and got merged in.** He'd been building against a separate GitHub repo (`Kailash-Murali/project-I`) without this session's prior knowledge. The project went from "docs only, no pipeline code" to "a working, GPU-tested, end-to-end RAG pipeline" in one session. Concrete history:

1. **Merged** `Kailash-Murali/project-I` into this repo (`git merge --allow-unrelated-histories`, one `.gitignore` conflict resolved by unioning both rule sets). New `backend/`, `frontend/`, `indexes/` top-level directories now exist. `backend/` is the real, actively-developed codebase going forward — see `docs/ARCHITECTURE.md` §6–7.
2. **Reviewed the merged code for correctness** against `docs/ARCHITECTURE.md`. Chunking/embedding/retrieval matched the docs correctly. Found and fixed a real bug: `backend/src/pruner.py`'s Information Gain Pruning scorer was computing teacher-forced *prompt perplexity* instead of *generated-answer confidence* — it didn't test what IGP is supposed to test. Rewrote it to greedily generate a short draft answer with/without each chunk and score the generated tokens' log-probability, matching the documented algorithm exactly. **Committed** (`32a8e42`).
3. **Flagged, not yet resolved:** `backend/README.md` described a native-Windows dev workflow; this team already has a documented, unfixable native-Windows DLL crash for the exact package combination this app imports (`docs/ARCHITECTURE.md` §4.1). Added a warning to `backend/README.md` pointing there. **Unconfirmed whether the second teammate has actually migrated to WSL2 or even seen this warning yet** — worth checking with him directly, not just assuming the committed warning was read.
4. **User then actually ran the fixed pipeline for real** (in WSL2, on the RTX 3050 Ti, with the real Qwen2.5-1.5B-Instruct model) and reported results back across a few manual test questions:
   - The IGP fix correctly identified and pruned a genuinely irrelevant chunk in one test.
   - The model correctly abstained (didn't hallucinate a fabricated number) on two out-of-corpus questions — good sign for the base model, but it means **none of the manual tests so far have produced an actual wrong answer**, so the confidence signal's core job (flagging bad answers) remains empirically unverified. This needs the real evaluation set + calibration to actually test, not more manual prompting.
5. **Found and fixed a second real bug** while investigating why moving one UI slider broke everything: the confidence flag was computed as `(entropy > entropy_threshold) OR (consistency < consistency_threshold)` — two independently-ORed raw thresholds — while a separate, unused `combined_score` was displayed but never actually used for the flag decision. This didn't match `docs/ARCHITECTURE.md` §3's documented single-threshold design (`flagged ⇔ combined_confidence < threshold`). **Refactored** `generate_with_confidence()`, `Pipeline.run()`, `cli.py`, and `app.py` to use one `confidence_threshold` compared against the one combined score; `entropy_scale` now exists purely as a normalization parameter inside the formula, not a second flagging trigger. CLI gained `--entropy-scale` and `--confidence-threshold` flags for direct testing.
6. **Changed `entropy_scale` default from 2.0 to 0.3** — the user's own three real test runs showed Qwen2.5-1.5B's actual entropy sits around 0.07–0.14, far below the old default of 2.0, which meant the entropy component of the confidence score was pinned near 1.0 for every answer regardless of quality (contributing nothing). 0.3 sits near the real observed range so it can actually vary.
7. **Deleted** `backend/test_pruner_smoke.py` (a smoke-test script written earlier this session, superseded once the real end-to-end test on real hardware succeeded) — it was never committed, so no git action was needed.

**Uncommitted as of this writing** (check `git status` to confirm still current): the confidence-threshold refactor and the `entropy_scale` default change (items 5–6 above) — touches `backend/app.py`, `backend/cli.py`, `backend/src/generator.py`, `backend/src/pipeline.py`. **Not yet logged in `docs/CHANGELOG.md` either.** The user asked for the `entropy_scale` change and this handoff in the same breath and hadn't yet said whether to commit/log it — that's the first thing to resolve.

## What has NOT been done yet
- No evaluation set started — still blocks real threshold calibration (`docs/ARCHITECTURE.md` §3).
- Recent-news topic for the custom domain corpus — still not chosen.
- `frontend/` (Figma Make scaffold) — still not wired to the backend; Streamlit remains the real demo.
- The second teammate has not been walked through the pruner fix, the threshold refactor, or the WSL2 warning by anyone — all of this exists only in this local repo's git history, not pushed anywhere he can see it yet (no push access from this session).

## Natural next steps (offer, don't assume)
1. **Commit the pending confidence-threshold refactor** and log both it and the `entropy_scale` change in `docs/CHANGELOG.md` — straightforward, just needs the go-ahead.
2. **Decide how to get all of this back to the second teammate** — push this merged `main` somewhere he can pull, or hand him a patch/PR. He doesn't know about the merge, the pruner fix, or the threshold refactor yet.
3. **Run the "force a hallucination" test** that was proposed but not yet executed — a question specific enough to tempt the model into a confident wrong guess (not an obvious refusal case), to get the first real evidence of whether the confidence signal catches an actual bad answer. All three manual tests so far were answered correctly/appropriately, so this remains untested.
4. Pick the recent-news topic and/or start real evaluation-set construction (`docs/PROJECT_SPEC.md` §5) — this unblocks the calibration work in `docs/ARCHITECTURE.md` §3, which is the biggest remaining gap between the current demo and the project's actual documented methodology.

Ask which the user wants to do rather than picking for them.
