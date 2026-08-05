# Session Handoff

**If you are a new Claude instance picking this up: read `CLAUDE.md` at the repo root first.** It's the primary reference and links to `docs/PROJECT_SPEC.md` (what/why) and `docs/ARCHITECTURE.md` (how) for full detail. This file is *not* authoritative — it's a disposable per-session note that gets rewritten at the end of each session. If anything here conflicts with `docs/`, trust `docs/`.

This file's only job: tell the next session what happened last time and what to do next, without re-explaining anything already captured in `docs/`.

---

## State as of end of session, 2026-08-05

**Environment setup is complete and working.** Repo initialized, WSL2 Ubuntu dev environment set up (native Windows was abandoned after an unresolvable dependency crash — full story in `docs/ARCHITECTURE.md` §4.1 and `docs/CHANGELOG.md`). GPU passthrough confirmed. Full package set installed and confirmed working together. Two commits made: initial project setup, then a documentation restructure (see below).

**Documentation structure was just established this session:**
- `CLAUDE.md`, `docs/PROJECT_SPEC.md`, `docs/ARCHITECTURE.md`, `docs/CHANGELOG.md` were created and are now the persistent source of truth.
- This file (`PROJECT_HANDOFF.md`) was demoted from "full context dump" to "session handoff note" — everything of lasting value that used to live here has been moved into `docs/`. Don't recreate that duplication; if you learn something worth keeping permanently, put it in the right `docs/` file (or `CLAUDE.md` if it's a top-level fact), not here.

**What has NOT been done yet:**
- No pipeline code written (chunking/embedding/retrieval/pruning/generation stages are all unbuilt).
- No evaluation set started.
- **Recent-news topic for the custom domain corpus is not yet chosen** — this is the most concrete unblocked next step if the user wants to make progress on the dataset track in parallel with pipeline code.

## Natural next steps (offer, don't assume)
1. User runs the two tutorial scripts themselves inside WSL (`source ~/fyp-venvs/rag-project/bin/activate` from the Ubuntu app, `cd "/mnt/c/Varun/Projects/Final Year Project"`), reports back if anything breaks.
2. Pick the recent-news event/topic for the custom domain corpus (see `docs/PROJECT_SPEC.md` §5 for the selection criteria — needs to postdate the base model's training cutoff).
3. Start building the baseline RAG pipeline (chunking → embedding → indexing → retrieval → generation, no pruning/confidence yet) per the Week 3–4 milestone in `docs/PROJECT_SPEC.md` §8.

Ask which the user wants to do rather than picking for them.
