"""
Where the time goes: seconds per pipeline stage, and peak GPU memory, for three contexts.

The main evaluation records only the total seconds per question. This script times the
stages separately on a sample of its questions (every 12th, 24 in all), on the same index:

    retrieval            embedding the question and searching the FAISS index
    pruning              Information Gain Pruning: 11 forward passes for 10 retrieved chunks
    generation           the confidence reading plus two sampled answers of up to 150 tokens,
                         from (a) all 10 chunks, (b) the top 3 by similarity, (c) the 3 IGP keeps

It also records the peak GPU memory PyTorch allocated during each generation.

    python eval_stage_timing.py            # GPU, about 12 minutes
    python eval_stage_timing.py --analyze  # no GPU: rewrites eval_stage_timing_results.md

The first question is run once beforehand and thrown away, so that one-off start-up costs
(loading the embedding model, CUDA warm-up) are not counted.
"""

import os
import json
import time
import argparse

import eval_news_calibration as e

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
OUT = "eval_news_multi"
RAW = os.path.join(BACKEND_DIR, "eval_stage_timing_raw.json")
RESULTS_MD = os.path.join(BACKEND_DIR, "eval_stage_timing_results.md")
EVERY = 12


def collect():
    import torch
    from src.pipeline import Pipeline
    from src.retriever import retrieve
    from src.pruner import prune_chunks
    from src.generator import get_generator, generate_with_confidence

    P = e.paths(OUT)
    _, offsets = e.load_corpus(e.ALL_ARTICLES)
    questions = e.load_questions(e.ALL_ARTICLES, offsets)[::EVERY]
    p = Pipeline(index_file=os.path.join(P["index_dir"], "faiss.index"),
                 chunks_file=os.path.join(P["index_dir"], "chunks.json"))
    model, tokenizer = get_generator(p.generator_model_name)
    count_tokens = lambda chunks: sum(len(tokenizer(c, add_special_tokens=False)["input_ids"]) for c in chunks)

    def timed(fn):
        torch.cuda.synchronize()
        start = time.perf_counter()
        out = fn()
        torch.cuda.synchronize()
        return out, time.perf_counter() - start

    def one(q, seed):
        (retrieved, _), t_retrieve = timed(lambda: retrieve(q["question"], p.index, p.chunks, top_k=e.TOP_K))
        (kept, _), t_prune = timed(lambda: prune_chunks(retrieved, q["question"], model, tokenizer,
                                                        keep_top_k=e.KEEP_K, max_eval_chunks=len(retrieved)))
        row = {"id": q["id"], "retrieve_s": t_retrieve, "prune_s": t_prune, "generate": {}}
        for name, context in (("baseline", retrieved), ("sim3", retrieved[:e.KEEP_K]), ("pruned", kept)):
            torch.manual_seed(seed)
            torch.cuda.reset_peak_memory_stats()
            res, t_gen = timed(lambda: generate_with_confidence(q["question"], context, model, tokenizer))
            row["generate"][name] = {
                "seconds": t_gen,
                "peak_mb": torch.cuda.max_memory_allocated() / 2 ** 20,
                "context_tokens": count_tokens(context),
                "context_words": sum(len(c.split()) for c in context),
                "answer_tokens": len(tokenizer(res["answer"], add_special_tokens=False)["input_ids"])
                                 + len(tokenizer(res["sample2"], add_special_tokens=False)["input_ids"]),
            }
        return row

    one(questions[0], 0)                       # warm-up, not recorded
    rows = []
    for i, q in enumerate(questions):
        rows.append(one(q, e.SEED + i))
        g = rows[-1]["generate"]
        print(f"[{i + 1}/{len(questions)}] {q['id']} retrieve {rows[-1]['retrieve_s']:.3f}s prune {rows[-1]['prune_s']:.2f}s "
              f"generate {g['baseline']['seconds']:.1f} / {g['sim3']['seconds']:.1f} / {g['pruned']['seconds']:.1f}s", flush=True)
    with open(RAW, "w", encoding="utf-8") as f:
        json.dump({"model_weights_mb": torch.cuda.memory_allocated() / 2 ** 20, "rows": rows}, f, indent=1)


def analyze():
    with open(RAW, encoding="utf-8") as f:
        data = json.load(f)
    rows = data["rows"]
    mean = lambda xs: sum(xs) / len(xs)
    names = [("baseline", "All 10 chunks"), ("sim3", "Top 3 by similarity"), ("pruned", "Top 3 by IGP")]
    g = lambda name, key: mean([r["generate"][name][key] for r in rows])
    retrieve_s, prune_s = mean([r["retrieve_s"] for r in rows]), mean([r["prune_s"] for r in rows])
    lines = [
        "# Time per pipeline stage and peak GPU memory",
        "",
        f"Means over {len(rows)} questions (every {EVERY}th question of the news evaluation), RTX 3050 Ti 4 GB, "
        "Qwen2.5-1.5B-Instruct in fp16. Generation is the confidence reading plus two sampled answers of up to "
        "150 tokens each. Pruning is paid only in the IGP column. Collected by `eval_stage_timing.py`.",
        "",
        "| | " + " | ".join(label for _, label in names) + " |",
        "|---|---|---|---|",
        "| Retrieval (s) | " + " | ".join(f"{retrieve_s:.3f}" for _ in names) + " |",
        "| Pruning (s) | 0 | 0 | " + f"{prune_s:.2f} |",
        "| Generation and confidence (s) | " + " | ".join(f"{g(n, 'seconds'):.2f}" for n, _ in names) + " |",
        "| **Total (s)** | " + " | ".join(
            f"**{retrieve_s + (prune_s if n == 'pruned' else 0) + g(n, 'seconds'):.2f}**" for n, _ in names) + " |",
        "| Context given to the generator (tokens) | " + " | ".join(f"{g(n, 'context_tokens'):.0f}" for n, _ in names) + " |",
        "| Context given to the generator (words) | " + " | ".join(f"{g(n, 'context_words'):.0f}" for n, _ in names) + " |",
        "| Tokens generated (two answers) | " + " | ".join(f"{g(n, 'answer_tokens'):.0f}" for n, _ in names) + " |",
        "| Peak GPU memory during generation (MB) | " + " | ".join(f"{g(n, 'peak_mb'):.0f}" for n, _ in names) + " |",
        "",
        f"Model weights alone occupy {data['model_weights_mb']:.0f} MB. Peak memory is what PyTorch allocated, "
        "which is lower than the figure `nvidia-smi` shows for the whole process.",
    ]
    with open(RESULTS_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--analyze", action="store_true")
    args = parser.parse_args()
    if not args.analyze:
        collect()
    analyze()
