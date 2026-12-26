"""Loads the practice documents and splits them into chunks."""
from pathlib import Path

from aikit.config import POLICY_DIR


def load_documents(folder: Path = POLICY_DIR) -> dict[str, str]:
    """Return {filename: text} for every .md file in the folder."""
    return {p.name: p.read_text(encoding="utf-8") for p in sorted(folder.glob("*.md"))}


def chunk_text(text: str, size: int = 500, overlap: int = 80) -> list[str]:
    """Split text into chunks of at most `size` characters, cutting at a space where possible."""
    if size <= 0 or not 0 <= overlap < size:
        raise ValueError("size must be positive and overlap must be smaller than size")
    text = " ".join(text.split())
    chunks, start = [], 0
    while start < len(text):
        end = min(start + size, len(text))
        if end < len(text):
            space = text.rfind(" ", start + overlap + 1, end)
            if space != -1:
                end = space
        chunks.append(text[start:end].strip())
        if end == len(text):
            break
        start = end - overlap
    return chunks


def chunk_documents(documents: dict[str, str], size: int = 500, overlap: int = 80) -> list[dict]:
    """Return [{"text": ..., "source": filename}] for all documents."""
    return [
        {"text": chunk, "source": name}
        for name, text in documents.items()
        for chunk in chunk_text(text, size, overlap)
    ]
