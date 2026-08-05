# CLAUDE.md

Primary reference for this project. Read this fully before doing anything substantive; pull full detail from the linked docs as needed rather than guessing.

## Docs map (this is the source of truth for what's where)
- **`docs/PROJECT_SPEC.md`** — full detail on: the two base papers (exact citations/findings), the novelty argument vs. HAARAG/PruningRAG, the dataset plan, evaluation metrics, week-by-week timeline, role split, and "realistic expectations" talking points (temperature vs. hallucination, how much Claude should generate, expected error rate). Self-contained, does not depend on this file.
- **`docs/ARCHITECTURE.md`** — full detail on: the 5-stage pipeline, the exact IGP pruning scoring method (compute-adapted), the confidence-signal + threshold-calibration method, the full WSL2/environment story and why native Windows was abandoned, tech stack, repo layout. Self-contained.
- **`docs/CHANGELOG.md`** — dated log, newest entry first. Append after any major change (new module, environment change, dataset decision, experiment run) and commit.
- **`PROJECT_HANDOFF.md`** (repo root) — a disposable, user-maintained per-session context dump. It gets rewritten across sessions and is **not authoritative** — never link to it from the docs above, and don't treat it as a source of truth if it conflicts with `docs/`. If it contains something new (e.g. a changed decision), that should get folded into `docs/` and this file, not referenced in place.

## Project, in brief
**Uncertainty-Aware Evidence Pruning for Hallucination-Resistant RAG.** A RAG pipeline that (a) prunes retrieved evidence via Information Gain Pruning — generator-utility scoring, not similarity thresholds — and (b) flags likely-hallucinated answers via an internal confidence signal (token entropy + 2-sample consistency), no auto-regeneration. Core experiment: does IGP pruning reduce the flag rate of that confidence signal, as a controlled before/after comparison? Full detail: `docs/PROJECT_SPEC.md`.

- **Team:** 2-person final-year CSE project, near-zero prior ML background. **Deadline: Nov 2026.**
- **Hardware:** RTX 3050 Ti, 4GB VRAM — quantized 1–1.5B models only, no fine-tuning.
- **Budget:** ₹0 — free/local tools + Colab free T4 as overflow only.
- **Base papers:** Song et al. 2026 (arXiv:2601.17532, IGP) and van Dijk 2026 (arXiv:2605.05025, attention-divergence hallucination detection — implemented via a cheaper entropy+consistency proxy, not the full attention-hook method).
- **Novelty is already settled** against HAARAG and PruningRAG (see spec §4) — don't re-litigate without a genuinely new candidate paper.
- **Dev environment is WSL2 Ubuntu**, not native Windows (native Windows had an unresolvable DLL crash across faiss/torch/transformers/pandas/datasets — see architecture §4.1). Activate with `source ~/fyp-venvs/rag-project/bin/activate` from the Ubuntu app, project files at `/mnt/c/Varun/Projects/Final Year Project`.

## Non-negotiable behavior
- **Tutor, not sole author.** Explain concepts plainly; write code together, don't hand over finished black boxes. The student must be able to defend every design choice in their viva and debug independently on their own machine.
- Don't re-derive settled decisions (novelty claim, dataset sources — no college docs, already ruled out; base papers — don't substitute without telling the user) unless the user brings new information.

## Workflow
After any major change (new pipeline stage, experiment run, dependency/environment change, dataset decision): update the relevant doc(s) in `docs/`, add a `docs/CHANGELOG.md` entry, then commit.
