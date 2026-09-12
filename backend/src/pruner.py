"""
Stage 4: Evidence Pruning (Core Novelty - Information Gain Pruning)
Scores each candidate passage by how much it increases generator decisiveness
about the ANSWER it would produce (information gain = mean log-prob of a short
draft answer generated with the chunk, minus mean log-prob of a short draft
answer generated with no context at all), then prunes low-utility passages
before the real generation call.

Adapted from Song et al. 2026 (arXiv:2601.17532), single-chunk marginal scoring
per docs/ARCHITECTURE.md §2 (the full paper scores whole passage subsets
together, which is too expensive to reproduce on 4GB VRAM).

IMPORTANT: this scores the model's confidence in an ANSWER IT GENERATES, not
the perplexity of the prompt text itself. Scoring prompt perplexity (e.g. via
`model(**inputs, labels=inputs["input_ids"]).loss`) measures something
different -- how "typical" the context+question text looks to the model --
which does not test whether the chunk actually helped the model decide on an
answer. That distinction is the entire point of Information Gain Pruning, so
don't quietly swap this back to a prompt-loss score.
"""

import torch

@torch.no_grad()
def _generate_draft_logprob(prompt: str, model, tokenizer, max_new_tokens: int = 20) -> float:
    """
    Greedily generates a short draft answer for `prompt` and returns the mean
    per-token log-probability of the GENERATED tokens only (the prompt tokens
    are not scored -- we care how confident the model is in what it produces,
    not how predictable the prompt was).
    """
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024).to(model.device)
    prompt_len = inputs["input_ids"].shape[1]

    outputs = model.generate(
        **inputs,
        max_new_tokens=max_new_tokens,
        do_sample=False,  # greedy, per the documented method -- this is a scoring probe, not the final answer
        return_dict_in_generate=True,
        output_scores=True,
        pad_token_id=tokenizer.pad_token_id if tokenizer.pad_token_id is not None else tokenizer.eos_token_id,
    )

    gen_tokens = outputs.sequences[0][prompt_len:]
    if gen_tokens.numel() == 0 or len(outputs.scores) == 0:
        # Model produced an immediate EOS / empty draft -- treat as maximally uncertain
        return float("-inf")

    # outputs.scores is a tuple of per-step logits, one tensor [1, vocab_size] per generated token
    step_log_probs = []
    for step_idx, step_logits in enumerate(outputs.scores):
        token_id = gen_tokens[step_idx]
        log_probs = torch.log_softmax(step_logits[0], dim=-1)
        step_log_probs.append(log_probs[token_id].item())

    return sum(step_log_probs) / len(step_log_probs)


def score_chunk_igp(chunk: str, question: str, model, tokenizer, max_new_tokens: int = 20) -> float:
    """
    Computes the Information Gain Pruning (IGP) utility score for a single chunk:
        info_gain = conf_chunk - conf_none
    where conf_x is the mean per-token log-probability of a short (~20 token)
    greedy draft answer generated using context x. Higher score means this
    chunk made the generator noticeably more decisive about the answer than
    it was with no evidence at all; a negative score means the chunk actively
    made the model less decisive (a real, useful signal to prune it).
    """
    prompt_with = f"Context: {chunk}\n\nQuestion: {question}\nAnswer:"
    prompt_without = f"Question: {question}\nAnswer:"

    conf_chunk = _generate_draft_logprob(prompt_with, model, tokenizer, max_new_tokens)
    conf_none = _generate_draft_logprob(prompt_without, model, tokenizer, max_new_tokens)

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
    Scores retrieved candidate chunks sequentially (deliberately not batched,
    to keep peak VRAM usage predictable on a 4GB card -- batching the N draft
    generations into one call is a valid future speed optimization, see
    docs/ARCHITECTURE.md §2, but changes memory behavior so it's kept out of
    this first correctness pass).
    Returns (kept_chunks, scored_records), sorted by information gain descending.
    """
    if not chunks:
        return [], []

    # conf_none only depends on the question, not the chunk -- compute it once
    prompt_without = f"Question: {question}\nAnswer:"
    conf_none = _generate_draft_logprob(prompt_without, model, tokenizer)

    eval_candidates = chunks[:max_eval_chunks]
    scored_records = []

    for idx, chunk in enumerate(eval_candidates):
        try:
            prompt_with = f"Context: {chunk}\n\nQuestion: {question}\nAnswer:"
            conf_chunk = _generate_draft_logprob(prompt_with, model, tokenizer)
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
