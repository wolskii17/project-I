"""
Stage 4: Evidence Pruning (Core Novelty - Information Gain Pruning)
Scores each candidate passage by how much it increases generator decisiveness
(information gain = log_prob(with context) - log_prob(without context)),
then prunes low-utility passages before generation.
"""

import torch

def score_chunk_igp(chunk: str, question: str, model, tokenizer) -> float:
    """
    Computes the Information Gain Pruning (IGP) utility score for a single chunk:
    Gain = log_prob(question with chunk) - log_prob(question without chunk)
    Higher score indicates the chunk improves model decisiveness/utility.
    """
    prompt_with = f"Context: {chunk}\n\nQuestion: {question}\nAnswer:"
    prompt_without = f"Question: {question}\nAnswer:"
    
    def compute_log_prob(prompt: str) -> float:
        inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024).to(model.device)
        with torch.no_grad():
            outputs = model(**inputs, labels=inputs["input_ids"])
            # outputs.loss is mean cross-entropy; negative loss corresponds to mean log-likelihood
            return -float(outputs.loss.item())
    
    lp_with = compute_log_prob(prompt_with)
    lp_without = compute_log_prob(prompt_without)
    
    return lp_with - lp_without

def prune_chunks(
    chunks: list[str], 
    question: str, 
    model, 
    tokenizer, 
    keep_top_k: int = 3,
    max_eval_chunks: int = 10
) -> tuple[list[str], list[dict]]:
    """
    Scores retrieved candidate chunks sequentially to preserve 4GB VRAM.
    Returns (pruned_kept_chunks, scored_records) sorted by information gain.
    """
    if not chunks:
        return [], []
    
    # Cap candidate set to avoid long sequential latency on low VRAM
    eval_candidates = chunks[:max_eval_chunks]
    scored_records = []
    
    for idx, chunk in enumerate(eval_candidates):
        try:
            score = score_chunk_igp(chunk, question, model, tokenizer)
        except Exception as e:
            # Fallback neutral score if unexpected tensor error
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
