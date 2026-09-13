"""
Document Loaders for IGP-RAG
Extracts plain text from .txt, .docx, and .pdf files so any of the three
can be indexed the same way as pasted raw text (Pipeline.index_documents
just wants a list[str]).
"""

import io
import os
from pypdf import PdfReader
from docx import Document

SUPPORTED_EXTENSIONS = {".txt", ".pdf", ".docx"}


def extract_text(data: bytes, filename: str) -> str:
    """
    Extracts text from raw file bytes, dispatching on the filename's extension.
    Raises ValueError for unsupported extensions.
    """
    ext = os.path.splitext(filename)[1].lower()

    if ext == ".txt":
        return data.decode("utf-8", errors="ignore")

    if ext == ".pdf":
        reader = PdfReader(io.BytesIO(data))
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    if ext == ".docx":
        doc = Document(io.BytesIO(data))
        return "\n".join(p.text for p in doc.paragraphs)

    raise ValueError(
        f"Unsupported file type '{ext}' for '{filename}'. "
        f"Supported types: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
    )


def extract_text_from_path(path: str) -> str:
    """
    Reads a file from disk and extracts its text, dispatching on extension.
    """
    with open(path, "rb") as f:
        data = f.read()
    return extract_text(data, os.path.basename(path))
