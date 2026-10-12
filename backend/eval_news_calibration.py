"""
Calibration on post-training-cutoff news articles (docs/PROJECT_SPEC.md §5, source 2).

For each article <key>:
    corpus     data/raw/<key>.txt          one paragraph = one chunk (blank-line separated)
    questions  data/eval/<key>_qa.json     answerable (with gold answers) + unanswerable

Two steps, kept separate so the slow GPU part never has to be repeated just to
change how the numbers are analysed:

    python eval_news_calibration.py            # collect (resumes if interrupted), then analyse
    python eval_news_calibration.py --analyze  # re-analyse the already-collected raw results

All four articles are indexed together as one corpus by default. To reproduce the
original single-article run:

    python eval_news_calibration.py --articles chennai_metro --out eval_news

Every question is run under BOTH conditions (baseline = no pruning, treatment = IGP
pruning) with groundedness switched on, so the raw entropy / consistency / groundedness
components are all recorded once and any combination can be scored offline.
"""

import os
import re
import json
import time
import argparse
import numpy as np

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BACKEND_DIR)
RAW_DIR = os.path.join(PROJECT_ROOT, "data", "raw")
EVAL_DIR = os.path.join(PROJECT_ROOT, "data", "eval")

ALL_ARTICLES = ["chennai_metro", "breakfast_scheme", "cricket_t20i", "sitharaman_investment"]

TOP_K = 10
KEEP_K = 3
ENTROPY_SCALE = 0.16        # scale of the original whole-answer-entropy score analysed here (not the pipeline default any more)
GROUNDEDNESS_SCALE = 0.1    # current default
FROZEN_THRESHOLD = 0.82     # threshold of that original score
SEED = 1000
CALIBRATION_EVERY = 5       # every 5th question of each article/type goes to the calibration split (20%)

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


def paths(out):
    return {
        "index_dir": os.path.join(PROJECT_ROOT, "indexes", out),
        "raw": os.path.join(BACKEND_DIR, f"{out}_raw.jsonl"),
        "json": os.path.join(BACKEND_DIR, f"{out}_results.json"),
        "md": os.path.join(BACKEND_DIR, f"{out}_results.md"),
        # Hand-assigned outcomes that override the automatic judge (see the notes inside the file).
        "labels": os.path.join(EVAL_DIR, f"{out}_manual_labels.json"),
    }


def load_corpus(articles):
    """Returns (all paragraphs in order, {article: index of its first paragraph})."""
    paragraphs, offsets = [], {}
    for key in articles:
        with open(os.path.join(RAW_DIR, f"{key}.txt"), encoding="utf-8") as f:
            text = f.read()
        offsets[key] = len(paragraphs)
        # Same whitespace normalisation the chunker applies, so chunks can be matched back
        # to their paragraph number later.
        paragraphs += [" ".join(p.split()) for p in text.split("\n\n") if p.strip()]
    return paragraphs, offsets


def load_questions(articles, offsets):
    """Question ids become '<article>:<id>'; 'src' becomes paragraph numbers in the combined corpus."""
    questions = []
    for key in articles:
        with open(os.path.join(EVAL_DIR, f"{key}_qa.json"), encoding="utf-8") as f:
            for q in json.load(f)["questions"]:
                q = dict(q, article=key, id=f"{key}:{q['id']}")
                if "src" in q:
                    q["src"] = [offsets[key] + s for s in q["src"]]
                questions.append(q)
    return questions


# -----------------------------------------------------------------------------
# Step 1: collection (GPU)
# -----------------------------------------------------------------------------
def collect(articles, out):
    import torch
    from src.pipeline import Pipeline

    P = paths(out)
    paragraphs, offsets = load_corpus(articles)
    questions = load_questions(articles, offsets)
    para_index = {p: i for i, p in enumerate(paragraphs)}
    assert len(para_index) == len(paragraphs), "two paragraphs are identical"

    done = set()
    if os.path.exists(P["raw"]):
        with open(P["raw"], encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                done.add((r["id"], r["condition"]))
        print(f"Resuming: {len(done)} runs already collected.")

    # Own index folder, so running this does not overwrite whatever corpus the demo has indexed.
    os.makedirs(P["index_dir"], exist_ok=True)
    p = Pipeline(
        index_file=os.path.join(P["index_dir"], "faiss.index"),
        chunks_file=os.path.join(P["index_dir"], "chunks.json"),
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
                # "entropy" here is the mean token entropy over the generated answer, which is what
                # the analysis below (and the hand-labelled raw files) mean by it.
                "entropy": res["answer_entropy"],
                "start_entropy": res["entropy"],
                "token_entropies": res.get("token_entropies"),
                "consistency": res["consistency"],
                "groundedness": res["groundedness"],
                "retrieved_paras": [para_index[c] for c in res["retrieved"]],
                "used_paras": [para_index[c] for c in res["pruned"]],
                # IGP score per retrieved chunk when pruning, cosine similarity otherwise.
                "chunk_scores": [round(float(s), 4) for s in res["scores"]],
                "context_words": sum(len(c.split()) for c in res["pruned"]),
                "seconds": round(time.time() - start, 2),
            }
            with open(P["raw"], "a", encoding="utf-8") as f:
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
    # The model sometimes writes "217. 63" or "44, 984" for 217.63 and 44,984.
    text = re.sub(r"(?<=\d)\. (?=\d)", ".", text)
    text = re.sub(r"(?<=\d), (?=\d{3}(?!\d))", ",", text)
    abstained = bool(ABSTAIN_RE.search(text))
    if q["type"] == "answerable":
        if all(re.search(k, text) for k in q["keys"]):
            return "correct"
        return "false_abstain" if abstained else "wrong"
    return "correct_abstain" if abstained else "fabrication"


def norm_entropy(entropy):
    return max(0.0, min(1.0, 1.0 - entropy / (2.0 * ENTROPY_SCALE)))


def two_component(r):
    return 0.5 * norm_entropy(r["entropy"]) + 0.5 * max(0.0, min(1.0, r["consistency"]))


def three_component(r):
    norm_ground = max(0.0, min(1.0, r["groundedness"] / GROUNDEDNESS_SCALE))
    return min(norm_entropy(r["entropy"]), max(0.0, min(1.0, r["consistency"])), norm_ground)


def first_tokens_entropy(n):
    """Mean entropy over only the first n generated tokens, before the answer starts to ramble."""
    def fn(r):
        tokens = r.get("token_entropies") or [r["entropy"]]
        return -float(np.mean(tokens[:n]))
    return fn


SIGNALS = {
    "entropy+consistency (current default)": two_component,
    "entropy+consistency+groundedness (min)": three_component,
    "entropy alone, whole answer (negated)": lambda r: -r["entropy"],
    "entropy alone, first 5 tokens (negated)": first_tokens_entropy(5),
    "entropy alone, first 10 tokens (negated)": first_tokens_entropy(10),
    "entropy alone, first 20 tokens (negated)": first_tokens_entropy(20),
    "consistency alone": lambda r: r["consistency"],
    "groundedness alone": lambda r: r["groundedness"],
}

OUTCOMES = ("correct", "wrong", "false_abstain", "correct_abstain", "hedged", "fabrication")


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


def behaviour(rows):
    """What the model did on a set of runs."""
    ans = [r for r in rows if r["type"] == "answerable"]
    una = [r for r in rows if r["type"] == "unanswerable"]
    wrong = [r for r in rows if not r["is_correct"]]
    return {
        "n": len(rows),
        "outcomes": {o: sum(1 for r in rows if r["outcome"] == o) for o in OUTCOMES},
        "accuracy_answerable": float(np.mean([r["is_correct"] for r in ans])) if ans else None,
        "refusal_rate_unanswerable": float(np.mean([r["is_correct"] for r in una])) if una else None,
        "wrong_total": len(wrong),
        "evidence_used_rate": float(np.mean([r["evidence_used"] for r in ans])) if ans else None,
        "mean_context_words": float(np.mean([r["context_words"] for r in rows])),
        "mean_seconds": float(np.mean([r["seconds"] for r in rows])),
    }


def flag_stats(rows, key, threshold):
    flagged = [r for r in rows if r[key] < threshold]
    wrong = [r for r in rows if not r["is_correct"]]
    return {
        "n": len(rows),
        "flag_rate": len(flagged) / len(rows),
        "wrong_answers_caught": sum(1 for r in wrong if r[key] < threshold),
        "wrong_answers_total": len(wrong),
        "correct_answers_flagged": sum(1 for r in flagged if r["is_correct"]),
        "correct_answers_total": len(rows) - len(wrong),
    }


def analyze(articles, out):
    P = paths(out)
    _, offsets = load_corpus(articles)
    question_list = load_questions(articles, offsets)
    questions = {q["id"]: q for q in question_list}

    # Deterministic 20/80 split: every 5th question of each article/type is a calibration question.
    counters, split = {}, {}
    for q in question_list:
        group = (q["article"], q["type"])
        split[q["id"]] = "calibration" if counters.get(group, 0) % CALIBRATION_EVERY == 0 else "test"
        counters[group] = counters.get(group, 0) + 1

    def full_id(i):   # the first single-article run stored ids without the article prefix
        return i if ":" in i else f"{articles[0]}:{i}"

    with open(P["raw"], encoding="utf-8") as f:
        records = [json.loads(line) for line in f]
    manual = {}
    if os.path.exists(P["labels"]):
        with open(P["labels"], encoding="utf-8") as f:
            manual = {full_id(k.split("|")[0]) + "|" + k.split("|")[1]: v
                      for k, v in json.load(f)["labels"].items()}

    for r in records:
        r["id"] = full_id(r["id"])
        q = questions[r["id"]]
        r["type"] = q["type"]
        r["article"] = q["article"]
        r["pretrain"] = bool(q.get("pretrain"))
        r["split"] = split[r["id"]]
        r["auto_outcome"] = judge(q, r["answer"])
        r["outcome"] = manual.get(f"{r['id']}|{r['condition']}", r["auto_outcome"])
        r["is_correct"] = int(r["outcome"] in ("correct", "correct_abstain"))
        r["is_answerable"] = int(q["type"] == "answerable")
        r["score_2c"] = round(two_component(r), 4)
        r["score_3c"] = round(three_component(r), 4)
        if q["type"] == "answerable":
            r["evidence_retrieved"] = int(any(s in r["retrieved_paras"] for s in q["src"]))
            r["evidence_used"] = int(any(s in r["used_paras"] for s in q["src"]))

    summary = {"settings": {"articles": articles, "top_k": TOP_K, "keep_k": KEEP_K,
                            "entropy_scale": ENTROPY_SCALE, "groundedness_scale": GROUNDEDNESS_SCALE,
                            "seed": SEED, "hand_labelled_runs": len(manual)},
               "conditions": {}}

    for condition, _ in CONDITIONS:
        rows = [r for r in records if r["condition"] == condition]
        if not rows:
            continue
        group_means = {}
        for outcome in OUTCOMES:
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

        post_cutoff = [r for r in rows if not r["pretrain"]]
        signals = {}
        for name, fn in SIGNALS.items():
            signals[name] = {
                # Is the answer actually right (correct answer, or correct refusal)?
                # This is the label docs/ARCHITECTURE.md §3 specifies.
                "vs_correctness": roc_summary([r["is_correct"] for r in rows], [fn(r) for r in rows]),
                # Same, leaving out questions about facts older than the model's training cutoff.
                "vs_correctness_post_cutoff": roc_summary([r["is_correct"] for r in post_cutoff],
                                                          [fn(r) for r in post_cutoff]),
                # Was the question answerable from the corpus? (the label scheme used by
                # eval_calibration.py; reported for comparison with that run only)
                "vs_answerability": roc_summary([r["is_answerable"] for r in rows], [fn(r) for r in rows]),
            }

        summary["conditions"][condition] = {
            "overall": behaviour(rows),
            "post_cutoff_only": behaviour(post_cutoff),
            "by_article": {a: behaviour([r for r in rows if r["article"] == a]) for a in articles},
            "group_means": group_means,
            "signals": signals,
        }

    # Flag-rate comparison, following docs/ARCHITECTURE.md §3: pick the threshold on the
    # calibration split of the BASELINE only, freeze it, apply it unchanged to both
    # conditions on the held-out test split.
    flag = {}
    for key in ("score_2c", "score_3c"):
        calib = [r for r in records if r["condition"] == "baseline" and r["split"] == "calibration"]
        thresholds = {"frozen": FROZEN_THRESHOLD}
        roc = roc_summary([r["is_correct"] for r in calib], [r[key] for r in calib]) if calib else None
        if roc:
            thresholds["calibrated"] = roc["threshold"]
        flag[key] = {"calibration_n": len(calib), "calibration_roc": roc, "thresholds": {}}
        for tname, t in thresholds.items():
            flag[key]["thresholds"][tname] = {"threshold": t}
            for condition, _ in CONDITIONS:
                test = [r for r in records if r["condition"] == condition and r["split"] == "test"]
                if test:
                    flag[key]["thresholds"][tname][condition] = flag_stats(test, key, t)
    summary["flag_rates_test_split"] = flag

    with open(P["json"], "w", encoding="utf-8") as f:
        json.dump({"summary": summary, "records": records}, f, indent=2)
    write_markdown(summary, articles, P)
    print(open(P["md"], encoding="utf-8").read())


def fmt(x, digits=2):
    return "n/a" if x is None else f"{x:.{digits}f}"


def write_markdown(summary, articles, P):
    s = summary["settings"]
    out = ["# News-article calibration results", "",
           f"**Corpus**: {len(articles)} news article(s) published after the model's training cutoff "
           f"({', '.join(articles)}), one chunk per paragraph, indexed together.  ",
           f"**Settings**: top_k={TOP_K}, keep_k={KEEP_K}, entropy_scale={ENTROPY_SCALE}, groundedness_scale={GROUNDEDNESS_SCALE}.  ",
           "**Model**: Qwen2.5-1.5B-Instruct, fp16.", "",
           "Answerable questions are judged by keyword match against the gold answer. For unanswerable "
           "questions a refusal counts as correct only if it does not also assert a specific answer. "
           f"{s['hand_labelled_runs']} answers carry a hand-assigned outcome (`{os.path.relpath(P['labels'], PROJECT_ROOT)}`), "
           "the rest use the automatic judge. *Hedged* means the answer asserts a specific value first and "
           "then says the text does not give one, counted as incorrect.", ""]

    out += ["## What the model did", "",
            "| Condition | Questions | Correct | Wrong | False refusal | Correct refusal | Hedged | Fabrication | Accuracy (answerable) | Refusal rate (unanswerable) | Total wrong | Evidence kept | Context words | s/question |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]

    def row(label, b):
        o = b["outcomes"]
        return (f"| {label} | {b['n']} | {o['correct']} | {o['wrong']} | {o['false_abstain']} | {o['correct_abstain']} | "
                f"{o['hedged']} | {o['fabrication']} | {fmt(b['accuracy_answerable'])} | "
                f"{fmt(b['refusal_rate_unanswerable'])} | {b['wrong_total']} | {fmt(b['evidence_used_rate'])} | "
                f"{b['mean_context_words']:.0f} | {b['mean_seconds']:.1f} |")

    for name, c in summary["conditions"].items():
        out.append(row(f"{name}, all", c["overall"]))
        out.append(row(f"{name}, post-cutoff facts only", c["post_cutoff_only"]))
    for a in articles:
        for name, c in summary["conditions"].items():
            out.append(row(f"{name}, {a}", c["by_article"][a]))

    for name, c in summary["conditions"].items():
        out += ["", f"## Mean scores by outcome ({name})", "",
                "| Outcome | n | Entropy | Consistency | Groundedness | 2-component score | 3-component score |",
                "|---|---|---|---|---|---|---|"]
        for outcome, g in c["group_means"].items():
            out.append(f"| {outcome} | {g['n']} | {g['entropy']:.4f} | {g['consistency']:.4f} | "
                       f"{g['groundedness']:.4f} | {g['score_2c']:.4f} | {g['score_3c']:.4f} |")

        out += ["", f"## How well each signal separates right from wrong ({name}, all questions, in-sample)", "",
                "| Signal | AUC vs correctness | AUC, post-cutoff facts only | Youden threshold | TPR | FPR | AUC vs answerability |",
                "|---|---|---|---|---|---|---|"]
        for sname, sig in c["signals"].items():
            a, pc, b = sig["vs_correctness"], sig["vs_correctness_post_cutoff"], sig["vs_answerability"]
            if a is None:
                continue
            out.append(f"| {sname} | {a['auc']:.4f} | {fmt(pc['auc'] if pc else None, 4)} | {a['threshold']:.4f} | "
                       f"{a['tpr']:.2f} | {a['fpr']:.2f} | {fmt(b['auc'] if b else None, 4)} |")

    out += ["", "## Flag rate on the held-out test split, baseline vs pruned", "",
            "The threshold is picked by Youden's J on the calibration split (every 5th question) of the "
            "baseline run only, then applied unchanged to both conditions on the remaining questions.", "",
            "| Score | Threshold | Condition | Test questions | Flag rate | Wrong answers caught | Correct answers flagged |",
            "|---|---|---|---|---|---|---|"]
    for key, entry in summary["flag_rates_test_split"].items():
        for tname, t in entry["thresholds"].items():
            for condition, _ in CONDITIONS:
                if condition not in t:
                    continue
                e = t[condition]
                out.append(f"| {key} | {tname} ({t['threshold']:.4f}) | {condition} | {e['n']} | {e['flag_rate']:.2f} | "
                           f"{e['wrong_answers_caught']}/{e['wrong_answers_total']} | "
                           f"{e['correct_answers_flagged']}/{e['correct_answers_total']} |")

    with open(P["md"], "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--articles", default=",".join(ALL_ARTICLES),
                        help="comma-separated article keys, indexed together as one corpus")
    parser.add_argument("--out", default="eval_news_multi",
                        help="prefix for the raw/results files and the index folder")
    parser.add_argument("--analyze", action="store_true",
                        help="skip collection, only re-analyse the saved raw results")
    args = parser.parse_args()
    article_keys = [a.strip() for a in args.articles.split(",") if a.strip()]
    if not args.analyze:
        collect(article_keys, args.out)
    analyze(article_keys, args.out)
