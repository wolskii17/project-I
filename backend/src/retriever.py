"""
Stage 3: Dense Retrieval
Retrieves top-N most similar chunks using the FAISS index.
"""

import numpy as np
from src.embedder import get_embedder

def retrieve(query: str, index, chunks: list[str], top_k: int = 10, model = None) -> tuple[list[str], list[float]]:
    """
    Retrieves top_k candidate chunks matching the query string.
    Returns (retrieved_chunks, cosine_scores).
    """
    if not query.strip() or not chunks:
        return [], []
    
    if model is None:
        model = get_embedder()
    
    query_vec = model.encode([query], normalize_embeddings=True)
    query_vec = np.array(query_vec, dtype="float32")
    
    k = min(top_k, len(chunks))
    scores, indices = index.search(query_vec, k)
    
    matched_chunks = [chunks[idx] for idx in indices[0] if idx != -1]
    matched_scores = [float(score) for score in scores[0] if score != -1]
    
    return matched_chunks, matched_scores
