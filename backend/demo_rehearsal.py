"""
Rehearsal for the live demo: how often does each candidate question behave as hoped?

The evaluation fixed a sampling seed per question. The CLI, the Streamlit app and the
React page do not, so a live answer can differ from the recorded one. This script runs
each candidate question several times through the same Pipeline and the same index the
three interfaces use (indexes/faiss.index), unseeded, in both conditions, and writes
every answer down so the questions that hold up can be picked for the demo.

Each pipeline run draws two answers (the one shown and the consistency sample), so
ROUNDS runs give 2 x ROUNDS independent answers per question and condition.

    python demo_rehearsal.py            # GPU: ~10 s per run, appends to demo_rehearsal_raw.jsonl
    python demo_rehearsal.py --rounds 5 # more repeats (resumes; only the missing runs are made)
    python demo_rehearsal.py --report   # no GPU: writes demo_rehearsal.md from the saved runs

A second candidate list can be run under its own name, leaving the first untouched:

    python demo_rehearsal.py --candidates demo_candidates_rise.json --out demo_rehearsal_rise

What is fixed and what varies. Retrieval, the chunks IGP keeps and the entropy reading
are forward passes with no sampling, so they are the same on every run. Only the answer
text and the consistency reading (30% of the score) change between runs.

The index must hold the 44 news paragraphs (data/raw/news_demo_files/, one file each).
"""

import os
import json
import time
import argparse

from eval_news_calibration import EVAL_DIR, TOP_K, KEEP_K, judge

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
# Set from --out in __main__; these are the defaults.
RAW = os.path.join(BACKEND_DIR, "demo_rehearsal_raw.jsonl")
REPORT = os.path.join(BACKEND_DIR, "demo_rehearsal.md")

CONDITIONS = [("baseline", False), ("pruned", True)]

# Candidates, picked from the saved four-article run (eval_news_multi_results.json) as the
# questions where both recorded answers of each condition already agreed. Grouped by what
# the question is meant to show.
CANDIDATES = [
    ("Unanswerable: baseline invents, pruned declines", [
        "chennai_metro:U07", "chennai_metro:U40", "chennai_metro:U08", "chennai_metro:U11",
        "chennai_metro:U05", "chennai_metro:U06", "chennai_metro:U36",
        "cricket_t20i:U15", "breakfast_scheme:U03",
    ]),
    ("Answerable: same answer from a third of the context, score rises", [
        "chennai_metro:A49", "chennai_metro:A03", "chennai_metro:A10", "chennai_metro:A23",
        "breakfast_scheme:A05", "cricket_t20i:A30", "cricket_t20i:A24",
        "sitharaman_investment:A05",
    ]),
    ("Answerable: baseline wrong, pruned right", [
        "cricket_t20i:A17", "chennai_metro:A46", "chennai_metro:A41",
    ]),
    ("Limitations to show deliberately", [
        "chennai_metro:U01",   # "11 coaches" from "11 stations", both conditions
        "chennai_metro:A12",   # pruning drops the paragraph holding the answer
    ]),
]


def load_candidates():
    """Returns the candidate questions in order, each with its group label."""
    by_id = {}
    for article in sorted({i.split(":")[0] for _, ids in CANDIDATES for i in ids}):
        with open(os.path.join(EVAL_DIR, f"{article}_qa.json"), encoding="utf-8") as f:
            for q in json.load(f)["questions"]:
                by_id[f"{article}:{q['id']}"] = dict(q, id=f"{article}:{q['id']}")
    return [dict(by_id[i], group=group) for group, ids in CANDIDATES for i in ids]


def load_runs():
    if not os.path.exists(RAW):
        return []
    with open(RAW, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


# -----------------------------------------------------------------------------
# Step 1: collection (GPU)
# -----------------------------------------------------------------------------
def collect(rounds):
    from src.pipeline import Pipeline

    questions = load_candidates()
    done = {(r["id"], r["condition"], r["round"]) for r in load_runs()}
    if done:
        print(f"Resuming: {len(done)} runs already collected.")

    p = Pipeline()   # default index: the one the CLI, Streamlit app and React page use
    if len(p.chunks) != 44:
        print(f"WARNING: the index holds {len(p.chunks)} chunks, not the 44 news paragraphs.")

    total = rounds * len(questions) * len(CONDITIONS)
    count = 0
    # Round by round, so stopping early still leaves the same number of runs per question.
    for rnd in range(1, rounds + 1):
        for q in questions:
            for condition, use_pruning in CONDITIONS:
                count += 1
                if (q["id"], condition, rnd) in done:
                    continue
                start = time.time()
                # No seed and the pipeline's own defaults: exactly what a live question gets.
                res = p.run(question=q["question"], top_k=TOP_K, keep_k=KEEP_K, use_pruning=use_pruning)
                record = {
                    "id": q["id"],
                    "condition": condition,
                    "round": rnd,
                    "answer": res["answer"],
                    "sample2": res["sample2"],
                    "entropy": res["entropy"],
                    "consistency": res["consistency"],
                    "score": res["combined_score"],
                    "flag": res["flag"],
                    "context_words": sum(len(c.split()) for c in res["pruned"]),
                    "seconds": round(time.time() - start, 2),
                }
                with open(RAW, "a", encoding="utf-8") as f:
                    f.write(json.dumps(record) + "\n")
                print(f"[{count}/{total}] {q['id']} {condition:8s} {record['seconds']:5.1f}s  "
                      f"{record['score']:.3f} {record['flag']:13s} {record['answer'][:60]!r}", flush=True)


# -----------------------------------------------------------------------------
# Step 2: report (no GPU)
# -----------------------------------------------------------------------------
def report():
    runs = load_runs()
    lines = [
        "# Demo rehearsal",
        "",
        "Every answer drawn for each candidate question, unseeded, on the live index. "
        "For answerable questions the verdict is the automatic keyword judge of "
        "`eval_news_calibration.py`, which counts an answer correct when the gold phrase appears "
        "anywhere in it, even after a wrong opening. Unanswerable questions get no automatic "
        "verdict: that judge miscounts answers that state a value and then decline, so those "
        "rows have to be read. The counts from reading them are in `docs/SETUP_AND_TESTING.md` §4c.",
        "",
    ]
    group = None
    for q in load_candidates():
        if q["group"] != group:
            group = q["group"]
            lines += [f"## {group}", ""]
        lines += [f"### {q['id']}: {q['question']}", ""]
        if q["type"] == "answerable":
            lines += [f"Gold answer: {q['gold']}", ""]
        for condition, _ in CONDITIONS:
            mine = [r for r in runs if r["id"] == q["id"] and r["condition"] == condition]
            if not mine:
                continue
            answers = [a for r in mine for a in (r["answer"], r["sample2"])]
            judged = q["type"] == "answerable"
            if judged:
                verdicts = [judge(q, a) for a in answers]
                tally = ", ".join(f"{verdicts.count(v)} {v}" for v in sorted(set(verdicts)))
                tally = f"{tally} of {len(answers)} answers"
            else:
                tally = f"{len(answers)} answers, to be read"
            scores = [r["score"] for r in mine]
            flagged = sum(r["flag"] == "Not Confident" for r in mine)
            lines += [
                f"**{condition}** ({mine[0]['context_words']} words of context, entropy {mine[0]['entropy']:.2f}): "
                f"{tally}. Score {min(scores):.3f} to {max(scores):.3f}, "
                f"Not Confident on {flagged} of {len(mine)} runs.",
                "",
                "| Run | Sample | Verdict | Answer (start) |",
                "|---|---|---|---|",
            ]
            for r in mine:
                for name, a in (("shown", r["answer"]), ("second", r["sample2"])):
                    text = " ".join(a.split())[:330].replace("|", "/")
                    lines.append(f"| {r['round']} | {name} | {judge(q, a) if judged else ''} | {text} |")
            lines.append("")
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Wrote {REPORT} from {len(runs)} runs.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rounds", type=int, default=3,
                        help="pipeline runs per question and condition (two answers each)")
    parser.add_argument("--report", action="store_true",
                        help="only write demo_rehearsal.md from the runs already saved")
    parser.add_argument("--candidates",
                        help="JSON file {group label: [question ids]} to use instead of the list above")
    parser.add_argument("--out", default="demo_rehearsal",
                        help="base name of the raw and report files")
    args = parser.parse_args()
    if args.candidates:
        with open(args.candidates, encoding="utf-8") as f:
            CANDIDATES = list(json.load(f).items())
    RAW = os.path.join(BACKEND_DIR, f"{args.out}_raw.jsonl")
    REPORT = os.path.join(BACKEND_DIR, f"{args.out}.md")
    if not args.report:
        collect(args.rounds)
    report()
