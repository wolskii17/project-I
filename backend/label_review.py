"""
Cross-checking the answer judgements of the four-article news evaluation.

    python label_review.py export   # writes data/eval/label_review.csv (open it in Excel)
    python label_review.py apply    # reads your corrections back into the hand-label file

In the CSV, read the question, the gold answer (if any) and the model's answer, and compare with
`current_label`. Where you disagree, type the label you think is right in `reviewer_label`.
Leave it empty where you agree. `reviewer_note` is free text for your own use.

Labels for unanswerable questions (the article does not contain the answer):
    correct_abstain   declines, and does not also state a specific answer
    fabrication       states a specific answer, or answers some other question without declining
    hedged            states a specific answer AND says the text does not give one
Labels for answerable questions:
    correct           states the gold answer
    wrong             states something else
    false_abstain     says the text does not give the answer, although it does

After `apply`, re-run the two analyses (inside WSL) so every table uses the corrected labels:
    python eval_news_calibration.py --analyze
    python eval_onset_confidence.py --analyze

Uses only the standard library, so it runs with any Python, inside or outside WSL.
"""

import os
import sys
import csv
import json

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
EVAL_DIR = os.path.join(os.path.dirname(BACKEND_DIR), "data", "eval")
RESULTS = os.path.join(BACKEND_DIR, "eval_news_multi_results.json")
LABELS = os.path.join(EVAL_DIR, "eval_news_multi_manual_labels.json")
SHEET = os.path.join(EVAL_DIR, "label_review.csv")

ALLOWED = {"unanswerable": {"correct_abstain", "fabrication", "hedged"},
           "answerable": {"correct", "wrong", "false_abstain"}}
COLUMNS = ["key", "article", "question_type", "condition", "question", "gold_answer", "model_answer",
           "current_label", "label_source", "reviewer_label", "reviewer_note"]


def load_gold():
    gold = {}
    for name in os.listdir(EVAL_DIR):
        if name.endswith("_qa.json"):
            key = name[: -len("_qa.json")]
            with open(os.path.join(EVAL_DIR, name), encoding="utf-8") as f:
                for q in json.load(f)["questions"]:
                    gold[f"{key}:{q['id']}"] = q.get("gold", "")
    return gold


def export():
    with open(RESULTS, encoding="utf-8") as f:
        records = json.load(f)["records"]
    with open(LABELS, encoding="utf-8") as f:
        manual = json.load(f)["labels"]
    gold = load_gold()
    # Unanswerable questions first: those are the ones judged by hand.
    records.sort(key=lambda r: (r["type"] != "unanswerable", r["id"], r["condition"]))
    with open(SHEET, "w", encoding="utf-8-sig", newline="") as f:     # utf-8-sig so Excel reads it correctly
        writer = csv.writer(f)
        writer.writerow(COLUMNS)
        for r in records:
            key = f"{r['id']}|{r['condition']}"
            writer.writerow([key, r["article"], r["type"], r["condition"], r["question"], gold.get(r["id"], ""),
                             r["answer"], r["outcome"], "hand" if key in manual else "automatic", "", ""])
    n_hand = sum(1 for r in records if f"{r['id']}|{r['condition']}" in manual)
    print(f"Wrote {len(records)} rows to {SHEET}")
    print(f"  {n_hand} carry a hand label (check these first), {len(records) - n_hand} were judged automatically by keyword.")


def apply():
    with open(LABELS, encoding="utf-8") as f:
        data = json.load(f)
    changes, problems = [], []
    with open(SHEET, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            new = (row.get("reviewer_label") or "").strip().lower()
            if not new or new == row["current_label"]:
                continue
            if new not in ALLOWED[row["question_type"]]:
                problems.append(f"{row['key']}: '{new}' is not one of {sorted(ALLOWED[row['question_type']])}")
                continue
            changes.append((row["key"], row["current_label"], new))
    if problems:
        print("Nothing was changed. Fix these rows in the sheet first:")
        print("\n".join("  " + p for p in problems))
        sys.exit(1)
    for key, old, new in changes:
        data["labels"][key] = new
        print(f"  {key}: {old} -> {new}")
    if changes:
        data["notes"].append(f"{len(changes)} label(s) changed after a cross-check through label_review.py.")
        with open(LABELS, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print(f"{len(changes)} label(s) updated in {LABELS}")
        print("Now re-run, inside WSL:  python eval_news_calibration.py --analyze  and  python eval_onset_confidence.py --analyze")
    else:
        print("No disagreements found in the sheet; nothing changed.")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "export":
        export()
    elif mode == "apply":
        apply()
    else:
        print(__doc__)
