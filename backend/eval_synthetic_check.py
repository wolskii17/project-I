"""
Out-of-sample check of the confidence score on the 50-question synthetic set.

The score's entropy formula, weight, scale and threshold were all chosen on the four-article
news set (docs/CHANGELOG.md 2026-10-12). This runs the unchanged pipeline defaults on data
that played no part in those choices: the corpus and questions of eval_calibration.py, each
question once without pruning and once with it (same sampling seed), and asks two things:

  1. Does the confidence score rise under pruning here too?
  2. Does it separate answerable from unanswerable questions? (This set is labelled by
     answerability only, not by whether each answer is actually correct.)

    python eval_synthetic_check.py            # ~20 min on the 3050 Ti
    python eval_synthetic_check.py --analyze  # re-analyse the saved runs
"""

import os
import sys
import json
import math
import numpy as np
from eval_calibration import CORPUS, EVAL_SET

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
INDEX_DIR = os.path.join(os.path.dirname(BACKEND_DIR), "indexes", "synthetic_check")
RAW_FILE = os.path.join(BACKEND_DIR, "eval_synthetic_check_raw.json")
RESULTS_MD = os.path.join(BACKEND_DIR, "eval_synthetic_check_results.md")
TOP_K, KEEP_K, SEED = 7, 3, 2000        # top_k / keep_k as in eval_calibration.py
CONDITIONS = [("baseline", False), ("pruned", True)]


def collect():
    import torch
    from src.pipeline import Pipeline

    os.makedirs(INDEX_DIR, exist_ok=True)
    p = Pipeline(index_file=os.path.join(INDEX_DIR, "faiss.index"), chunks_file=os.path.join(INDEX_DIR, "chunks.json"))
    p.index_documents(CORPUS)
    records = []
    for i, (question, answerable) in enumerate(EVAL_SET):
        for condition, use_pruning in CONDITIONS:
            torch.manual_seed(SEED + i)
            res = p.run(question=question, top_k=TOP_K, keep_k=KEEP_K, use_pruning=use_pruning)
            records.append({"n": i, "condition": condition, "question": question, "answerable": answerable,
                            "answer": res["answer"], "entropy": res["entropy"], "answer_entropy": res["answer_entropy"],
                            "consistency": res["consistency"], "combined_score": res["combined_score"],
                            "flagged": res["is_low_confidence"], "threshold": res["confidence_threshold"]})
            print(f"[{len(records)}/{2 * len(EVAL_SET)}] {condition:8s} score {res['combined_score']:.3f} {res['flag']:13s} {question[:50]}", flush=True)
    with open(RAW_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)


def analyze():
    from sklearn.metrics import roc_auc_score
    with open(RAW_FILE, encoding="utf-8") as f:
        records = json.load(f)
    by = {c: sorted((r for r in records if r["condition"] == c), key=lambda r: r["n"]) for c, _ in CONDITIONS}
    label = np.array([r["answerable"] for r in by["baseline"]])
    out = ["# Confidence score on the 50-question synthetic set (out-of-sample check)", "",
           f"Pipeline defaults, top_k={TOP_K}, keep_k={KEEP_K}, threshold {records[0]['threshold']}. "
           "None of the score's settings were chosen on this set. Labels here are answerable / unanswerable, "
           "not correct / incorrect.", "",
           "| Questions | Measure | Baseline | Pruned | Change (t) | Pruned higher on |", "|---|---|---|---|---|---|"]

    def row(name, mask, key, fmt="{:.3f}"):
        b = np.array([float(r[key]) for r in by["baseline"]])[mask]
        p = np.array([float(r[key]) for r in by["pruned"]])[mask]
        d = p - b
        se = d.std(ddof=1) / math.sqrt(len(d))
        t = d.mean() / se if se > 0 else float("nan")
        return (f"| {name} ({int(mask.sum())}) | {key} | {fmt.format(b.mean())} | {fmt.format(p.mean())} | "
                f"{d.mean():+.4f} (t = {t:+.1f}) | {100 * np.mean(d > 0):.0f}% |")

    for name, mask in (("all", np.ones(len(label), bool)), ("answerable", label == 1), ("unanswerable", label == 0)):
        out.append(row(name, mask, "combined_score"))
        out.append(row(name, mask, "entropy"))
        out.append(row(name, mask, "consistency"))
        out.append(row(name, mask, "flagged", "{:.0%}"))
    out += ["", "`entropy` is the entropy inside the score (lower is more confident). `flagged` is the share marked Not Confident.", "",
            "| Condition | AUC of the score, answerable vs unanswerable | AUC of the previous entropy (whole answer), same task |", "|---|---|---|"]
    for c, _ in CONDITIONS:
        out.append(f"| {c} | {roc_auc_score(label, [r['combined_score'] for r in by[c]]):.3f} | "
                   f"{roc_auc_score(label, [-r['answer_entropy'] for r in by[c]]):.3f} |")
    with open(RESULTS_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    if "--analyze" not in sys.argv:
        collect()
    analyze()
