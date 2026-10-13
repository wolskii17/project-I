"""
Control condition for the news evaluation: the top 3 chunks by similarity, with no pruning.

The main evaluation (eval_news_calibration.py) compares all 10 retrieved chunks (baseline)
with the 3 chunks Information Gain Pruning keeps (pruned). That leaves a question open: is
the improvement due to WHICH chunks IGP keeps, or only to there being fewer of them? This
script runs the same 288 questions with the same context size as pruning, 3 chunks, chosen
by similarity alone. It uses the pipeline as it is: `use_pruning=False` with `top_k=3` is
exactly "retrieve the 3 most similar chunks and answer from them".

Same index, same questions in the same order and the same sampling seed per question as
the main evaluation, so the three conditions differ only in the evidence.

    python eval_news_sim3.py --check    # GPU, 1 min: re-run a few saved baseline questions and compare
    python eval_news_sim3.py            # GPU, about 55 min: collect (resumes if interrupted), then analyse
    python eval_news_sim3.py --analyze  # seconds, no GPU: tables -> eval_news_sim3_results.md

Files
    eval_news_sim3_raw.jsonl                   one line per question: the answer in this condition
    data/eval/eval_news_sim3_manual_labels.json  hand-assigned outcomes for the unanswerable questions
    eval_news_sim3_results.md                  the three-way comparison
"""

import os
import json
import math
import time
import argparse

import eval_news_calibration as e

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
OUT = "eval_news_multi"                       # the saved baseline / pruned runs this is compared with
RAW = os.path.join(BACKEND_DIR, "eval_news_sim3_raw.jsonl")
LABELS = os.path.join(e.EVAL_DIR, "eval_news_sim3_manual_labels.json")
RESULTS_MD = os.path.join(BACKEND_DIR, "eval_news_sim3_results.md")
CONDITION = "sim3"

# The pipeline's confidence score (src/generator.py): entropy at the start of the answer.
ENTROPY_SCALE = 3.3
ENTROPY_WEIGHT = 0.7
THRESHOLD = 0.85


def read_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def setup():
    """The pipeline on the main evaluation's own index, and the questions in the same order."""
    from src.pipeline import Pipeline

    P = e.paths(OUT)
    paragraphs, offsets = e.load_corpus(e.ALL_ARTICLES)
    questions = e.load_questions(e.ALL_ARTICLES, offsets)
    p = Pipeline(
        index_file=os.path.join(P["index_dir"], "faiss.index"),
        chunks_file=os.path.join(P["index_dir"], "chunks.json"),
    )
    assert sorted(p.chunks) == sorted(paragraphs), "the saved index does not hold the evaluation's paragraphs"
    return p, questions, {para: i for i, para in enumerate(paragraphs)}


def run_one(p, q, i, top_k, para_index):
    import torch
    torch.manual_seed(e.SEED + i)        # the seed the main evaluation used for this question
    start = time.time()
    res = p.run(
        question=q["question"],
        top_k=top_k,
        use_pruning=False,
        confidence_threshold=0.0,
        use_groundedness=True,
        groundedness_scale=e.GROUNDEDNESS_SCALE,
    )
    return {
        "id": q["id"],
        "condition": CONDITION,
        "question": q["question"],
        "answer": res["answer"],
        "sample2": res["sample2"],
        "entropy": res["answer_entropy"],
        "start_entropy": res["entropy"],
        "consistency": res["consistency"],
        "groundedness": res["groundedness"],
        "retrieved_paras": [para_index[c] for c in res["retrieved"]],
        "used_paras": [para_index[c] for c in res["pruned"]],
        "chunk_scores": [round(float(s), 4) for s in res["scores"]],
        "context_words": sum(len(c.split()) for c in res["pruned"]),
        "seconds": round(time.time() - start, 2),
    }


def check():
    """Re-runs the first few questions as the baseline (top_k = 10) and compares the answers
    with the saved ones. If they match, the pipeline and the seeds behave as they did when the
    main evaluation was collected, and a new condition can be compared with the saved runs."""
    p, questions, para_index = setup()
    saved = {(r["id"], r["condition"]): r for r in read_jsonl(e.paths(OUT)["raw"])}
    same = 0
    picks = [0, 60, 100, 184, 237]       # one or two questions from each article
    for i in picks:
        q = questions[i]
        r = run_one(p, q, i, e.TOP_K, para_index)
        match = r["answer"] == saved[(q["id"], "baseline")]["answer"]
        same += match
        print(f"{q['id']}: {'identical' if match else 'DIFFERENT'}", flush=True)
    print(f"{same} of {len(picks)} baseline answers reproduced exactly.")


def collect():
    p, questions, para_index = setup()
    done = {r["id"] for r in read_jsonl(RAW)}
    if done:
        print(f"Resuming: {len(done)} runs already collected.")
    for i, q in enumerate(questions):
        if q["id"] in done:
            continue
        r = run_one(p, q, i, e.KEEP_K, para_index)
        with open(RAW, "a", encoding="utf-8") as f:
            f.write(json.dumps(r) + "\n")
        print(f"[{i + 1}/{len(questions)}] {q['id']} {r['seconds']:5.1f}s  {r['answer'][:70]!r}", flush=True)


# -----------------------------------------------------------------------------
# Analysis (no GPU)
# -----------------------------------------------------------------------------
def mcnemar_exact(fixed, broken):
    """Two-sided exact McNemar test on the discordant pairs."""
    n = fixed + broken
    if n == 0:
        return 1.0
    k = min(fixed, broken)
    tail = sum(math.comb(n, j) for j in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def confidence(start_entropy, consistency):
    part = max(0.0, min(1.0, 1.0 - start_entropy / (2.0 * ENTROPY_SCALE)))
    return ENTROPY_WEIGHT * part + (1.0 - ENTROPY_WEIGHT) * max(0.0, min(1.0, consistency))


def analyze():
    _, offsets = e.load_corpus(e.ALL_ARTICLES)
    questions = {q["id"]: q for q in e.load_questions(e.ALL_ARTICLES, offsets)}
    with open(e.paths(OUT)["json"], encoding="utf-8") as f:
        main = {(r["id"], r["condition"]): r for r in json.load(f)["records"]}
    labels = {}
    if os.path.exists(LABELS):
        with open(LABELS, encoding="utf-8") as f:
            labels = json.load(f)["labels"]

    rows = {}
    for r in read_jsonl(RAW):
        q = questions[r["id"]]
        outcome = labels.get(r["id"], e.judge(q, r["answer"]))
        rows[r["id"]] = dict(r, outcome=outcome, is_correct=int(outcome in ("correct", "correct_abstain")),
                             evidence_used=int(bool(set(q.get("src", [])) & set(r["used_paras"]))) if q["type"] == "answerable" else None,
                             score=confidence(r["start_entropy"], r["consistency"]))
    ids = [i for i in questions if i in rows]
    unlabelled = [i for i in ids if questions[i]["type"] == "unanswerable" and i not in labels]

    def cond(name):
        return rows if name == CONDITION else {i: main[(i, name)] for i in ids}

    # The saved baseline / pruned runs keep the answer-start entropy in a separate file,
    # written by eval_onset_confidence.py.
    onset = {(r["id"], r["condition"]): r["igp"]["entropy"]
             for r in read_jsonl(os.path.join(BACKEND_DIR, f"{OUT}_onset.jsonl"))}

    def score(name, i):
        if name == CONDITION:
            return rows[i]["score"]
        return confidence(onset[(i, name)], main[(i, name)]["consistency"])

    names = [("baseline", "Baseline: all 10 retrieved chunks"),
             (CONDITION, "Top 3 by similarity (no pruning)"),
             ("pruned", "Top 3 by Information Gain Pruning")]
    ans = [i for i in ids if questions[i]["type"] == "answerable"]
    un = [i for i in ids if questions[i]["type"] == "unanswerable"]

    lines = [
        "# News evaluation: is it which chunks, or how many?",
        "",
        f"The {len(ids)} questions of the four-article news evaluation, answered from three different contexts. "
        "The baseline and IGP columns are the saved runs of `eval_news_calibration.py`; the middle column was "
        "collected by `eval_news_sim3.py` with the same index, question order and sampling seed per question. "
        "Answerable questions are judged by the same keyword match against the gold answer. Answers to "
        "unanswerable questions were read and labelled by hand, by one reader who knew the condition "
        f"(`data/eval/eval_news_sim3_manual_labels.json` for the middle column).",
        "",
    ]
    if unlabelled:
        lines += [f"**{len(unlabelled)} answers to unanswerable questions in the middle column have no hand label yet "
                  "and use the automatic refusal match, which is known to be too generous.**", ""]
    lines += ["| | " + " | ".join(label for _, label in names) + " |", "|---|---|---|---|"]

    def count(name, subset, outcomes):
        c = cond(name)
        return sum(c[i]["outcome"] in outcomes for i in subset)

    table = [
        (f"Answerable: correct (of {len(ans)})", ans, ("correct",)),
        ("Answerable: wrong", ans, ("wrong",)),
        ("Answerable: declined although the answer is in the articles", ans, ("false_abstain",)),
        (f"Unanswerable: correctly declined (of {len(un)})", un, ("correct_abstain",)),
        ("Unanswerable: invented an answer", un, ("fabrication",)),
        ("Unanswerable: stated an answer, then said the text does not give one", un, ("hedged",)),
    ]
    for label, subset, outcomes in table:
        lines.append(f"| {label} | " + " | ".join(str(count(n, subset, outcomes)) for n, _ in names) + " |")
    lines.append(f"| **Total wrong answers (of {len(ids)})** | " +
                 " | ".join(f"**{sum(1 - cond(n)[i]['is_correct'] for i in ids)}**" for n, _ in names) + " |")
    lines.append("| Answer paragraph in the context (answerable) | " +
                 " | ".join(f"{sum(cond(n)[i]['evidence_used'] for i in ans)} of {len(ans)}" for n, _ in names) + " |")
    lines.append("| Words of context (mean) | " +
                 " | ".join(f"{sum(cond(n)[i]['context_words'] for i in ids) / len(ids):.0f}" for n, _ in names) + " |")
    lines.append("| Confidence score (mean) | " +
                 " | ".join(f"{sum(score(n, i) for i in ids) / len(ids):.3f}" for n, _ in names) + " |")
    lines.append("| Flagged Not Confident (score below 0.85) | " +
                 " | ".join(f"{sum(score(n, i) < THRESHOLD for i in ids) / len(ids):.0%}" for n, _ in names) + " |")
    lines.append("| Seconds per question (mean) | " +
                 " | ".join(f"{sum(cond(n)[i]['seconds'] for i in ids) / len(ids):.1f}" for n, _ in names) + " |")

    lines += ["", "## Paired comparisons", "",
              "For each pair of conditions: the questions answered correctly in the second and not the first (fixed), "
              "the reverse (broken), and an exact two-sided McNemar test on those.", "",
              "| Comparison | Questions | Fixed | Broken | p |", "|---|---|---|---|---|"]
    for a, b, label in [(CONDITION, "pruned", "Similarity top 3 → IGP top 3"),
                        ("baseline", CONDITION, "All 10 → similarity top 3"),
                        ("baseline", "pruned", "All 10 → IGP top 3")]:
        for subset_label, subset in (("all", ids), ("answerable", ans), ("unanswerable", un)):
            fixed = sum(cond(b)[i]["is_correct"] and not cond(a)[i]["is_correct"] for i in subset)
            broken = sum(cond(a)[i]["is_correct"] and not cond(b)[i]["is_correct"] for i in subset)
            lines.append(f"| {label} | {subset_label} | {fixed} | {broken} | {mcnemar_exact(fixed, broken):.3f} |")

    with open(RESULTS_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"\nWrote {RESULTS_MD}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="re-run a few saved baseline questions and compare")
    parser.add_argument("--analyze", action="store_true", help="only analyse the runs already collected")
    args = parser.parse_args()
    if args.check:
        check()
    else:
        if not args.analyze:
            collect()
        analyze()
