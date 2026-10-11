"""
Stage 4: Evidence Pruning (Core Novelty - Information Gain Pruning)
Scores each candidate passage by how much it increases generator decisiveness
about the answer it would produce (information gain = the model's confidence
in its immediate next token with the chunk, minus that same confidence with
no context at all), then prunes low-utility passages before the real
generation call.

Adapted from Song et al. 2026 (arXiv:2601.17532), single-chunk marginal scoring
per docs/ARCHITECTURE.md §2 (the full paper scores whole passage subsets
together, which is too expensive to reproduce on 4GB VRAM).

IMPORTANT: this scores the model's confidence in producing an answer, not
the perplexity of the prompt text itself. Scoring prompt perplexity (e.g. via
`model(**inputs, labels=inputs["input_ids"]).loss`) measures something
different -- how "typical" the context+question text looks to the model --
which does not test whether the chunk actually helped the model decide on an
answer. That distinction is the entire point of Information Gain Pruning, so
don't quietly swap this back to a prompt-loss score.

REVISED 2026-09-16: the original version of this scorer generated a short
(~20 token) greedy draft answer and averaged its per-token log-probability.
That is a mean over a *variable-length* sequence, which structurally rewards
short, generic completions over long, specific ones -- a well-known bias in
likelihood-based scoring. On a real live run, this pruned away the single
chunk actually relevant to a "list the benefits and perks" question, because
a short, fluent refusal ("I don't have enough information") without the
chunk averaged higher per-token confidence than the correct chunk's forced
20-token enumeration of specific, less-common phrases ("Culture Ambassador
Group", "Employee Share Purchase Plan", ...) -- the model was structurally
penalized for correctly reciting real content instead of confidently
declining. Fixed by scoring the entropy of the model's very next-token
distribution instead of averaging over a generated draft's length -- a
single forward pass, agnostic to how long or jargon-heavy the eventual
answer would be, still testing exactly the same thing (does this passage
make the generator more decisive), without the length confound.
"""

import torch

@torch.no_grad()
def _next_token_confidence(prompt: str, model, tokenizer) -> float:
    """
    Single forward pass (no generation). Returns the NEGATIVE Shannon entropy
    of the model's predicted probability distribution over the very next
    token after `prompt` -- how decisively the model has already committed to
    how its answer will begin. Higher (less negative) means more decisive.

    Using entropy of one next-token distribution, rather than the average
    log-probability of a multi-token generated draft, avoids rewarding short
    generic completions over long specific ones purely because they're
    shorter (see module docstring, "REVISED 2026-09-16").
    """
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024).to(model.device)
    outputs = model(**inputs)
    next_token_logits = outputs.logits[0, -1, :]
    # Softmax/log computed in float32: under native fp16 weights the next-token
    # distribution is sharply peaked, so low-probability tokens round to exactly
    # 0.0 in fp16. 1e-12 underflows to 0 in fp16 too (below its subnormal range),
    # so log(0 + 1e-12) == log(0) == -inf there, and 0.0 * -inf == nan, poisoning
    # the whole entropy sum. float32 actually represents 1e-12, so the epsilon
    # does its job.
    probs = torch.softmax(next_token_logits.float(), dim=-1)
    log_probs = torch.log(probs + 1e-12)
    entropy = -(probs * log_probs).sum().item()
    return -entropy


def score_chunk_igp(chunk: str, question: str, model, tokenizer) -> float:
    """
    Computes the Information Gain Pruning (IGP) utility score for a single chunk:
        info_gain = conf_chunk - conf_none
    where conf_x is the model's next-token decisiveness (see
    _next_token_confidence) when about to answer using context x. Higher
    score means this chunk made the generator noticeably more decisive about
    the answer than it was with no evidence at all; a negative score means
    the chunk actively made the model less decisive (a real, useful signal
    to prune it).
    """
    prompt_with = f"Context: {chunk}\n\nQuestion: {question}\nAnswer:"
    prompt_without = f"Question: {question}\nAnswer:"

    conf_chunk = _next_token_confidence(prompt_with, model, tokenizer)
    conf_none = _next_token_confidence(prompt_without, model, tokenizer)

    return conf_chunk - conf_none


def prune_chunks(
    chunks: list[str],
    question: str,
    model,
    tokenizer,
    keep_top_k: int = 3,
    max_eval_chunks: int = 10
) -> tuple[list[str], list[dict]]:
    """
    Scores retrieved candidate chunks sequentially. Each chunk's score is a
    single forward pass (see _next_token_confidence) rather than a multi-token
    generation, so this is cheap even unbatched -- no VRAM-driven need to
    batch it, unlike the original draft-generation version.
    Returns (kept_chunks, scored_records), sorted by information gain descending.
    """
    if not chunks:
        return [], []

    # conf_none only depends on the question, not the chunk -- compute it once
    prompt_without = f"Question: {question}\nAnswer:"
    conf_none = _next_token_confidence(prompt_without, model, tokenizer)

    eval_candidates = chunks[:max_eval_chunks]
    scored_records = []

    for idx, chunk in enumerate(eval_candidates):
        try:
            prompt_with = f"Context: {chunk}\n\nQuestion: {question}\nAnswer:"
            conf_chunk = _next_token_confidence(prompt_with, model, tokenizer)
            score = conf_chunk - conf_none
        except Exception:
            # Fallback neutral score if unexpected tensor error -- keep the
            # pipeline running rather than crashing on one malformed chunk
            score = 0.0

        scored_records.append({
            "chunk": chunk,
            "igp_score": float(score),
            "original_rank": idx + 1
        })

    # Sort descending by Information Gain score
    scored_records.sort(key=lambda x: x["igp_score"], reverse=True)

    k = min(keep_top_k, len(scored_records))
    kept_chunks = [record["chunk"] for record in scored_records[:k]]

    return kept_chunks, scored_records
