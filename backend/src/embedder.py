"""
Stage 2: Embedding & Indexing
Generates dense vector embeddings using sentence-transformers and builds FAISS index.
"""

import os
import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

_EMBED_MODEL = None

def get_embedder(model_name: str = "all-MiniLM-L6-v2") -> SentenceTransformer:
    global _EMBED_MODEL
    if _EMBED_MODEL is None:
        _EMBED_MODEL = SentenceTransformer(model_name)
    return _EMBED_MODEL

def build_index(chunks: list[str], model: SentenceTransformer = None):
    """
    Encodes chunks into dense embeddings and adds them to a FAISS L2/InnerProduct index.
    Returns (index, embeddings_matrix).
    """
    if not chunks:
        raise ValueError("Cannot build index from empty chunks list.")
    
    if model is None:
        model = get_embedder()
    
    embeddings = model.encode(chunks, show_progress_bar=False, normalize_embeddings=True)
    embeddings = np.array(embeddings, dtype="float32")
    
    dimension = embeddings.shape[1]
    # Using IndexFlatIP since embeddings are normalized, inner product is equivalent to cosine similarity
    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)
    return index, embeddings

def save_index(index, chunks: list[str], index_file: str, chunks_file: str):
    """
    Persists FAISS index and corresponding chunks to disk.
    """
    os.makedirs(os.path.dirname(os.path.abspath(index_file)), exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(chunks_file)), exist_ok=True)
    
    faiss.write_index(index, index_file)
    with open(chunks_file, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)

def load_index(index_file: str, chunks_file: str):
    """
    Loads FAISS index and corresponding text chunks from disk.
    """
    if not os.path.exists(index_file) or not os.path.exists(chunks_file):
        raise FileNotFoundError(f"Index or chunks file not found: {index_file}, {chunks_file}")
    
    index = faiss.read_index(index_file)
    with open(chunks_file, "r", encoding="utf-8") as f:
        chunks = json.load(f)
    return index, chunks

def get_embeddings_for_chunks(chunks: list[str], model: SentenceTransformer = None) -> np.ndarray:
    """
    Encodes chunks into normalized dense embeddings for UI inspection and 2D visualization.
    """
    if not chunks:
        return np.empty((0, 384), dtype="float32")
    if model is None:
        model = get_embedder()
    embeddings = model.encode(chunks, show_progress_bar=False, normalize_embeddings=True)
    return np.array(embeddings, dtype="float32")
