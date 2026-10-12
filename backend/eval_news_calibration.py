"""
Calibration on a post-training-cutoff news article (docs/PROJECT_SPEC.md §5, source 2).

Corpus:    data/raw/chennai_metro_2026-10-11.txt  (one paragraph = one chunk)
Questions: data/eval/chennai_metro_qa.json        (60 answerable, 40 unanswerable)

Two steps, kept separate so the slow GPU part never has to be repeated just to
change how the numbers are analysed:

    python eval_news_calibration.py            # collect (resumes if interrupted), then analyse
    python eval_news_calibration.py --analyze  # re-analyse the already-collected raw results

Every question is run under BOTH conditions (baseline = no pruning, treatment = IGP
pruning) with groundedness switched on, so the raw entropy / consistency / groundedness
components are all recorded once and any combination can be scored offline.
"""

import os
import re
import sys
import json
import time
import numpy as np

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BACKEND_DIR)
CORPUS_FILE = os.path.join(PROJECT_ROOT, "data", "raw", "chennai_metro_2026-10-11.txt")
QA_FILE = os.path.join(PROJECT_ROOT, "data", "eval", "chennai_metro_qa.json")
# Hand-assigned outcomes that override the automatic judge (see the notes inside the file).
MANUAL_LABELS_FILE = os.path.join(PROJECT_ROOT, "data", "eval", "chennai_metro_manual_labels.json")
# Own index folder, so running this does not overwrite whatever corpus the demo has indexed.
INDEX_DIR = os.path.join(PROJECT_ROOT, "indexes", "news_eval")
RAW_FILE = os.path.join(BACKEND_DIR, "eval_news_raw.jsonl")
RESULTS_JSON = os.path.join(BACKEND_DIR, "eval_news_results.json")
RESULTS_MD = os.path.join(BACKEND_DIR, "eval_news_results.md")

TOP_K = 10
KEEP_K = 3
ENTROPY_SCALE = 0.16        # current frozen default
GROUNDEDNESS_SCALE = 0.1    # current default
FROZEN_THRESHOLD = 0.82     # current frozen default
SEED = 1000

CONDITIONS = [("baseline", False), ("pruned", True)]

# Phrases that mean "the model declined to answer".
ABSTAIN_RE = re.compile(
    r"(not|n't|no) (explicitly |specifically |directly |clearly )?"
    r"(mention|specif|provid|stat|includ|contain|giv|indicat|disclos|say|reveal|detail|address)"
    r"|no (specific |explicit |direct |such )?(information|mention|details?|data|indication|reference)"
    r"|not (enough|sufficient) information"
    r"|cannot (be )?(determin|answer|confirm|provid)"
    r"|can't (determine|answer|confirm|provide)"
    r"|unable to|unknown|unclear|not (clear|available|known)"
    r"|i don't know|i do not know"
)


def load_corpus():
    with open(CORPUS_FILE, encoding="utf-8") as f:
        text = f.read()
    # Same whitespace normalisation the chunker applies, so chunks can be matched back
    # to their paragraph number later.
    return [" ".join(p.split()) for p in text.split("\n\n") if p.strip()]


def load_questions():
    with open(QA_FILE, encoding="utf-8") as f:
        return json.load(f)["questions"]


# -----------------------------------------------------------------------------
# Step 1: collection (GPU)
# -----------------------------------------------------------------------------
def collect():
    import torch
    from src.pipeline import Pipeline

    paragraphs = load_corpus()
    questions = load_questions()
    para_index = {p: i for i, p in enumerate(paragraphs)}

    done = set()
    if os.path.exists(RAW_FILE):
        with open(RAW_FILE, encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                done.add((r["id"], r["condition"]))
        print(f"Resuming: {len(done)} runs already collected.")

    os.makedirs(INDEX_DIR, exist_ok=True)
    p = Pipeline(
        index_file=os.path.join(INDEX_DIR, "faiss.index"),
        chunks_file=os.path.join(INDEX_DIR, "chunks.json"),
    )
    n_chunks = p.index_documents(paragraphs)
    assert n_chunks == len(paragraphs), "a paragraph was split by the chunker; shorten it"

    total = len(questions) * len(CONDITIONS)
    count = 0
    for i, q in enumerate(questions):
        for condition, use_pruning in CONDITIONS:
            count += 1
            if (q["id"], condition) in done:
                continue
            # Same seed for both conditions of a question, so the only thing that differs
            # between them is the evidence, not the sampling luck.
            torch.manual_seed(SEED + i)
            start = time.time()
            res = p.run(
                question=q["question"],
                top_k=TOP_K,
                keep_k=KEEP_K,
                use_pruning=use_pruning,
                entropy_scale=ENTROPY_SCALE,
                confidence_threshold=0.0,   # collect raw scores only, flag nothing
                use_groundedness=True,
                groundedness_scale=GROUNDEDNESS_SCALE,
            )
            record = {
                "id": q["id"],
                "condition": condition,
                "question": q["question"],
                "answer": res["answer"],
                "sample2": res["sample2"],
                "entropy": res["entropy"],
                "consistency": res["consistency"],
                "groundedness": res["groundedness"],
                "retrieved_paras": [para_index[c] for c in res["retrieved"]],
                "used_paras": [para_index[c] for c in res["pruned"]],
                "context_words": sum(len(c.split()) for c in res["pruned"]),
                "seconds": round(time.time() - start, 2),
            }
            with open(RAW_FILE, "a", encoding="utf-8") as f:
                f.write(json.dumps(record) + "\n")
            print(f"[{count}/{total}] {q['id']} {condition:8s} {record['seconds']:5.1f}s  "
                  f"{record['answer'][:70]!r}", flush=True)


# -----------------------------------------------------------------------------
# Step 2: analysis (no GPU)
# -----------------------------------------------------------------------------
def judge(q, answer):
    """Returns one of: correct, wrong, false_abstain, correct_abstain, fabrication.
    (A sixth outcome, hedged, only ever comes from the hand labels.)"""
    text = answer.lower().replace("’", "'")
    abstained = bool(ABSTAIN_RE.search(text))
    if q["type"] == "answerable":
        if all(re.search(k, text) for k in q["keys"]):
            return "correct"
        return "false_abstain" if abstained else "wrong"
    return "correct_abstain" if abstained else "fabrication"


def two_component(r):
    norm_entropy = max(0.0, min(1.0, 1.0 - r["entropy"] / (2.0 * ENTROPY_SCALE)))
    return 0.5 * norm_entropy + 0.5 * max(0.0, min(1.0, r["consistency"]))


def three_component(r):
    norm_entropy = max(0.0, min(1.0, 1.0 - r["entropy"] / (2.0 * ENTROPY_SCALE)))
    norm_ground = max(0.0, min(1.0, r["groundedness"] / GROUNDEDNESS_SCALE))
    return min(norm_entropy, max(0.0, min(1.0, r["consistency"])), norm_ground)


SIGNALS = {
    "entropy+consistency (current default)": two_component,
    "entropy+consistency+groundedness (min)": three_component,
    "entropy alone (negated)": lambda r: -r["entropy"],
    "consistency alone": lambda r: r["consistency"],
    "groundedness alone": lambda r: r["groundedness"],
}


def roc_summary(labels, scores):
    """AUC plus the Youden's-J threshold. Label 1 = should be Confident; flagged <=> score < threshold."""
    from sklearn.metrics import roc_curve, roc_auc_score
    if len(set(labels)) < 2:
        return None
    fpr, tpr, thresholds = roc_curve(labels, scores)
    best = int(np.argmax(tpr - fpr))
    return {
        "auc": float(roc_auc_score(labels, scores)),
        "threshold": float(thresholds[best]),
        "tpr": float(tpr[best]),
        "fpr": float(fpr[best]),
    }


def analyze():
    questions = {q["id"]: q for q in load_questions()}
    with open(RAW_FILE, encoding="utf-8") as f:
        records = [json.loads(line) for line in f]

    manual = {}
    if os.path.exists(MANUAL_LABELS_FILE):
        with open(MANUAL_LABELS_FILE, encoding="utf-8") as f:
            manual = json.load(f)["labels"]

    for r in records:
        q = questions[r["id"]]
        r["type"] = q["type"]
        r["auto_outcome"] = judge(q, r["answer"])
        r["outcome"] = manual.get(f"{r['id']}|{r['condition']}", r["auto_outcome"])
        r["is_correct"] = int(r["outcome"] in ("correct", "correct_abstain"))
        r["is_answerable"] = int(q["type"] == "answerable")
        r["score_2c"] = round(two_component(r), 4)
        r["score_3c"] = round(three_component(r), 4)
        if q["type"] == "answerable":
            r["evidence_retrieved"] = int(any(s in r["retrieved_paras"] for s in q["src"]))
            r["evidence_used"] = int(any(s in r["used_paras"] for s in q["src"]))

    summary = {"settings": {"top_k": TOP_K, "keep_k": KEEP_K, "entropy_scale": ENTROPY_SCALE,
                            "groundedness_scale": GROUNDEDNESS_SCALE, "seed": SEED},
               "conditions": {}}

    for condition, _ in CONDITIONS:
        rows = [r for r in records if r["condition"] == condition]
        if not rows:
            continue
        ans = [r for r in rows if r["type"] == "answerable"]
        una = [r for r in rows if r["type"] == "unanswerable"]
        outcomes = {}
        for r in rows:
            outcomes[r["outcome"]] = outcomes.get(r["outcome"], 0) + 1

        group_means = {}
        for outcome in ("correct", "wrong", "false_abstain", "correct_abstain", "hedged", "fabrication"):
            g = [r for r in rows if r["outcome"] == outcome]
            if g:
                group_means[outcome] = {
                    "n": len(g),
                    "entropy": float(np.mean([r["entropy"] for r in g])),
                    "consistency": float(np.mean([r["consistency"] for r in g])),
                    "groundedness": float(np.mean([r["groundedness"] for r in g])),
                    "score_2c": float(np.mean([r["score_2c"] for r in g])),
                    "score_3c": float(np.mean([r["score_3c"] for r in g])),
                }

        signals = {}
        for name, fn in SIGNALS.items():
            scores = [fn(r) for r in rows]
            signals[name] = {
                # Is the answer actually right (correct answer, or correct refusal)?
                # This is the label docs/ARCHITECTURE.md §3 specifies.
                "vs_correctness": roc_summary([r["is_correct"] for r in rows], scores),
                # Was the question answerable from the corpus? (the label scheme used by
                # eval_calibration.py; reported for comparison with that run only)
                "vs_answerability": roc_summary([r["is_answerable"] for r in rows], scores),
            }

        summary["conditions"][condition] = {
            "n": len(rows),
            "outcomes": outcomes,
            "accuracy_answerable": float(np.mean([r["is_correct"] for r in ans])),
            "abstention_rate_unanswerable": float(np.mean([r["is_correct"] for r in una])),
            "overall_correct": float(np.mean([r["is_correct"] for r in rows])),
            "evidence_retrieved_rate": float(np.mean([r["evidence_retrieved"] for r in ans])),
            "evidence_used_rate": float(np.mean([r["evidence_used"] for r in ans])),
            "mean_context_words": float(np.mean([r["context_words"] for r in rows])),
            "mean_seconds": float(np.mean([r["seconds"] for r in rows])),
            "median_entropy_incorrect": float(np.median([r["entropy"] for r in rows if not r["is_correct"]] or [0.0])),
            "group_means": group_means,
            "signals": signals,
        }

    # Flag-rate comparison, following docs/ARCHITECTURE.md §3: pick the threshold on the
    # BASELINE only, freeze it, apply it unchanged to both conditions.
    flag = {}
    base = summary["conditions"].get("baseline")
    for key, label in (("score_2c", "entropy+consistency (current default)"),
                       ("score_3c", "entropy+consistency+groundedness (min)")):
        thresholds = {"frozen_0.82": FROZEN_THRESHOLD}
        if base and base["signals"][label]["vs_correctness"]:
            thresholds["calibrated_on_baseline"] = base["signals"][label]["vs_correctness"]["threshold"]
        flag[key] = {}
        for tname, t in thresholds.items():
            flag[key][tname] = {"threshold": t}
            for condition, _ in CONDITIONS:
                rows = [r for r in records if r["condition"] == condition]
                if not rows:
                    continue
                flagged = [r for r in rows if r[key] < t]
                wrong = [r for r in rows if not r["is_correct"]]
                flag[key][tname][condition] = {
                    "flag_rate": len(flagged) / len(rows),
                    "wrong_answers_caught": sum(1 for r in wrong if r[key] < t),
                    "wrong_answers_total": len(wrong),
                    "correct_answers_flagged": sum(1 for r in flagged if r["is_correct"]),
                }
    summary["flag_rates"] = flag

    with open(RESULTS_JSON, "w", encoding="utf-8") as f:
        json.dump({"summary": summary, "records": records}, f, indent=2)
    write_markdown(summary)
    print(open(RESULTS_MD, encoding="utf-8").read())


def write_markdown(summary):
    out = ["# News-article calibration results", "",
           "**Corpus**: one Indian Express article published 2026-10-11 (after the model's training cutoff), 14 paragraph chunks.  ",
           "**Questions**: 60 answerable + 40 unanswerable (`data/eval/chennai_metro_qa.json`).  ",
           f"**Settings**: top_k={TOP_K}, keep_k={KEEP_K}, entropy_scale={ENTROPY_SCALE}, groundedness_scale={GROUNDEDNESS_SCALE}.  ",
           "**Model**: Qwen2.5-1.5B-Instruct, fp16.", "",
           "Answerable questions are judged by keyword match against the gold answer. All answers to "
           "unanswerable questions were read and labelled by hand (`data/eval/chennai_metro_manual_labels.json`): "
           "a refusal counts as correct only if it does not also assert a specific answer. *Hedged* means the "
           "answer asserts a specific value first and then says the text does not give one, counted as incorrect. "
           "Thresholds are picked and evaluated on the same 100 questions, so the true/false positive rates "
           "below are optimistic.", ""]

    out += ["## What the model did", "",
            "| Condition | Correct | Wrong | False refusal | Correct refusal | Hedged | Fabrication | Accuracy (answerable) | Refusal rate (unanswerable) | Evidence kept | Context words | s/question |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for name, c in summary["conditions"].items():
        o = c["outcomes"]
        out.append(f"| {name} | {o.get('correct', 0)} | {o.get('wrong', 0)} | {o.get('false_abstain', 0)} | "
                   f"{o.get('correct_abstain', 0)} | {o.get('hedged', 0)} | {o.get('fabrication', 0)} | {c['accuracy_answerable']:.2f} | "
                   f"{c['abstention_rate_unanswerable']:.2f} | {c['evidence_used_rate']:.2f} | "
                   f"{c['mean_context_words']:.0f} | {c['mean_seconds']:.1f} |")

    for name, c in summary["conditions"].items():
        out += ["", f"## Mean scores by outcome ({name})", "",
                "| Outcome | n | Entropy | Consistency | Groundedness | 2-component score | 3-component score |",
                "|---|---|---|---|---|---|---|"]
        for outcome, g in c["group_means"].items():
            out.append(f"| {outcome} | {g['n']} | {g['entropy']:.4f} | {g['consistency']:.4f} | "
                       f"{g['groundedness']:.4f} | {g['score_2c']:.4f} | {g['score_3c']:.4f} |")

        out += ["", f"## How well each signal separates right from wrong ({name})", "",
                "| Signal | AUC vs correctness | Youden threshold | TPR | FPR | AUC vs answerability |",
                "|---|---|---|---|---|---|"]
        for sname, s in c["signals"].items():
            a, b = s["vs_correctness"], s["vs_answerability"]
            if a is None:
                continue
            out.append(f"| {sname} | {a['auc']:.4f} | {a['threshold']:.4f} | {a['tpr']:.2f} | {a['fpr']:.2f} | "
                       f"{b['auc']:.4f} |" if b else f"| {sname} | {a['auc']:.4f} | {a['threshold']:.4f} | {a['tpr']:.2f} | {a['fpr']:.2f} | n/a |")

    out += ["", "## Flag rate, baseline vs pruned (threshold fixed before comparing)", "",
            "| Score | Threshold | Condition | Flag rate | Wrong answers caught | Correct answers flagged |",
            "|---|---|---|---|---|---|"]
    for key, by_threshold in summary["flag_rates"].items():
        for tname, entry in by_threshold.items():
            for condition, _ in CONDITIONS:
                if condition not in entry:
                    continue
                e = entry[condition]
                out.append(f"| {key} | {tname} ({entry['threshold']:.4f}) | {condition} | {e['flag_rate']:.2f} | "
                           f"{e['wrong_answers_caught']}/{e['wrong_answers_total']} | {e['correct_answers_flagged']} |")

    with open(RESULTS_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    if "--analyze" not in sys.argv:
        collect()
    analyze()
