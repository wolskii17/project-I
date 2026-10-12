"""
Two follow-up confidence measures, tested on the runs already saved by eval_news_calibration.py
(backend/eval_news_multi_raw.jsonl). Nothing is regenerated, so the hand labels still apply.

1. Answer-start decisiveness (Paper A's quantity). Rebuild the exact final prompt for each saved
   run (kept chunks + question), do ONE forward pass, and take the entropy of the next-token
   distribution on the raw logits (no temperature). This is what the pruner measures per chunk
   (pruner._next_token_confidence), measured here on the whole context the generator answered
   from. "Context information gain" is that entropy with no context minus with the kept context.

2. A trained probe (Paper B's approach). A logistic regression over four fixed features
   (token entropy, consistency, answer-start decisiveness, context information gain), trained on
   baseline runs only. Every question is scored by a probe that never saw that question.

3. The score the pipeline adopted on 2026-10-12: ENTROPY_WEIGHT x normalised answer-start
   entropy (pruner's prompt wording) + the rest x consistency. Shown for every weight, and with
   a calibrate-on-some-questions, test-on-the-rest check of how much of the rise survives.

    python eval_onset_confidence.py            # ~10 min on the 3050 Ti, then analyse
    python eval_onset_confidence.py --analyze  # seconds: analyse the saved measurements
"""

import os
import sys
import json
import math
import numpy as np
import eval_news_calibration as e

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
OUT = "eval_news_multi"
ONSET_FILE = os.path.join(BACKEND_DIR, f"{OUT}_onset.jsonl")
RESULTS_MD = os.path.join(BACKEND_DIR, "eval_onset_results.md")

# The generator's own instruction (generator.generate_with_confidence); keep the two in step.
INSTRUCTION = (
    "You are a helpful and factual AI assistant. Answer the question directly using the provided context. "
    "Give only the final answer, in one or two sentences. Do not describe the steps you are taking, explain "
    "your reasoning process, or perform any calculation the question did not explicitly ask for.\n\n"
)

# "gen" = the generator's prompt, named as the primary measure before any results were seen.
# "igp" = the pruner's prompt wording, reported as a sensitivity check.
WORDINGS = {"gen": "generator's prompt (primary)", "igp": "pruner's prompt wording (sensitivity check)"}
# The adopted score's settings; keep in step with generator.py (ENTROPY_WEIGHT and the defaults
# of generate_with_confidence).
ADOPTED_WEIGHT = 0.7
ADOPTED_SCALE = 1.66
ADOPTED_THRESHOLD = 0.67

PROBE_FEATURES = ["token entropy", "consistency", "answer-start decisiveness", "context information gain"]


def generator_prompt(question, chunks):
    block = "\n\n".join(chunks) if chunks else "No supporting context retrieved."
    return f"{INSTRUCTION}Context:\n{block}\n\nQuestion: {question}\nAnswer:"


def pruner_prompt(question, chunks):
    return f"Context: {' '.join(chunks)}\n\nQuestion: {question}\nAnswer:" if chunks else f"Question: {question}\nAnswer:"


# -----------------------------------------------------------------------------
# Step 1: measurement (GPU)
# -----------------------------------------------------------------------------
def collect():
    import torch
    from src.generator import get_generator

    paragraphs, _ = e.load_corpus(e.ALL_ARTICLES)
    with open(e.paths(OUT)["raw"], encoding="utf-8") as f:
        runs = [json.loads(line) for line in f]
    model, tokenizer = get_generator()

    @torch.no_grad()
    def onset(prompt):
        inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1536).to(model.device)
        log_probs = torch.log_softmax(model(**inputs).logits[0, -1, :].float(), dim=-1)
        probs = log_probs.exp()
        return {"entropy": round(float(-(probs * log_probs).sum()), 4), "top_prob": round(float(probs.max()), 4)}

    no_context = {}
    with open(ONSET_FILE, "w", encoding="utf-8") as out:
        for n, r in enumerate(runs):
            q = r["question"]
            chunks = [paragraphs[i] for i in r["used_paras"]]
            if q not in no_context:
                no_context[q] = {"gen": onset(generator_prompt(q, [])), "igp": onset(pruner_prompt(q, []))}
            record = {"id": r["id"], "condition": r["condition"],
                      "gen": onset(generator_prompt(q, chunks)), "igp": onset(pruner_prompt(q, chunks)),
                      "gen_none": no_context[q]["gen"], "igp_none": no_context[q]["igp"]}
            out.write(json.dumps(record) + "\n")
            if n % 48 == 0:
                print(n, r["id"], r["condition"], record["gen"], flush=True)


# -----------------------------------------------------------------------------
# Step 2: analysis (no GPU)
# -----------------------------------------------------------------------------
def paired(base, pruned):
    d = np.array(pruned) - np.array(base)
    se = d.std(ddof=1) / math.sqrt(len(d))
    return {"baseline": float(np.mean(base)), "pruned": float(np.mean(pruned)), "change": float(d.mean()),
            "se": float(se), "t": float(d.mean() / se), "pruned_higher": float(np.mean(d > 0))}


def held_out_flags(scores, correct, split):
    """Threshold by Youden's J on the calibration split of the baseline; flag rates on the test split."""
    from sklearn.metrics import roc_curve
    cal = split == "calibration"
    fpr, tpr, thresholds = roc_curve(correct["baseline"][cal], scores["baseline"][cal])
    threshold = float(thresholds[int(np.argmax(tpr - fpr))])
    out = {"threshold": threshold}
    for c in ("baseline", "pruned"):
        flagged = scores[c][~cal] < threshold
        wrong = correct[c][~cal] == 0
        out[c] = {"flag_rate": float(flagged.mean()), "wrong_caught": int((flagged & wrong).sum()),
                  "wrong_total": int(wrong.sum()), "correct_flagged": int((flagged & ~wrong).sum()),
                  "correct_total": int((~wrong).sum())}
    return out


def analyze():
    from sklearn.metrics import roc_auc_score
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import make_pipeline

    with open(e.paths(OUT)["json"], encoding="utf-8") as f:
        R = {(r["id"], r["condition"]): r for r in json.load(f)["records"]}
    with open(ONSET_FILE, encoding="utf-8") as f:
        O = {(o["id"], o["condition"]): o for o in (json.loads(line) for line in f)}
    assert set(R) == set(O), "onset measurements do not match the saved runs; re-run without --analyze"

    ids = sorted({k[0] for k in R})
    conditions = ("baseline", "pruned")
    correct = {c: np.array([R[(i, c)]["is_correct"] for i in ids]) for c in conditions}
    split = np.array([R[(i, "baseline")]["split"] for i in ids])
    kinds = {"all": np.ones(len(ids), bool),
             "answerable": np.array([R[(i, "baseline")]["type"] == "answerable" for i in ids])}
    kinds["unanswerable"] = ~kinds["answerable"]

    def summarise(scores):
        return {"auc": {c: float(roc_auc_score(correct[c], scores[c])) for c in conditions},
                "paired": {k: paired(scores["baseline"][m], scores["pruned"][m]) for k, m in kinds.items()},
                "flags": held_out_flags(scores, correct, split)}

    results = {"measures": {}, "probes": {}}
    for w in WORDINGS:
        decisiveness = {c: np.array([-O[(i, c)][w]["entropy"] for i in ids]) for c in conditions}
        gain = {c: np.array([O[(i, c)][w + "_none"]["entropy"] - O[(i, c)][w]["entropy"] for i in ids]) for c in conditions}
        results["measures"][f"Answer-start decisiveness, {WORDINGS[w]}"] = summarise(decisiveness)
        results["measures"][f"Context information gain, {WORDINGS[w]}"] = summarise(gain)

        X = {c: np.column_stack([[R[(i, c)]["entropy"] for i in ids], [R[(i, c)]["consistency"] for i in ids],
                                 decisiveness[c], gain[c]]) for c in conditions}
        predicted = {c: np.zeros(len(ids)) for c in conditions}
        repeats = 20
        for seed in range(repeats):
            folds = np.random.RandomState(seed).permutation(len(ids)) % 5
            for fold in range(5):
                train, test = folds != fold, folds == fold
                probe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
                probe.fit(X["baseline"][train], correct["baseline"][train])
                for c in conditions:
                    predicted[c][test] += probe.predict_proba(X[c][test])[:, 1] / repeats
        summary = summarise(predicted)
        full = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(X["baseline"], correct["baseline"])
        summary["weights"] = dict(zip(PROBE_FEATURES, [float(w_) for w_ in full[-1].coef_[0]]))
        results["probes"][f"Probe using the {WORDINGS[w]}"] = summary

    # ---- 3. the adopted score, every weight, and a calibrate-then-test check
    start = {w: {c: np.array([O[(i, c)][w]["entropy"] for i in ids]) for c in conditions} for w in WORDINGS}
    consistency = {c: np.clip([R[(i, c)]["consistency"] for i in ids], 0, 1) for c in conditions}
    token_entropy = {c: np.array([R[(i, c)]["entropy"] for i in ids]) for c in conditions}

    def blend(entropy, weight, scale):
        return {c: weight * np.clip(1 - entropy[c] / (2 * scale), 0, 1) + (1 - weight) * consistency[c] for c in conditions}

    results["sweep"] = {f"{w:.1f}": summarise(blend(start["igp"], w, ADOPTED_SCALE)) for w in np.arange(0, 1.01, 0.1)}
    adopted = blend(start["igp"], ADOPTED_WEIGHT, ADOPTED_SCALE)
    test = split == "test"
    adopted_flags = {}
    for c in conditions:
        flagged = adopted[c][test] < ADOPTED_THRESHOLD
        wrong = correct[c][test] == 0
        adopted_flags[c] = (float(flagged.mean()), int((flagged & wrong).sum()), int(wrong.sum()),
                            int((flagged & ~wrong).sum()), int((~wrong).sum()))

    # Choose the entropy formula and the weight on four fifths of the questions, measure the rise
    # on the remaining fifth, and repeat over many random splits.
    formulas = {"whole-answer token entropy": token_entropy, "answer-start entropy, generator's prompt": start["gen"],
                "answer-start entropy, pruner's wording": start["igp"]}
    configs = [(name, round(0.1 * k, 1)) for name in formulas for k in range(11)]

    def t_stat(d):
        return d.mean() / (d.std(ddof=1) / math.sqrt(len(d)))

    def scored(config, train):
        entropy = formulas[config[0]]
        scale = float(np.median(entropy["baseline"][train & (correct["baseline"] == 0)]))
        return blend(entropy, config[1], scale)

    criteria = {
        "separating right from wrong on the baseline (the goal the threshold calibration uses)":
            lambda s, m: roc_auc_score(correct["baseline"][m], s["baseline"][m]),
        "largest rise under pruning": lambda s, m: t_stat((s["pruned"] - s["baseline"])[m]),
    }
    results["cross_validated"] = {}
    for crit_name, crit in criteria.items():
        picks, ts, highs = {}, [], []
        for rep in range(40):
            folds = np.random.RandomState(rep).permutation(len(ids)) % 5
            dz = np.zeros(len(ids))
            for fold in range(5):
                train, held = folds != fold, folds == fold
                best = max(configs, key=lambda cfg: crit(scored(cfg, train), train))
                picks[best] = picks.get(best, 0) + 1
                s = scored(best, train)
                d = s["pruned"] - s["baseline"]
                dz[held] = d[held] / d[train].std(ddof=1)        # puts differently-scaled folds on one scale
            ts.append(t_stat(dz))
            highs.append(float(np.mean(dz > 0)))
        top = sorted(picks.items(), key=lambda kv: -kv[1])[:3]
        results["cross_validated"][crit_name] = {
            "chosen": "; ".join(f"{k[0]}, weight {k[1]:.1f} ({100 * v / 200:.0f}% of splits)" for k, v in top),
            "t": float(np.mean(ts)), "t_min": float(min(ts)), "t_max": float(max(ts)), "higher": float(np.mean(highs))}

    old = {c: np.array([R[(i, c)]["score_2c"] for i in ids]) for c in conditions}
    results["measures"]["Original score (entropy + consistency), for reference"] = summarise(old)
    actual = {k: (float(correct["baseline"][m].mean()), float(correct["pruned"][m].mean())) for k, m in kinds.items()}

    out = ["# Follow-up confidence measures on the four-article news set", "",
           f"{len(ids)} questions, each run without and with pruning. Measured on the saved runs of "
           f"`eval_news_calibration.py`; no answers were regenerated.", "",
           "Share of answers actually correct, baseline to pruned: "
           + ", ".join(f"{k} {a:.3f} to {b:.3f}" for k, (a, b) in actual.items()) + ".", ""]

    def table(title, block, value_name):
        rows = ["", f"## {title}", "",
                f"| Measure | Questions | {value_name}, baseline | {value_name}, pruned | Change (t) | Pruned higher on | AUC vs correctness (baseline / pruned) | Held-out flag rate (baseline / pruned) |",
                "|---|---|---|---|---|---|---|---|"]
        for name, s in block.items():
            for k, p in s["paired"].items():
                rows.append(f"| {name} | {k} | {p['baseline']:+.3f} | {p['pruned']:+.3f} | {p['change']:+.4f} (t = {p['t']:+.1f}) | "
                            f"{100 * p['pruned_higher']:.0f}% | {s['auc']['baseline']:.3f} / {s['auc']['pruned']:.3f} | "
                            f"{100 * s['flags']['baseline']['flag_rate']:.0f}% / {100 * s['flags']['pruned']['flag_rate']:.0f}% |")
        return rows

    out += table("1. Answer-start decisiveness (higher = more decisive)", results["measures"], "Mean")
    out += table("2. Trained probe (output = predicted probability the answer is correct)", results["probes"], "Mean")
    out += ["", "Probe weights on standardised features (fit on all baseline runs, for reading only):", ""]
    for name, s in results["probes"].items():
        out.append(f"- {name}: " + ", ".join(f"{f} {w:+.2f}" for f, w in s["weights"].items()))
    out += ["", "## 3. The adopted score: weight x answer-start entropy part + (1 - weight) x consistency", "",
            f"Pruner's prompt wording, entropy scale {ADOPTED_SCALE}. The pipeline uses weight {ADOPTED_WEIGHT} and threshold "
            f"{ADOPTED_THRESHOLD}. The weight was chosen by looking at this table, i.e. on the same questions it is reported on.", "",
            "| Weight on entropy | Mean, baseline | Mean, pruned | Change (t), all 288 | Pruned higher on | AUC vs correctness (baseline / pruned) | Held-out flag rate (baseline / pruned) |",
            "|---|---|---|---|---|---|---|"]
    for w, s in results["sweep"].items():
        p = s["paired"]["all"]
        mark = " (adopted)" if abs(float(w) - ADOPTED_WEIGHT) < 1e-9 else ""
        out.append(f"| {w}{mark} | {p['baseline']:.3f} | {p['pruned']:.3f} | {p['change']:+.4f} (t = {p['t']:+.1f}) | "
                   f"{100 * p['pruned_higher']:.0f}% | {s['auc']['baseline']:.3f} / {s['auc']['pruned']:.3f} | "
                   f"{100 * s['flags']['baseline']['flag_rate']:.0f}% / {100 * s['flags']['pruned']['flag_rate']:.0f}% |")
    out += ["", f"At the adopted weight and the pipeline's threshold of {ADOPTED_THRESHOLD}, on the {int(test.sum())} test-split questions: "
            + "; ".join(f"{c}: flagged {100 * a:.0f}%, wrong answers caught {b}/{n}, correct answers flagged {d}/{m}"
                        for c, (a, b, n, d, m) in adopted_flags.items()) + ".", "",
            "Calibrate-then-test check (formula and weight chosen on four fifths of the questions, rise measured on the other fifth, 40 random splits):", ""]
    for crit_name, cv in results["cross_validated"].items():
        out.append(f"- Chosen for {crit_name}: {cv['chosen']}. Rise on the unseen questions: t = {cv['t']:+.2f} "
                   f"(range {cv['t_min']:+.1f} to {cv['t_max']:+.1f}), pruned higher on {100 * cv['higher']:.0f}%.")
    out += ["", "Held-out flag rate: threshold picked by Youden's J on the calibration split of the baseline run, "
            "applied unchanged to both conditions on the test split. |t| above about 2 is statistically significant; "
            "several measures are compared here, so a single t near 2 is weak evidence."]

    with open(RESULTS_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    if "--analyze" not in sys.argv:
        collect()
    analyze()
