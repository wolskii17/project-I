"""
Numbers for the final report, computed from the saved evaluation runs (no GPU).

Everything the report's tables and figures quote comes through `load()`, so a figure and
the table beside it cannot disagree. Run from anywhere inside the WSL venv:

    python presentation/final_report/data.py      # prints the numbers
"""

import os
import sys
import json
import math

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BACKEND = os.path.join(ROOT, "backend")
sys.path.insert(0, BACKEND)

import eval_news_calibration as e          # noqa: E402  (question loading and the keyword judge)

ENTROPY_SCALE, ENTROPY_WEIGHT, THRESHOLD = 3.3, 0.7, 0.85
CONDITIONS = [("baseline", "All 10 chunks"), ("sim3", "Top 3 by similarity"), ("pruned", "Top 3 by IGP")]
ARTICLES = [("chennai_metro", "Metro inauguration"), ("breakfast_scheme", "Breakfast scheme"),
            ("cricket_t20i", "Cricket T20I"), ("sitharaman_investment", "Investment remarks")]


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def confidence(entropy, consistency):
    part = max(0.0, min(1.0, 1.0 - entropy / (2.0 * ENTROPY_SCALE)))
    return ENTROPY_WEIGHT * part + (1.0 - ENTROPY_WEIGHT) * max(0.0, min(1.0, consistency))


def mcnemar(fixed, broken):
    """Exact two-sided McNemar test on the discordant pairs."""
    n = fixed + broken
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, j) for j in range(min(fixed, broken) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def auc(scores, labels):
    """Probability that a correct answer scores above an incorrect one (ties count half)."""
    pos = [s for s, y in zip(scores, labels) if y]
    neg = [s for s, y in zip(scores, labels) if not y]
    wins = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return wins / (len(pos) * len(neg))


def reliability(rows, bins=10):
    """Ten equal-width bins of the confidence score against the share of correct answers,
    and the Expected Calibration Error over them."""
    edges = [k / bins for k in range(bins + 1)]
    out, ece = [], 0.0
    for a, b in zip(edges[:-1], edges[1:]):
        m = [r for r in rows if a <= r["score"] < b or (b == 1.0 and r["score"] == 1.0)]
        if not m:
            continue
        conf = sum(r["score"] for r in m) / len(m)
        acc = sum(r["is_correct"] for r in m) / len(m)
        ece += len(m) / len(rows) * abs(conf - acc)
        out.append({"lo": a, "hi": b, "n": len(m), "confidence": conf, "accuracy": acc})
    return out, ece


def load():
    _, offsets = e.load_corpus(e.ALL_ARTICLES)
    questions = {q["id"]: q for q in e.load_questions(e.ALL_ARTICLES, offsets)}
    with open(os.path.join(BACKEND, "eval_news_multi_results.json"), encoding="utf-8") as f:
        main = {(r["id"], r["condition"]): r for r in json.load(f)["records"]}
    onset = {(r["id"], r["condition"]): r["igp"]["entropy"]
             for r in read_jsonl(os.path.join(BACKEND, "eval_news_multi_onset.jsonl"))}
    with open(os.path.join(ROOT, "data", "eval", "eval_news_sim3_manual_labels.json"), encoding="utf-8") as f:
        sim3_labels = json.load(f)["labels"]

    rows = {name: {} for name, _ in CONDITIONS}
    for (qid, cond), r in main.items():
        q = questions[qid]
        rows[cond][qid] = {
            "id": qid, "type": q["type"], "article": q["article"], "outcome": r["outcome"],
            "is_correct": r["is_correct"], "answer": r["answer"], "context_words": r["context_words"],
            "seconds": r["seconds"], "split": r["split"], "used_paras": r["used_paras"],
            "retrieved_paras": r["retrieved_paras"], "chunk_scores": r["chunk_scores"],
            "entropy": onset[(qid, cond)], "consistency": r["consistency"],
            "score": confidence(onset[(qid, cond)], r["consistency"]),
            "evidence_used": r.get("evidence_used"),
        }
    for r in read_jsonl(os.path.join(BACKEND, "eval_news_sim3_raw.jsonl")):
        q = questions[r["id"]]
        outcome = sim3_labels.get(r["id"], e.judge(q, r["answer"]))
        rows["sim3"][r["id"]] = {
            "id": r["id"], "type": q["type"], "article": q["article"], "outcome": outcome,
            "is_correct": int(outcome in ("correct", "correct_abstain")), "answer": r["answer"],
            "context_words": r["context_words"], "seconds": r["seconds"],
            "split": rows["baseline"][r["id"]]["split"], "used_paras": r["used_paras"],
            "retrieved_paras": r["retrieved_paras"], "chunk_scores": r["chunk_scores"],
            "entropy": r["start_entropy"], "consistency": r["consistency"],
            "score": confidence(r["start_entropy"], r["consistency"]),
            "evidence_used": int(bool(set(q.get("src", [])) & set(r["used_paras"]))) if q["type"] == "answerable" else None,
        }

    ids = list(questions)
    ans = [i for i in ids if questions[i]["type"] == "answerable"]
    un = [i for i in ids if questions[i]["type"] == "unanswerable"]

    def summary(cond, subset):
        rs = [rows[cond][i] for i in subset]
        count = lambda *outcomes: sum(r["outcome"] in outcomes for r in rs)
        return {
            "n": len(rs), "correct": count("correct"), "wrong": count("wrong"), "false_abstain": count("false_abstain"),
            "declined": count("correct_abstain"), "invented": count("fabrication"), "hedged": count("hedged"),
            "total_wrong": sum(1 - r["is_correct"] for r in rs),
            "words": sum(r["context_words"] for r in rs) / len(rs),
            "seconds": sum(r["seconds"] for r in rs) / len(rs),
            "score": sum(r["score"] for r in rs) / len(rs),
            "flagged": sum(r["score"] < THRESHOLD for r in rs),
        }

    out = {"questions": questions, "rows": rows, "ids": ids, "ans": ans, "un": un,
           "overall": {c: summary(c, ids) for c, _ in CONDITIONS},
           "answerable": {c: summary(c, ans) for c, _ in CONDITIONS},
           "unanswerable": {c: summary(c, un) for c, _ in CONDITIONS},
           "by_article": {a: {c: summary(c, [i for i in ids if questions[i]["article"] == a]) for c, _ in CONDITIONS}
                          for a, _ in ARTICLES},
           "article_counts": {a: {"answerable": sum(questions[i]["article"] == a for i in ans),
                                  "unanswerable": sum(questions[i]["article"] == a for i in un)} for a, _ in ARTICLES},
           "evidence": {c: sum(rows[c][i]["evidence_used"] for i in ans) for c, _ in CONDITIONS}}

    paired = {}
    for a, b in (("sim3", "pruned"), ("baseline", "sim3"), ("baseline", "pruned")):
        for name, subset in (("all", ids), ("answerable", ans), ("unanswerable", un)):
            fixed = sum(rows[b][i]["is_correct"] and not rows[a][i]["is_correct"] for i in subset)
            broken = sum(rows[a][i]["is_correct"] and not rows[b][i]["is_correct"] for i in subset)
            paired[(a, b, name)] = {"fixed": fixed, "broken": broken, "p": mcnemar(fixed, broken)}
    out["paired"] = paired

    conf = {}
    for c, _ in CONDITIONS:
        rs = [rows[c][i] for i in ids]
        bins, ece = reliability(rs)
        correct = [r for r in rs if r["is_correct"]]
        wrong = [r for r in rs if not r["is_correct"]]
        conf[c] = {
            "mean": sum(r["score"] for r in rs) / len(rs),
            "mean_correct": sum(r["score"] for r in correct) / len(correct),
            "mean_wrong": sum(r["score"] for r in wrong) / len(wrong),
            "flag_rate": sum(r["score"] < THRESHOLD for r in rs) / len(rs),
            "auc": auc([r["score"] for r in rs], [r["is_correct"] for r in rs]),
            "auc_answerability": auc([r["score"] for r in rs], [r["type"] == "answerable" for r in rs]),
            "ece": ece, "bins": bins,
            "wrong_flagged": sum(r["score"] < THRESHOLD for r in wrong), "n_wrong": len(wrong),
            "correct_flagged": sum(r["score"] < THRESHOLD for r in correct), "n_correct": len(correct),
        }
    out["confidence"] = conf
    # Did the flag change between conditions on the same question?
    f = lambda c, i: rows[c][i]["score"] < THRESHOLD
    cleared = sum(f("baseline", i) and not f("pruned", i) for i in ids)
    raised = sum(f("pruned", i) and not f("baseline", i) for i in ids)
    out["flag_change"] = {"cleared": cleared, "raised": raised, "p": mcnemar(cleared, raised)}
    higher = sum(rows["pruned"][i]["score"] > rows["baseline"][i]["score"] for i in ids)
    out["score_higher_under_igp"] = higher

    with open(os.path.join(BACKEND, "eval_stage_timing_raw.json"), encoding="utf-8") as fh:
        t = json.load(fh)
    m = lambda xs: sum(xs) / len(xs)
    timing = {"n": len(t["rows"]), "weights_mb": t["model_weights_mb"],
              "retrieve": m([r["retrieve_s"] for r in t["rows"]]), "prune": m([r["prune_s"] for r in t["rows"]])}
    for c, _ in CONDITIONS:
        timing[c] = {k: m([r["generate"][c][k] for r in t["rows"]])
                     for k in ("seconds", "peak_mb", "context_tokens", "context_words", "answer_tokens")}
    out["timing"] = timing
    return out


if __name__ == "__main__":
    d = load()
    for part in ("overall", "answerable", "unanswerable"):
        print(part, {c: {k: (round(v, 3) if isinstance(v, float) else v) for k, v in s.items()} for c, s in d[part].items()})
    print("evidence kept", d["evidence"])
    for k, v in d["paired"].items():
        print(k, v["fixed"], v["broken"], round(v["p"], 4))
    for c, v in d["confidence"].items():
        print(c, {k: (round(x, 3) if isinstance(x, float) else x) for k, x in v.items() if k != "bins"})
        print("   bins", [(round(b["lo"], 2), b["n"], round(b["confidence"], 3), round(b["accuracy"], 3)) for b in v["bins"]])
    print("flag change baseline -> IGP", d["flag_change"], "score higher under IGP on", d["score_higher_under_igp"], "of", len(d["ids"]))
    for a, _ in ARTICLES:
        print(a, d["article_counts"][a], {c: d["by_article"][a][c]["total_wrong"] for c, _ in CONDITIONS})
    print("timing", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in d["timing"].items()})
