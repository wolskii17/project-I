# Setup & Testing

How to get a working environment from zero, and how to actually run/exercise the pipeline. Self-contained — no need to read the other docs first, though `docs/ARCHITECTURE.md` §4 has the full incident writeup behind the WSL2 requirement below if you want the "why."

**Keep this current.** Update it whenever a setup step, command, or default changes, and before every commit that touches `backend/` or the environment — same trigger as `docs/CHANGELOG.md` (see `CLAUDE.md` → Workflow).

---

## 1. Environment: WSL2 Ubuntu, not native Windows

Native Windows Python crashes (`0xC0000005` access violation) on the exact import combination this app needs (`faiss` + `torch` + `transformers` + `pandas`/`scikit-learn`, pulled in via `sklearn.decomposition.PCA`). Confirmed unfixable by version pinning — it's a DLL/ABI conflict between independently-built Windows wheels. Full incident notes: `docs/ARCHITECTURE.md` §4.1.

**Always develop and run inside WSL2 Ubuntu**, even though the project files live on the Windows drive.

- Project files: `C:\Varun\Projects\Final Year Project` on Windows, seen from WSL as `/mnt/c/Varun/Projects/Final Year Project`.
- Venv: `~/fyp-venvs/rag-project` — **inside WSL's native Linux filesystem, not under `/mnt/c/...`.** `python -m venv` is unreliable on the Windows-mount (`drvfs`) filesystem — a known WSL gotcha, not project-specific.
- GPU passthrough: works out of the box, no separate Linux NVIDIA driver needed. WSL uses the Windows host driver via passthrough. Verify with `nvidia-smi` from inside WSL.

## 2. First-time setup

From the **Ubuntu app** (WSL2 terminal), not PowerShell:

```bash
# once: uv, a Python and package manager (no sudo needed). Close and reopen the Ubuntu app afterwards.
curl -LsSf https://astral.sh/uv/install.sh | sh

# the environment, with Python 3.11, inside the Linux home folder
uv venv --python 3.11 ~/fyp-venvs/rag-project
source ~/fyp-venvs/rag-project/bin/activate

# the packages
cd "/mnt/c/Varun/Projects/Final Year Project/backend"
uv pip install -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cu121 --index-strategy unsafe-best-match
```

Notes:
- **The two extra options on the install line are required.** `requirements.txt` pins `torch==2.5.1+cu121`, the build for CUDA 12.1, which exists only on PyTorch's own package index and not on the default one. A plain `pip install -r requirements.txt`, which this section gave until 2026-10-13, stops with "no version of torch==2.5.1+cu121". `--extra-index-url` adds PyTorch's index; `--index-strategy unsafe-best-match` tells `uv` to look in both indexes for every package (by default it stops at the first index that has a package under that name, and PyTorch's index carries old copies of a few common ones). Checked on 2026-10-13 by a dry run in a fresh environment, which resolved all the packages; a complete fresh install was not repeated.
- **Python 3.11, not the system Python.** Ubuntu 26.04 ships Python 3.14, for which these PyTorch builds do not exist. `uv venv --python 3.11` downloads 3.11 by itself.
- `uv`-created environments do not contain `pip`. Install with `uv pip install ...` as above.
- With plain `pip` instead of `uv` the equivalent is `pip install -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cu121` (not tried).
- `backend/requirements.txt` is the actively-used dependency list (there is also a legacy `requirements.txt` at the repo root from the pre-code planning phase — ignore it, see `docs/ARCHITECTURE.md` §6).
- These pinned versions are known to work together on Linux: `torch==2.5.1+cu121`, `numpy==2.4.6`, `pyarrow==24.0.0`, `transformers==5.14.1`, `datasets==5.0.1`, `sentence-transformers==5.6.1`, `bitsandbytes==0.50.0`, `faiss-cpu==1.15.0`, `streamlit==1.61.1`. Install from the file; do not let a package manager pick fresh versions.

**Verify the install:**

```bash
python -c "import torch, faiss, transformers, sklearn, pandas; print('CUDA available:', torch.cuda.is_available())"
nvidia-smi
```

`CUDA available: True` and `nvidia-smi` showing the graphics card confirms GPU passthrough is working.

## 2a. Setting up a second machine from the repository (for Kailash)

Everything needed to go from nothing to the running demo on another laptop. Each step says where to type it.

**What you need**
- Windows 10 or 11 with an NVIDIA graphics card. The project has only been run on an RTX 3050 Ti with 4 GB of memory, where it uses about 3.8 GB. Without an NVIDIA card the code falls back to the CPU; that path exists in `backend/src/generator.py` but has not been tried with this pipeline, and would take minutes per answer.
- About 10 GB of free disk space, and an internet connection for the first run (the language model is about 3 GB and is downloaded once).
- **Two things that are not in the repository, from Varun:** `news_demo_files.zip` (the 44 paragraphs the demo runs on, 20 KB), and, only if you want to re-run the evaluation, the four article text files. `data/raw/` is deliberately left out of git because it holds the text of news articles.

**Steps**
1. **Get the code** (PowerShell, or Git Bash). New machine: `git clone https://github.com/Kailash-Murali/project-I.git`. Existing copy: `git checkout main` then `git pull`. Note the folder's path; below it is written `<project>`.
2. **Install WSL2 with Ubuntu** (PowerShell, as administrator): `wsl --install -d Ubuntu`, then restart Windows and open the **Ubuntu** app once to create a username. Native Windows Python must not be used for this project (§1).
3. **Check the graphics card is visible** (Ubuntu): `nvidia-smi`. It should list the card. If the command is missing, update the NVIDIA driver on Windows; nothing has to be installed inside Ubuntu.
4. **Create the Python environment and install the packages** (Ubuntu): the commands of §2 above, with your own path in the `cd` line. A Windows folder `C:\Users\Name\project-I` is `/mnt/c/Users/Name/project-I` inside Ubuntu, and paths with spaces need quotes. Then run the two verify commands of §2.
5. **Put the demo files in place** (Windows Explorer): unzip `news_demo_files.zip` so that the 44 files end up in `<project>\data\raw\news_demo_files\` (for example `chennai_metro_00.txt`). The four article files, if you have them, go directly in `<project>\data\raw\`.
6. **Install Node.js 22** on Windows (from nodejs.org), then build the page (PowerShell, in `<project>\frontend`): `npm install`, then `npm run build`. This is needed again whenever `frontend/src/` changes after a pull.
7. **Start the server** (Ubuntu):
   ```bash
   source ~/fyp-venvs/rag-project/bin/activate
   cd "/mnt/c/<project>/backend"
   python api.py
   ```
   The first start downloads the language model and the embedding model, so it can take several minutes. Later starts take about half a minute.
8. **Open the page:** `http://localhost:8000` in a browser on Windows. Wait for "Model ready" at the bottom left.
9. **Index the demo files.** A fresh copy has no index (`indexes/` is not in git), so the page says no documents are indexed. Click the page icon in the question box, select all 44 files in `data\raw\news_demo_files\` at once, and send. The bottom left should then say "44 chunks indexed". This is kept on disk and only needs doing once.
10. **Check it works.** With the mode switch on **Compare**, ask: "What size of economy did Vijay set as a target for Tamil Nadu?" Both sides should answer $1.5 trillion by 2036. The right-hand card should say "3 of 10 chunks · 244 words" and be Confident with a score near 0.9; the left-hand card should say "10 of 10 chunks · 710 words" and usually be Not confident. The first question is slower than the rest.

**After that**
- The questions for the demo, and what each should show, are in `docs/DEMO_QUESTIONS.md`.
- Starting it again on another day is steps 7 and 8 only.
- To stop the server, press Ctrl+C in the Ubuntu window. Only one program can use the graphics card's memory at a time, so stop the server before running any evaluation or rehearsal script.
- The command-line tool and the Streamlit app are described in §4. They share the index the page built.
- If something fails, see §6. The usual causes are running from PowerShell instead of Ubuntu, and a second program holding the graphics card.

## 3. Every new session

```bash
source ~/fyp-venvs/rag-project/bin/activate
cd "/mnt/c/Varun/Projects/Final Year Project/backend"
```

## 4. Running the pipeline

### Streamlit UI (the real demo)

```bash
streamlit run app.py
```

Opens `http://localhost:8501`. Shows retrieved chunks with KEPT/PRUNED status and IGP scores, the generated answer, and the entropy/consistency/combined-confidence gauge. Sidebar has sliders for `top_k`, `keep_k`, an IGP on/off toggle (baseline vs. treatment), and custom document indexing — either upload `.txt`/`.docx`/`.pdf` files directly, or paste raw text.

### React frontend (added 2026-10-12)

Two processes: the API in WSL2, the page on Windows. Node.js 22 is needed on Windows for the page (it is not installed inside WSL, and does not need to be).

```bash
# Terminal 1, Ubuntu (WSL2), venv active, in backend/
python api.py                  # http://localhost:8000, loads the model in the background (~30 s)
```
```powershell
# Terminal 2, Windows PowerShell, in frontend/
npm install                    # first time only
npm run dev                    # http://localhost:8443, forwards /api to port 8000
```

For a demo with one process instead of two, build the page once and let the API serve it:

```powershell
npm run build                  # in frontend/, writes frontend/dist (gitignored)
```
```bash
python api.py                  # now also serves the page at http://localhost:8000
```

Using it: type a question on the first screen. Attach `.txt` / `.pdf` / `.docx` files with the page icon to index them first; this **replaces** the knowledge base, exactly like the Streamlit uploader, and the 44 files in `data/raw/news_demo_files/` can be selected in one go. On the chat screen, the switch above the input picks **Compare** (baseline and pruned side by side, about 20 s), **IGP pruned** or **Baseline**, and the button to its right sets `top_k`, `keep_k` and the optional retry. "Evidence" under an answer opens the chunk list. Under a pruned answer, **"Retry with more evidence"** answers the same question again from the next `keep_k` chunks in information-gain order and keeps the new answer only if it scores higher; it can be pressed until every retrieved chunk has been tried, and the card lists each attempt. Chats are stored in the browser only.

`python api.py --no-warmup` skips loading the model until the first question; `--port 8001` changes the port (then start the page with the environment variable `API_URL=http://localhost:8001`). The API shares `indexes/faiss.index` with the CLI and the Streamlit app, so indexing in one changes what the others see after a restart.

### CLI (faster for iterating / scripting individual questions)

```bash
# Index the built-in sample corpus (auto-runs on first `ask` if no index exists)
python cli.py index --sample

# Index a custom document instead — .txt, .docx, and .pdf are all supported
# (backend/src/loaders.py extracts plain text from each before chunking)
python cli.py index --file path/to/doc.txt
python cli.py index --file path/to/doc.docx
python cli.py index --file path/to/doc.pdf

# Ask with IGP pruning (treatment)
python cli.py ask "What is Information Gain Pruning?"

# Baseline: no pruning
python cli.py ask "What is Information Gain Pruning?" --no-prune

# Tune retrieval/pruning
python cli.py ask "What is semantic entropy?" --top-k 8 --keep-k 2

# Tune confidence-flag knobs directly (defaults are the frozen calibrated values, see docs/ARCHITECTURE.md §3)
python cli.py ask "..." --entropy-scale 3.3 --confidence-threshold 0.85

# Confidence-gated regeneration: retries once with IGP's next-ranked chunks if flagged
# Not Confident. Requires IGP pruning to be on (ignored with --no-prune).
python cli.py ask "..." --regen

# Groundedness (NLI entailment) check -- opt-in third confidence component, off by
# default. Validated 2026-10-11 to catch confident fabrications entropy+consistency
# alone misses, but not yet calibrated for this combination (see docs/ARCHITECTURE.md §10).
python cli.py ask "..." --groundedness
```

CLI output: an evidence table (KEPT/PRUNED per chunk with IGP score), the generated answer, a confidence panel (entropy, consistency, combined score vs. threshold, flag -- plus a groundedness line when `--groundedness` is passed), and — when `--regen` is passed — a fourth panel reporting whether a retry was attempted and whether it was accepted.

## 4a. Running the real Review 3 demo corpus live

The Kinaxis-job-description-plus-distractors example behind the interim results in `eval_results.md` and the Review 3 report is not the built-in sample corpus — it has to be loaded explicitly. Two ways:

**Streamlit UI (recommended for a live panel demo):**
1. `streamlit run app.py`
2. In the sidebar, expand "Add custom documents"
3. Multi-select all 6 files in `backend/demo_corpus_files/` at once and click "Index uploaded files" (uploading them one at a time, or as a single combined file, will not produce clean chunks — see `docs/CHANGELOG.md` 2026-09-16)
4. Set `top_k` to 6 and `keep_k` to 3 in the sidebar (matches the recorded eval setup — retrieval returns everything, so only IGP pruning filters anything)
5. Ask one of the 6 questions below, toggle IGP pruning on/off, compare

**CLI fallback:**
```bash
python3 setup_demo_corpus.py   # one-time, indexes backend/demo_corpus.txt as 6 clean chunks
python3 cli.py ask "What is the full-time CTC salary for the Associate Cloud Engineer role at Kinaxis?" --top-k 6 --keep-k 3 --no-prune
python3 cli.py ask "What is the full-time CTC salary for the Associate Cloud Engineer role at Kinaxis?" --top-k 6 --keep-k 3
```

The 6 questions (exactly as used for the recorded results in `eval_results.md`):
1. What is the full-time CTC salary for the Associate Cloud Engineer role at Kinaxis?
2. What CGPA is required for conversion eligibility for this role?
3. List the benefits and perks offered for this role.
4. What technical skills or tools are required or preferred for this role?
5. What day off does Kinaxis give employees every month?
6. What is the capital of Australia? (out-of-corpus abstention test)

## 4b. Running the news-article evaluation

```bash
python eval_news_calibration.py            # ~1h45 on the 3050 Ti: 288 questions x baseline and pruned
python eval_news_calibration.py --analyze  # seconds: re-score the already-collected answers

# the original single-article run
python eval_news_calibration.py --articles chennai_metro --out eval_news --analyze
```

Each article `<key>` needs `data/raw/<key>.txt` (the article text, one paragraph per blank-line-separated block) and `data/eval/<key>_qa.json` (the questions). The four keys are `chennai_metro`, `breakfast_scheme`, `cricket_t20i` and `sitharaman_investment`. The text files are gitignored, so get them from a teammate; the source URLs are in each `_qa.json`. Collection writes `backend/<out>_raw.jsonl` and resumes from it if interrupted; delete that file to start over. It uses its own index folder (`indexes/<out>/`) and does not touch the demo index.

`data/eval/<out>_manual_labels.json` holds hand-assigned outcomes for one specific set of sampled answers. If you regenerate the raw file, those labels no longer describe the answers and must be redone (or the file removed, which falls back to the cruder automatic judge).

### Cross-checking the answer judgements

```bash
python label_review.py export   # writes data/eval/label_review.csv, one row per answer (576 rows)
# open the CSV in Excel, type a label in `reviewer_label` wherever you disagree with `current_label`, save as CSV
python label_review.py apply    # copies your corrections into data/eval/eval_news_multi_manual_labels.json
python eval_news_calibration.py --analyze && python eval_onset_confidence.py --analyze   # inside WSL
```

The allowed labels and their meanings are at the top of `backend/label_review.py`. The 220 unanswerable-question rows come first; those were judged by hand and are the ones that most need a second reader.

## 4b-1. The similarity control and the stage timings

```bash
python eval_news_sim3.py --check    # 1 min on the GPU: re-runs five saved baseline questions; all five must come back identical
python eval_news_sim3.py            # ~50 min: the 288 questions from the top 3 chunks by similarity, no pruning
python eval_news_sim3.py --analyze  # seconds, no GPU: three-way table -> eval_news_sim3_results.md

python eval_stage_timing.py         # ~12 min: seconds per stage and peak GPU memory on 24 questions
```

`eval_news_sim3.py` uses the index and the saved runs of the four-article evaluation (§4b) and needs the article texts in `data/raw/`. Its hand labels for the unanswerable questions are in `data/eval/eval_news_sim3_manual_labels.json`; like the others, they describe one specific set of sampled answers and must be redone if the raw file is regenerated.

## 4b-2. Follow-up confidence measures

```bash
python eval_onset_confidence.py            # ~10 min on the 3050 Ti: one forward pass per saved run, then analyse
python eval_onset_confidence.py --analyze  # seconds: analyse the saved measurements
```

Runs on top of the four-article results (needs `eval_news_multi_raw.jsonl`, `eval_news_multi_results.json` and the article texts in `data/raw/`). Writes `backend/eval_onset_results.md`. If the four-article run is regenerated, run this again without `--analyze`.

## 4b-3. Out-of-sample check on the synthetic set

```bash
python eval_synthetic_check.py            # ~20 min on the 3050 Ti: 50 questions x baseline and pruned
python eval_synthetic_check.py --analyze  # re-analyse the saved runs
```

Runs the pipeline's default confidence settings on the corpus and questions of `eval_calibration.py`, which played no part in choosing those settings. Writes `backend/eval_synthetic_check_results.md`.

## 4c. Demonstrating pruning live on the news articles

The demo is shown on the React page, on the same 44 paragraphs the 288-question evaluation used, so the recorded results stand behind whatever the live run shows.

### Before the panel arrives
1. In the Ubuntu app: `source ~/fyp-venvs/rag-project/bin/activate`, `cd "/mnt/c/Varun/Projects/Final Year Project/backend"`, `python api.py`. Open `http://localhost:8000` (the built page; if `frontend/dist` is missing, run `npm run build` in `frontend/` first).
2. Wait for "Model ready". The knowledge base line should say 44 chunks. If it does not, attach all 44 files in `data/raw/news_demo_files/` with the page icon (one file per paragraph, so each lands as one chunk).
3. Mode switch on **Compare**. Options: `top_k` 10, `keep_k` 3, **"Retry when not confident" off**. Restart `python api.py` if it was started before 2026-10-13: the "Retry with more evidence" button needs the new server.
4. Ask one throwaway question, so the first real one is not slowed by warm-up. A comparison then takes about 25 seconds (two runs of about 12 s).
5. Keep `backend/eval_news_multi_results.md` open in another tab as the fallback, and the laptop on mains power.

### The questions
The questions to ask, what each should show, how often it behaved that way in rehearsal, and which ones the user has confirmed on the page are kept in **`docs/DEMO_QUESTIONS.md`**. That file is the single list; update it there.

In short: section 1 of that file is asked in **Compare** mode and shows the score rising under pruning. Sections 2 and 3 are asked in **IGP pruned** mode and show the retry, by pressing "Retry with more evidence" under the answer. Section 5 lists what to avoid.

### Rehearsing again
To rehearse the retry questions again: `python demo_rehearsal.py --retry --candidates demo_candidates_retry.json --out demo_rehearsal_retry --rounds 3` (about 50 seconds per question and round).

To rehearse the comparison questions again, for example on the demo day's machine: `python demo_rehearsal.py --candidates demo_candidates_rise.json --out demo_rehearsal_rise --rounds 5` adds a round for the 53 score-rise candidates (about 20 minutes), and adding `--report` only rewrites the `.md` file from the saved runs. Without `--candidates` and `--out` the script uses the first list of 22.

The Streamlit app can show the same questions one condition at a time (`streamlit run app.py`, index the same 44 files from the sidebar, `top_k` 10, `keep_k` 3, toggle IGP pruning).

## 5. Testing status — read this before assuming there's a test suite

**There is still no automated `pytest`/`unittest` suite.** What "testing" currently means for this project:

- **Manual smoke testing via the CLI or Streamlit UI**, per the commands in §4 — the normal way to check a change didn't break the pipeline end-to-end.
- **No regression protection**: after editing `backend/src/*.py`, re-run at least one `ask` through both `--no-prune` and default (pruned) modes and eyeball the evidence table + confidence panel for sanity (scores in reasonable ranges, no crashes, KEPT/PRUNED assignment looks defensible for the question asked).
- **Confidence score changed 2026-10-12.** The entropy in the score is now the answer-start entropy (weight 0.7, scale 3.3, threshold 0.85), tuned on the four-article news set. The 0.16 / 0.82 values in the next bullet belong to the previous score and are no longer the defaults. See `docs/ARCHITECTURE.md` §3.
- **Last full manual test pass: 2026-10-12, on the RTX 3050 Ti.** (1) The live pipeline reproduced 48 saved evaluation runs exactly, answers and scores. (2) `cli.py ask` ran in default, `--no-prune`, `--regen` and `--groundedness` modes. (3) `app.py` loaded and ran a question under Streamlit's headless `AppTest` with no exceptions. Not covered: the app in a real browser, and uploading the demo files.
- **React frontend and API: tested 2026-10-12 on the RTX 3050 Ti, by driving the real page in headless Edge** (no test files are kept in the repo). Covered: a question from the first screen in Compare mode; uploading the 44 news files from the page and asking; a pruned-only run with the retry on; Rewrite and Delete on a question; a page reload keeping the chats; the page with the server stopped; and `api.py` serving the built page, including unknown `/api/` paths (404) and path-traversal attempts (refused). `npx tsc --noEmit` and `npm run build` pass. Not covered: other browsers, a phone-sized screen, two people using it at once.
- **A quick regression check after touching `backend/src/`:** `python eval_news_calibration.py --analyze` and `python eval_onset_confidence.py --analyze` must still run, and the first table of `eval_news_multi_results.md` must be unchanged (84 wrong at baseline, 72 pruned).
- **Real evaluation set + threshold calibration — done (2026-10-09/11).** A 50-query benchmark (30 in-corpus answerable across 5 entities, 20 out-of-corpus hallucination traps) plus ROC/Youden's J calibration now backs `entropy_scale=0.16` and `confidence_threshold=0.82` (`backend/eval_calibration.py`, `backend/IGP_RAG_Calibration.ipynb`). These were the calibrated defaults for the original score until 2026-10-12. `cli.py` and `app.py` now default to 3.3 and 0.85 (see the bullet above).
- **Manual retry button: tested 2026-10-13.** First against a copy of the server with the model replaced by stand-ins (the endpoint, its error cases, the kept / added / pruned marks), driving the built page in headless Edge through four presses. Then on the RTX 3050 Ti with the real model: one question in Compare mode, the button pressed until "All 10 retrieved chunks have been tried". `npx tsc --noEmit` and `npm run build` pass. Not covered: a press while another question is running in a second browser tab.
- **Regeneration retry checked on the React page, 2026-10-12, RTX 3050 Ti:** four questions in pruned mode with "Retry when not confident" ticked (options panel). One needed no retry, one retry was rejected and the first answer kept, two were accepted and the card showed 6 of 10 chunks with the three added ones marked.
- **Confidence-gated regeneration — implemented and validated on hardware (2026-10-11).** `--regen` (CLI) / the regeneration toggle (Streamlit) retries once, expanding the context with the next-ranked chunks IGP already scored but pruned out (no new retrieval or scoring pass). Only fires when IGP pruning is on and the answer is flagged Not Confident.
- **Known, pre-existing generation-quality limitation (not yet fixed): the generator is prompted with a raw string, not Qwen2.5-Instruct's chat template.** This is why it sometimes keeps elaborating past a natural answer (e.g. restating an enumerated list, or appending a plausible-looking but fabricated "visit our website" style sign-off) instead of cleanly stopping — the model's learned "stop here" behavior (`<|im_end|>`) is tied to the ChatML format it was fine-tuned on, and a plain `"Question: ...\nAnswer:"` string doesn't reliably trigger it. `max_new_tokens` and the answer-only no-repeat check in `generator.py` are partial mitigations, not the real fix (`tokenizer.apply_chat_template()`). That fix was attempted and rolled back on 2026-10-11 because it degraded IGP's chunk ranking (see `docs/CHANGELOG.md`).
- **Do not use `generate()`'s built-in `no_repeat_ngram_size` here.** It counts the prompt too, which stops the model copying names and numbers out of the retrieved context (found and fixed 2026-10-12).

If/when a real `pytest` suite or an evaluation harness gets built, this section is where the run command goes — replace this paragraph rather than appending around it once that exists.

## 6. Common gotchas

- **Wrong shell**: PowerShell/native Windows will not reliably run this app — see §1. If you see `0xC0000005` or a Python crash with no traceback on import, you're probably not in WSL2.
- **Venv under `/mnt/c/...`**: don't create the venv on the Windows-mounted path — creation can silently fail or half-succeed. Always `~/fyp-venvs/rag-project`.
- **No index yet**: `cli.py ask` auto-indexes the sample corpus on first run if no FAISS index is found; `app.py`'s sidebar has an explicit indexing control.
- **VRAM (4GB, RTX 3050 Ti)**: the generator loads Qwen2.5-1.5B-Instruct in native fp16 (`device_map="cuda"`) as of 2026-10-11 — **not** 4-bit `bitsandbytes` quantization anymore (see `docs/ARCHITECTURE.md` §7 for why). Confirmed working on the real 3050Ti, but peak VRAM observed at ~3800MB/4096MB on a small sample corpus — there's only ~300MB of headroom, so a larger corpus or longer generation could OOM. If you see a CUDA OOM, that's the first thing to suspect.
