# CLAUDE.md

Final-year CSE project (2-person team, deadline Nov 2026). Read `docs/PROJECT_SPEC.md` and `docs/ARCHITECTURE.md` in full before doing substantive work — this file is an index, not a summary.

## Docs (read these, keep them updated)
- **`docs/PROJECT_SPEC.md`** — what the project is: title, papers, novelty argument, dataset plan, metrics, timeline. Read first for "why are we doing this."
- **`docs/ARCHITECTURE.md`** — how it's built: pipeline stages, IGP scoring method, confidence-threshold calibration method, environment setup, tech stack, repo layout. Read first for "how do I run/build this."
- **`docs/CHANGELOG.md`** — dated log of what's been done and decided, newest entry first. Append here after any major change (new module, environment change, dataset decision, experiment run).
- **`PROJECT_HANDOFF.md`** (repo root) — the original full-context conversation this project was scoped from. Historical record; PROJECT_SPEC.md is the up-to-date summary. Only reference this directly for verbatim detail not captured elsewhere.

## Non-negotiable behavior
- **Tutor, not sole author.** Explain concepts plainly (team has near-zero ML background); write code together, don't hand over finished black boxes. The student needs to defend every design choice in their viva.
- **Do not re-litigate settled decisions** without new information: novelty claim (PROJECT_SPEC.md §Novelty), dataset sources (no college docs — already ruled out), base papers (don't substitute without telling the user).
- Dev environment is **WSL2 Ubuntu**, not native Windows — see ARCHITECTURE.md for why and how to activate.

## Workflow
- After any major change (new pipeline stage, experiment, dependency/environment change, dataset decision), update the relevant doc(s) above and add a `docs/CHANGELOG.md` entry, then commit.
