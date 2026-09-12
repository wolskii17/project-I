# Session Handoff

**If you are a new Claude instance picking this up: read `CLAUDE.md` at the repo root first.** It's the primary reference and links to `docs/PROJECT_SPEC.md` (what/why), `docs/ARCHITECTURE.md` (how), and `docs/LITERATURE_REVIEW.md` (full 17-paper review) for full detail. This file is *not* authoritative — it's a disposable per-session note rewritten at the end of each session. If anything here conflicts with `docs/`, trust `docs/`.

This file's only job: tell the next session what happened last time and what to do next, without re-explaining anything already captured in `docs/`.

---

## State as of end of session, 2026-08-19

**This session was almost entirely Review 2 prep, not pipeline code.** No pipeline code was written. The concrete outputs:

1. **Literature review completed** — 17 papers (Review 2 required a minimum of 15), now canonical in the new `docs/LITERATURE_REVIEW.md`. `docs/PROJECT_SPEC.md` §3–4 was trimmed to point there instead of duplicating the list.
2. **Review 2 presentation materials** — in `presentation/`:
   - `IGP-RAG_Field_Notes.pdf` and `Review2_Presentation.pptx` were generated locally (headless-Chrome PDF render + `python-pptx` deck). **The user was not satisfied with their visual quality** — treat these as superseded, not final.
   - `presentation/prompt.md` — a self-contained handoff prompt written for a *separate* Claude Desktop session (assumes zero codebase access) to regenerate a proper book-style PDF (cover page, hyperlinked TOC with page numbers, matching a reference-style example the user supplied) and a better-designed PPTX. **This is the actual intended path to the final versions of both deliverables.** If the user reports back with output from that session, this repo's docs don't need updating unless it surfaces a factual correction — those files aren't part of the `docs/` source-of-truth system.
3. **`TEAMMATE_HANDOFF_PROMPT.md`** (repo root) — a separate onboarding prompt for the second teammate's own fresh Claude session. Different from `presentation/prompt.md` — this one is general project context + tutor-mode instructions, not deliverable-generation instructions.
4. **Doc housekeeping** — `docs/LITERATURE_REVIEW.md` created; `docs/PROJECT_SPEC.md`, `docs/ARCHITECTURE.md`, `CLAUDE.md`, `docs/CHANGELOG.md` all updated to reference the new file and the new `presentation/` folder. See the 2026-08-19 changelog entry for full detail.

**Uncommitted changes sitting in the working tree** (as of this writing — check `git status` before assuming this is still current):
- `CLAUDE.md` — team-background line edited (dropped "near-zero prior ML background" phrasing).
- `src/tutorial_01_embeddings_faiss.py`, `src/tutorial_02_quantized_generation.py` — deleted. **Not independently confirmed whether these were actually run to completion first** — ask the user before assuming Week 1–2 tutorial work is done.
- All the new/modified doc files from this session, plus `presentation/` and `TEAMMATE_HANDOFF_PROMPT.md` (untracked).
- Nothing was committed this session — the user hasn't asked for a commit yet.

**What has NOT been done yet (unchanged from before this session):**
- No pipeline code written (chunking/embedding/retrieval/pruning/generation stages are all unbuilt).
- No evaluation set started.
- **Recent-news topic for the custom domain corpus is still not chosen** — this remains the most concrete unblocked next step if the user wants dataset-track progress in parallel with pipeline code.

## Natural next steps (offer, don't assume)
1. **Ask whether Review 2 already happened** and how it went — this session's work was explicitly prep for it; the outcome (panel feedback, any scope changes) should get folded into `docs/` if there's anything new.
2. Ask whether to **commit** the pending doc changes (and decide what to do about the deleted tutorial scripts / edited `CLAUDE.md` line) — nothing has been committed yet.
3. Pick the recent-news event/topic for the custom domain corpus (`docs/PROJECT_SPEC.md` §5 has the selection criteria).
4. Start building the baseline RAG pipeline (chunking → embedding → indexing → retrieval → generation, no pruning/confidence yet) per the Week 3–4 milestone in `docs/PROJECT_SPEC.md` §8 — this is the first actual pipeline code the project needs, and hasn't been started at all yet despite being scheduled for weeks ago.

Ask which the user wants to do rather than picking for them.
