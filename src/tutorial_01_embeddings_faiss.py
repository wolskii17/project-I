import os
# Must be set BEFORE importing torch or faiss on Windows
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
os.environ["MKL_THREADING_LAYER"] = "GNU"

from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

corpus = [
    "The Eiffel Tower is located in Paris, France.",
    "Mount Everest is the tallest mountain above sea level.",
    "Python is a popular programming language for machine learning.",
    "The Great Wall of China is visible from low Earth orbit under ideal conditions.",
    "FAISS is a library for efficient similarity search developed by Meta.",
    "The mitochondria is the powerhouse of the cell.",
    "PyTorch and TensorFlow are the two most widely used deep learning frameworks.",
]

model = SentenceTransformer("all-MiniLM-L6-v2", device="cpu")

embeddings = model.encode(corpus, convert_to_numpy=True, normalize_embeddings=True).astype(np.float32)

index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(embeddings)

query = "Where is the Eiffel Tower?"
query_vec = model.encode([query], convert_to_numpy=True, normalize_embeddings=True).astype(np.float32)

k = 3
scores, indices = index.search(query_vec, k)

print(f"\nQuery: {query}")
print(f"Top-{k} results:")
for rank, (idx, score) in enumerate(zip(indices[0], scores[0]), start=1):
    print(f"  {rank}. (score={score:.4f}) {corpus[idx]}")