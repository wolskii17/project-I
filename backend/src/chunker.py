"""
Stage 1: Text Chunking
Splits raw text into overlapping word chunks for vector indexing.
"""

def chunk_text(text: str, chunk_size: int = 300, overlap: int = 50) -> list[str]:
    """
    Splits text into sliding-window word chunks with defined overlap.
    """
    if not text or not text.strip():
        return []
    
    words = text.strip().split()
    if len(words) <= chunk_size:
        return [" ".join(words)]
    
    chunks = []
    start = 0
    step = max(1, chunk_size - overlap)
    
    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        if end == len(words):
            break
        start += step
        
    return chunks

def chunk_documents(docs: list[str], chunk_size: int = 300, overlap: int = 50) -> list[str]:
    """
    Chunks a list of full-length documents into a flat list of text chunks.
    """
    all_chunks = []
    for doc in docs:
        all_chunks.extend(chunk_text(doc, chunk_size=chunk_size, overlap=overlap))
    return all_chunks
