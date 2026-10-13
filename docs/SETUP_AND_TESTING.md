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
cd "/mnt/c/Varun/Projects/Final Year Project/backend"
python3 -m venv ~/fyp-venvs/rag-project
source ~/fyp-venvs/rag-project/bin/activate
pip install -r requirements.txt
```

Notes:
- If you have `uv` installed, prefer it for speed: `uv pip install -r requirements.txt` (with the venv activated). `uv`-created venvs don't bundle `pip`, so if the venv was created with `uv venv`, install packages via `uv pip install --python ~/fyp-venvs/rag-project/bin/python <packages>` instead of activating + plain `pip`.
- `backend/requirements.txt` is the actively-used dependency list (there is also a legacy `requirements.txt` at the repo root from the pre-code planning phase — ignore it, see `docs/ARCHITECTURE.md` §6).
- PyTorch: the default `pip install torch` should pick up a CUDA-enabled build via the WSL CUDA passthrough. If it doesn't, or you need a specific CUDA version, install explicitly first: `pip install torch --index-url https://download.pytorch.org/whl/cu121`, then install the rest of `requirements.txt`.
- Known-good pinned versions (from the original WSL install, all confirmed compatible together on Linux): `torch==2.5.1+cu121`, `numpy==2.4.6`, `pyarrow==24.0.0`, `transformers==5.14.1`, `datasets==5.0.1`, `sentence-transformers==5.6.1`, `bitsandbytes==0.50.0`, `faiss-cpu==1.15.0`, `streamlit==1.61.1`. If a fresh resolve gives you trouble, pin to these rather than re-resolving from scratch.

**Verify the install:**

```bash
python -c "import torch, faiss, transformers, sklearn, pandas; print('CUDA available:', torch.cuda.is_available())"
nvidia-smi
```

`CUDA available: True` and `nvidia-smi` showing the RTX 3050 Ti (4GB) confirms GPU passthrough is working.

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

### The questions, in order
Chosen on 2026-10-13 for three things together: the confidence score is higher under pruning on every run, the pruned answer is at least as good as the baseline's, and the pruned answer finishes on its own instead of being cut off at the 150-token limit. How they were found:
- **The score.** 70% of it is the entropy reading, which is one forward pass with no sampling, so it is the same on every run and was already saved for all 288 questions. It rises under pruning on 174 of them, and by 0.03 or more (enough to outweigh the run-to-run movement of the consistency part) on 89.
- **The answers.** Of those 89, 55 are answerable. The 50 whose answer paragraph survives pruning were run live without a seed in both conditions with `backend/demo_rehearsal.py` (6 in a first rehearsal, 44 in a second), together with 9 of the 34 unanswerable ones, leaving out those where the saved pruned answer itself invented something. Every answer was read. Every answer is in `backend/demo_rehearsal_rise.md` and `backend/demo_rehearsal.md`.
- **Whether an answer finishes.** Every rehearsed answer was counted in tokens. One that reaches the limit was cut off; one that stops earlier ended by itself. Over the 75 rehearsed questions, 70% of baseline answers and 75% of pruned answers finish.

Counts are over all answers read for that question, live and saved. Scores are over all runs.

| # | Question | Baseline (10 chunks) | IGP pruned (3 chunks) | Score |
|---|---|---|---|---|
| 1 | What size of economy did Vijay set as a target for Tamil Nadu? | Correct 9 of 9, but 5 of them run on after the answer until cut off, some inventing arithmetic about the state's GDP. 710 words. | Correct 9 of 9. One sentence in 7 of 9, cut off in 1. 244 words. | 0.82 to 0.85, Not confident on 5 of 5 runs → 0.89 to 0.93, Confident on 5 of 5. |
| 2 | Which micronutrient deficiencies has research associated with poor dietary diversity? | Correct 7 of 7. The 6 counted all finish, at about 100 tokens. 605 words. | Correct 7 of 7. The 6 counted all finish and are shorter, often two sentences. 136 words. | 0.76 to 0.78, Not confident on 4 of 4 → 0.85 to 0.88, Confident on 4 of 4. The baseline cannot reach the threshold on this question (its highest possible score is 0.80). |
| 3 | How many schools did the first phase of the Chief Minister's Breakfast Scheme cover? | Correct, but 2 of 7 open with "To determine ... I'll follow these steps" instead of the answer. 697 words. | Correct 7 of 7, usually in two sentences. The 6 counted all finish. 212 words. | 0.85 to 0.87 → 0.94 to 0.95. Both Confident; the point here is the answer and the size of the rise. |
| 4 | On which day of the week did Modi and Vijay take the first run on the new Chennai Metro stretch? | Correct 7 of 9; one refusal and one wrong answer. 679 words. | Correct 9 of 9 ("Sunday"). The 8 counted all finish. 220 words. | 0.82 to 0.88, Confident on 2 of 5 → 0.92 to 0.93, Confident on 5 of 5. |
| 5 | How many calories does each serving under the breakfast scheme provide? (not in the documents) | Invents a figure in 6 of 10 (100, 150 or 200 calories). 682 words. | Declines in 9 of 10; one answer said 400 calories. 8 of 10 finish. 180 words. | 0.53 to 0.58 → 0.65 to 0.74. Both Not confident, which is the right label for a question the documents cannot answer. |

On each of these, the lowest pruned score seen is above the highest baseline score seen.

Spares (both answers correct, score higher under pruning on every run):

| Question | Baseline score | Pruned score | Note |
|---|---|---|---|
| At about what time did Modi offer prayers at the temple? | 0.82 to 0.86, Confident on 1 of 6 | 0.89 to 0.92, Confident on 6 of 6 | Every answer in both conditions finishes. |
| Around what time did Vijay leave his Neelankarai residence on Sunday? | 0.81 to 0.84, cannot be Confident | 0.86 to 0.87, Confident on 5 of 5 | The pruned answer opens with "Around 10.30 am." and finishes in 8 of 10. Baseline wrong in 1 of 10. |
| What had coverage of Classes 1 to 5 under the breakfast scheme more recently reached? | 0.66 to 0.77, cannot be Confident | 0.83 to 0.89, Confident on 5 of 6 | The largest rise. The answers are long (about 110 tokens); 9 of 10 pruned ones finish. Half the baseline answers attach a school count that belongs to an earlier figure. |
| To which classes was the free breakfast programme extended? | 0.71 to 0.79, cannot be Confident | 0.83 to 0.88, Confident on 4 of 5 | 7 of 10 pruned answers finish. |
| With which two cities did Vijay want high-speed corridors connecting Chennai? | 0.54 to 0.58 | 0.69 to 0.71 | The baseline is cut off in 5 of 6; the pruned answer finishes in 6 of 6. Both Not confident. |
| Which classes were covered by the breakfast scheme before the expansion? | 0.81 to 0.86, Confident on 1 of 4 | 0.94 to 0.95, Confident on 4 of 4 | Not for showing whole answers: the pruned answer was cut off in 8 of 8. |
| With whom did Abhishek Sharma share the 108-run second-wicket alliance? | 0.77 to 0.78, Not confident on 5 of 5 | 0.84 to 0.88, Confident on 4 of 5 | Added 2026-10-13. Correct 10 of 10 both ways; 9 of 10 pruned answers finish. |
| According to Sitharaman, what sits at the centre of macroeconomic policy? | 0.80 to 0.83, Not confident on 5 of 5 | 0.83 to 0.87, Confident on 4 of 5 | Added 2026-10-13. All answers finish; the pruned ones are shorter. The ranges touch, but the pruned score was higher in each of the 5 paired runs. |
| For how many years was Chennai Metro Rail's Phase II in the making? | 0.82 to 0.85, Not confident on 5 of 5 | 0.83 to 0.88, Confident on 4 of 5 | Added 2026-10-13. Higher in each of the 5 paired runs, by a small amount. |
| At which station does the new Metro stretch connect with the existing network? | 0.75 to 0.80 | 0.83 to 0.84 | Added 2026-10-13. Both Not confident; every answer finishes and is correct. |
| Where did Vijay host Rahul Gandhi for lunch? | 0.85 to 0.88 | 0.88 to 0.92 | Added 2026-10-13. Both Confident on 8 of 8; higher under pruning in each of the 8 paired runs. All 16 pruned answers finish. |
| How many runs was the second-wicket alliance involving Abhishek Sharma worth? | 0.87 to 0.95 | 0.90 to 0.97 | Added 2026-10-13. Both Confident on 8 of 8; higher under pruning in each paired run. All 16 pruned answers finish. |

### Showing the retry
On the five questions above the pruned answer is already Confident, so the automatic retry never runs, and pressing "Retry with more evidence" only produces lower-scoring answers that are not kept. That is the expected behaviour: the three kept chunks already hold what the model needs, and more chunks make it less decisive. The retry earns its place on questions where the first three chunks are not enough. Those can be predicted, because the entropy reading for 3, 6, 9 and 10 chunks involves no sampling and was already saved for all 288 questions (`eval_adaptive_curves.jsonl` on the local branch `adaptive-chunks`). The candidates it pointed to were then run twice each with `python demo_rehearsal.py --retry` (answers in `backend/demo_rehearsal_retry.md`).

How to show it: switch the mode to **IGP pruned**, leave "Retry when not confident" unticked, ask the question, and press **"Retry with more evidence"** under the answer. The first press is the same step the automatic retry takes (3 chunks to 6); further presses go to 9 and then all 10. The card lists every attempt and marks the one shown. Use IGP pruned mode and not Compare here: these are the questions where pruning by itself did worse than the baseline, which is the reason a retry is needed.

| # | Question | First answer (3 chunks) | After pressing | What it shows |
|---|---|---|---|---|
| R1 | Who introduced meals for underprivileged children in selected Chennai schools in 1922? | Correct (P Theagaraya Chetty), 0.83 to 0.85, Not confident on 2 of 2. It cannot reach the threshold unless the two sampled answers are identical. | 6 chunks: same correct answer, 0.88 to 0.90, Confident, kept on 2 of 2. | A correct answer flagged, retried, and now Confident. |
| R2 | According to government studies, why were some children reaching school without having eaten? | Wrong on the 2 runs read (talks about body mass index or says they were fed), 0.60 to 0.64 over 3 runs. IGP ranks the paragraph with the answer 5th. | 6 chunks: correct (long distances or economic difficulties at home), 0.64 to 0.66, kept on 3 of 3, once by only 0.003. 9 chunks: 0.75, kept on 3 of 3. 10 chunks: 0.78 kept twice, 0.75 not kept once. | A wrong answer corrected, with the score climbing press after press. The one to use if asked to press the button several times. Stays Not confident. |
| R3 | How did Vijay respond publicly to Rahul Gandhi's detention? | Declines every time (0.50 to 0.54). IGP ranks the answer paragraph 5th. | 6 chunks: correct (he did not publicly condemn it), kept on 7 of 7 tries, 0.52 to 0.58. Later presses stay correct; some are kept, some not. | Pruning cut the answer; the retry brings it back. Stays Not confident. |
| R4 | Who accompanied Modi for the temple visit? | Names Vijay; 0.81, Not confident on 2 of 2, and cannot reach the threshold. | 6 chunks: 0.92 to 0.93, Confident, kept on 2 of 2. 9 chunks lower, not kept. 10 chunks 0.95, kept on 2 of 2. | The largest jump. The full answer is "Vijay and Governor Arlekar"; Arlekar appears in some answers and not others, before and after. |

Spares: "Between which two places did Vijay seek support for an interstate Metro connection?" (first answer wrong, 0.67 to 0.69; 6 chunks names Hosur and Bommasandra, 0.76, kept on 2 of 2; the answers open with "To determine ..."). "What post does Edappadi K Palaniswami hold in the AIADMK?" (correct throughout; 0.70 to 0.72, then 0.77 to 0.78 at 6 chunks and 0.83 to 0.84 at 9, both kept on 2 of 2, 10 chunks not kept). "Who was India's skipper in the third T20I?" (correct throughout; 0.68 to 0.78, then 0.83 to 0.87 at 6 chunks, Confident on 1 of 2).

Two or three runs per question is thin, apart from R3. What holds on every run is the entropy part of each step; the wording of the answers and the smaller score differences (R2 at 6 chunks) can go either way. "Retry when not confident" in the options does the first press by itself; leave it unticked for the rest of the demo, because on the "predecessors" question below it replaced a direct correct answer with a vaguer one on 4 of 4 tries.

### The clearest answer improvements, where the score does not rise
No question in the set was found where the baseline is wrong every time, the pruned run is right every time, and the score also rises every time. The questions where pruning most clearly fixes the answer are the ones where a misleading paragraph makes the baseline confidently wrong, and the score reads that confidence, not correctness. These three are the strongest evidence that pruning improves answers; whether to show them is a choice between that and a score that moves the right way on every screen.

| Question | Baseline | IGP pruned | Score |
|---|---|---|---|
| According to the article, what did Vijay do that his predecessors as Chief Minister never did? | Wrong 8 of 8: "broke bread with school kids", from the breakfast-scheme article. | Correct 8 of 8: accompanied the Prime Minister to a temple. | Falls: 0.70 to 0.74 → 0.51 to 0.56. |
| Which minister accompanied Vijay at the Thiruvanmiyur launch of the breakfast scheme? (not in the documents) | Invents a name 8 of 8, usually "Arvind Kejriwal", who is in none of the documents. | Declines 8 of 8. | Falls: 0.67 to 0.71 → 0.62 to 0.64. The three kept chunks are from the metro article. |
| What did TVK cadres blow as Modi spoke at the IIT Madras event? | Answers with the placards 8 of 8. | Correct 8 of 8 (the party's whistles). | About level: 0.56 to 0.58 → 0.56 to 0.60, higher under pruning on 3 of 4 runs. |

### Things to know before showing these
- **These questions were selected.** Across all 288 the score rises only slightly under pruning (mean 0.781 to 0.788, higher on 58% of questions). The demo shows the questions where the rise is large and certain; it must not be described as what happens on every question. If the panel asks whether the questions were picked, the answer is yes, and the 288-question table (84 wrong answers at baseline, 72 pruned) is the evidence.
- **What changes between runs and what does not.** Retrieval, the three kept chunks and the entropy reading involve no sampling, so they are identical every time. Only the wording of the answer and the consistency reading (30% of the score) change. That is why the rise on the four questions can be relied on while the wording cannot.
- **A score just under the line can read "0.85 / 0.85, Not confident".** The flag compares the unrounded score with 0.85 and the page shows two decimals, so 0.8475 is displayed as 0.85 and is still flagged. Comparing at two decimals was tried on 2026-10-13 and taken back the same day at the user's request: the bar then stopped short of the threshold mark while the label said Confident.
- **Cut-off answers.** An answer stops at 150 tokens whether or not the sentence is finished. The model does not always stop after answering, because it is prompted with plain text instead of its chat format (`docs/ARCHITECTURE.md` §7). The five questions were chosen partly because their pruned answers stop by themselves, but any single run can still run long.
- **Why the score rises on these.** In each, the three kept chunks include the paragraph with the answer and little else, so the model is more decisive about its first word than with ten chunks. It is the same quantity IGP selects chunks by, so part of the rise is built in (`docs/ARCHITECTURE.md` §3).
- **Question 5 holds on the score, less firmly on the answer.** The baseline invented a calorie figure in 6 of 10 answers, so on some runs both sides decline. The "minister" question above shows the same contrast on every run, with a falling score.
- **Rehearsed and rejected**, so not in the lists: questions where the score rises but the pruned answer is worse or no better. "For which two cities did Vijay ask for reconsideration of Metro proposals?" has one of the largest rises (0.64 to 0.70 → 0.82 to 0.85), and the pruned run answers "Chennai and Coimbatore" in 4 of 6, which is wrong. Also dropped after the first rehearsal: the train manufacturer, the double-decker contractor, the agency that detained Rahul Gandhi, the trains' top speed, Metro Phase III and Tilak Varma's runs.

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
