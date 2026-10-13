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

With --retry it rehearses the retry instead: each candidate is asked once in the pruned
condition with the automatic retry on, and then the page's "Retry with more evidence" step
is repeated until every retrieved chunk has been used (about 50 s per question and round):

    python demo_rehearsal.py --retry --candidates demo_candidates_retry.json --out demo_rehearsal_retry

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


# Generation stops at 150 new tokens. Counting an answer's tokens again after decoding can be
# off by one or two, so anything from 148 up is treated as having hit the limit (cut off).
TOKEN_LIMIT = 148


def load_candidates():
    """Returns the candidate questions in order, each with its group label. Ids starting
    with "extra:" are the demo-only questions of demo_extra_questions.json; the rest come
    from the evaluation's question files."""
    by_id = {}
    for article in sorted({i.split(":")[0] for _, ids in CANDIDATES for i in ids}):
        if article == "extra":
            with open(os.path.join(BACKEND_DIR, "demo_extra_questions.json"), encoding="utf-8") as f:
                for q in json.load(f)["questions"]:
                    by_id[f"extra:{q['id']}"] = dict(q, id=f"extra:{q['id']}", type="answerable")
            continue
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
    from src.generator import get_generator
    _, tokenizer = get_generator(p.generator_model_name)
    count_tokens = lambda text: len(tokenizer(text, add_special_tokens=False)["input_ids"])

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
                    # Length of each answer; TOKEN_LIMIT or more means it was cut off.
                    "tokens": [count_tokens(res["answer"]), count_tokens(res["sample2"])],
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


def collect_retries(rounds):
    """The retry, rehearsed the way the page does it. One record per question and round,
    holding every attempt: the first answer from keep_k chunks, the automatic retry if the
    first answer was flagged, then one manual step per further batch of chunks. As on the
    page, a new answer replaces the one shown only if it scores higher."""
    from src.pipeline import Pipeline
    from src.generator import get_generator

    questions = load_candidates()
    done = {(r["id"], r["round"]) for r in load_runs()}
    p = Pipeline()
    _, tokenizer = get_generator(p.generator_model_name)
    count_tokens = lambda text: len(tokenizer(text, add_special_tokens=False)["input_ids"])
    if len(p.chunks) != 44:
        print(f"WARNING: the index holds {len(p.chunks)} chunks, not the 44 news paragraphs.")

    for rnd in range(1, rounds + 1):
        for q in questions:
            if (q["id"], rnd) in done:
                continue
            start = time.time()
            res = p.run(question=q["question"], top_k=TOP_K, keep_k=KEEP_K, use_pruning=True, use_regen=True)
            attempts = [{"kind": "first", "chunks": len(res["pruned"]), "score": res["initial_score"],
                         "flag": res["initial_flag"], "answer": res["initial_answer"]}]
            shown = 0
            if res["regen_attempted"]:
                attempts.append({"kind": "auto", "chunks": len(res["pruned"]) + len(res["regen_added"]),
                                 "score": res["regenerated_score"], "flag": res["regenerated_flag"],
                                 "answer": res["regenerated_answer"]})
                shown = 1 if res["regen_fired"] else 0
            # Manual steps only make sense where a retry was called for in the first place.
            while res["regen_attempted"] and attempts[-1]["chunks"] < len(res["retrieved"]):
                more = p.answer_from_top_ranked(q["question"], n_context=attempts[-1]["chunks"] + KEEP_K,
                                                top_k=TOP_K, keep_k=KEEP_K)
                attempts.append({"kind": "manual", "chunks": len(more["pruned"]) + len(more["added"]),
                                 "score": more["combined_score"], "flag": more["flag"], "answer": more["answer"]})
                if more["combined_score"] > attempts[shown]["score"]:
                    shown = len(attempts) - 1
            for a in attempts:
                a["tokens"] = count_tokens(a["answer"])
            record = {"id": q["id"], "round": rnd, "attempts": attempts, "shown": shown,
                      "seconds": round(time.time() - start, 2)}
            with open(RAW, "a", encoding="utf-8") as f:
                f.write(json.dumps(record) + "\n")
            trail = " -> ".join(f"{a['chunks']}:{a['score']:.3f}" for a in attempts)
            print(f"[round {rnd}] {q['id']} {record['seconds']:5.1f}s  {trail}  (shown: {attempts[shown]['chunks']} chunks)", flush=True)


def report_retries():
    runs = load_runs()
    lines = [
        "# Retry rehearsal",
        "",
        "Each candidate asked in the pruned condition with the automatic retry on, then the manual "
        "\"Retry with more evidence\" step repeated until all retrieved chunks were used. One block per "
        "run. The attempt marked **shown** is the one the page would end on: a new answer replaces "
        "the shown one only if it scores higher. No automatic verdicts; the answers have to be read.",
        "",
    ]
    group = None
    for q in load_candidates():
        if q["group"] != group:
            group = q["group"]
            lines += [f"## {group}", ""]
        lines += [f"### {q['id']}: {q['question']}", ""]
        lines += [f"Gold answer: {q['gold']}" if q["type"] == "answerable" else "Not answerable from the documents.", ""]
        for r in [r for r in runs if r["id"] == q["id"]]:
            lines += [f"Run {r['round']}:", "", "| Attempt | Chunks | Score | Label | Ends | Answer (start) |", "|---|---|---|---|---|---|"]
            for i, a in enumerate(r["attempts"]):
                name = {"first": "First answer", "auto": "Automatic retry", "manual": "Retry"}[a["kind"]]
                text = " ".join(a["answer"].split())[:330].replace("|", "/")
                # Runs made before token counts were recorded have no "tokens" field.
                ends = "" if "tokens" not in a else ("cut off" if a["tokens"] >= TOKEN_LIMIT else f"finished, {a['tokens']} tokens")
                lines.append(f"| {name}{' (**shown**)' if i == r['shown'] else ''} | {a['chunks']} | {a['score']:.3f} | {a['flag']} | {ends} | {text} |")
            lines.append("")
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Wrote {REPORT} from {len(runs)} runs.")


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
            # The keyword judge needs the evaluation's regex keys; the demo-only questions have none.
            judged = q["type"] == "answerable" and "keys" in q
            if judged:
                verdicts = [judge(q, a) for a in answers]
                tally = ", ".join(f"{verdicts.count(v)} {v}" for v in sorted(set(verdicts)))
                tally = f"{tally} of {len(answers)} answers"
            else:
                tally = f"{len(answers)} answers, to be read"
            scores = [r["score"] for r in mine]
            flagged = sum(r["flag"] == "Not Confident" for r in mine)
            # Token counts are recorded only for runs made from 2026-10-13 on.
            counted = [t for r in mine for t in r.get("tokens", [])]
            finished = f" {sum(t < TOKEN_LIMIT for t in counted)} of {len(counted)} counted answers finish." if counted else ""
            lines += [
                f"**{condition}** ({mine[0]['context_words']} words of context, entropy {mine[0]['entropy']:.2f}): "
                f"{tally}. Score {min(scores):.3f} to {max(scores):.3f}, "
                f"Not Confident on {flagged} of {len(mine)} runs.{finished}",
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
    parser.add_argument("--retry", action="store_true",
                        help="rehearse the retry (automatic, then manual steps) instead of the comparison")
    args = parser.parse_args()
    if args.candidates:
        with open(args.candidates, encoding="utf-8") as f:
            CANDIDATES = list(json.load(f).items())
    RAW = os.path.join(BACKEND_DIR, f"{args.out}_raw.jsonl")
    REPORT = os.path.join(BACKEND_DIR, f"{args.out}.md")
    if args.retry:
        if not args.report:
            collect_retries(args.rounds)
        report_retries()
    else:
        if not args.report:
            collect(args.rounds)
        report()
