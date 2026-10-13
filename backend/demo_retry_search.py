"""
Finds demo questions on which the retry can turn a Not confident answer into a Confident one.
DEMO ONLY: it reads backend/demo_extra_questions.json, which is not part of the evaluation.

No answers are generated, so this is quick (about 1.5 s per question). For each question it
retrieves 10 chunks, ranks them by information gain exactly as the pipeline does, and reads
the answer-start entropy of the first 3, 6, 9 and 10 ranked chunks: the contexts of the first
answer and of each press of "Retry with more evidence". None of this involves sampling.

The score is 0.7 * (1 - entropy / 6.6) + 0.3 * consistency, flagged below 0.85. So from the
entropy alone one can work out how well the two sampled answers would have to agree
(consistency) for an attempt to be Confident:

    needed = (0.85 - 0.7 * (1 - entropy / 6.6)) / 0.3

A question is a candidate when the first answer needs 0.97 or more (it will almost always
be Not confident) and some retry step needs 0.88 or less (it will usually be Confident).

    python demo_retry_search.py           # GPU: writes demo_retry_search.jsonl, prints the candidates
    python demo_retry_search.py --report  # no GPU: prints the candidates from the saved file
"""

import os
import json
import argparse

from eval_news_calibration import TOP_K, KEEP_K

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
QUESTIONS = os.path.join(BACKEND_DIR, "demo_extra_questions.json")
OUT = os.path.join(BACKEND_DIR, "demo_retry_search.jsonl")

ENTROPY_SCALE = 3.3
ENTROPY_WEIGHT = 0.7
THRESHOLD = 0.85
SIZES = [3, 6, 9, 10]          # chunks in the context: first answer, then each retry step
FIRST_NEEDS_AT_LEAST = 0.97
RETRY_NEEDS_AT_MOST = 0.88


def needed_consistency(entropy):
    entropy_part = ENTROPY_WEIGHT * max(0.0, min(1.0, 1.0 - entropy / (2.0 * ENTROPY_SCALE)))
    return (THRESHOLD - entropy_part) / (1.0 - ENTROPY_WEIGHT)


def collect():
    from src.pipeline import Pipeline
    from src.retriever import retrieve
    from src.pruner import prune_chunks
    from src.generator import get_generator, answer_start_entropy

    with open(QUESTIONS, encoding="utf-8") as f:
        questions = json.load(f)["questions"]
    done = set()
    if os.path.exists(OUT):
        with open(OUT, encoding="utf-8") as f:
            done = {json.loads(line)["id"] for line in f if line.strip()}

    p = Pipeline()
    model, tokenizer = get_generator(p.generator_model_name)
    for q in questions:
        if q["id"] in done:
            continue
        retrieved, _ = retrieve(q["question"], p.index, p.chunks, top_k=TOP_K)
        _, records = prune_chunks(retrieved, q["question"], model, tokenizer,
                                  keep_top_k=KEEP_K, max_eval_chunks=len(retrieved))
        ranked = [r["chunk"] for r in records]
        entropies = {str(n): round(answer_start_entropy(q["question"], ranked[:n], model, tokenizer), 4)
                     for n in SIZES}
        with open(OUT, "a", encoding="utf-8") as f:
            f.write(json.dumps({**q, "entropies": entropies}) + "\n")
        print(q["id"], entropies, flush=True)


def report():
    with open(OUT, encoding="utf-8") as f:
        rows = [json.loads(line) for line in f if line.strip()]
    found = []
    for r in rows:
        need = {n: needed_consistency(r["entropies"][str(n)]) for n in SIZES}
        best = min(SIZES[1:], key=lambda n: need[n])
        if need[3] >= FIRST_NEEDS_AT_LEAST and need[best] <= RETRY_NEEDS_AT_MOST:
            found.append((need[best], r, need))
    print(f"{len(found)} of {len(rows)} questions qualify.")
    for _, r, need in sorted(found, key=lambda x: x[0]):
        steps = "  ".join(f"{n} chunks: entropy {r['entropies'][str(n)]:.2f}, needs {need[n]:.2f}" for n in SIZES)
        print(f"extra:{r['id']}  {r['question']}  => {r['gold']}\n    {steps}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", action="store_true", help="only print candidates from the saved readings")
    args = parser.parse_args()
    if not args.report:
        collect()
    report()
