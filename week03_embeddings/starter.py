"""Week 3: build a small search engine that works by meaning.

Fill in each TODO, then run:   python check.py 3
Try it on the policies:        python -m week03_embeddings.starter
"""
import math


def chunk_text(text: str, size: int = 500, overlap: int = 80) -> list[str]:
    """TODO 1: split text into pieces of at most `size` characters. Each piece starts
    `overlap` characters before the previous one ended. Return [] for empty text.
    Raise ValueError unless overlap is smaller than size, or the loop would never end."""
    raise NotImplementedError("TODO 1: write chunk_text()")


def cosine(a: list[float], b: list[float]) -> float:
    """TODO 2: cosine similarity = dot(a, b) / (length(a) * length(b)).
    Return 0.0 if either vector has length 0."""
    raise NotImplementedError("TODO 2: write cosine()")


def build_index(documents: dict[str, str], embedder, size: int = 500, overlap: int = 80) -> list[dict]:
    """TODO 3: chunk every document and embed the chunks.
    Return [{"text": ..., "source": filename, "vector": [...]}].
    Hint: embedder.embed(list_of_texts) returns one vector per text."""
    raise NotImplementedError("TODO 3: write build_index()")


def search(question: str, index: list[dict], embedder, k: int = 3) -> list[dict]:
    """TODO 4: embed the question, score every item with cosine(), and return the k best,
    highest first: [{"text": ..., "source": ..., "score": ...}]."""
    raise NotImplementedError("TODO 4: write search()")


QUESTIONS = [
    "What is the minimum attendance?",
    "How often can I skip class and still sit the exam?",
    "When do I have to pay?",
    "I can't afford the full amount right now",
    "How long can I keep a book?",
    "What if I lose a novel I borrowed?",
    "Can my cousin sleep over in my room?",
    "How do I get my marks checked again?",
    "Is there money for students from poor families?",
    "My laptop broke, can I borrow one?",
]

if __name__ == "__main__":
    from aikit.documents import load_documents
    from aikit.embeddings import get_embedder

    embedder = get_embedder()
    index = build_index(load_documents(), embedder)
    print(f"{len(index)} chunks, {len(index[0]['vector'])} numbers per vector")
    for question in QUESTIONS:
        print(f"\n{question}")
        for hit in search(question, index, embedder):
            print(f"  {hit['score']:.3f}  {hit['source']:20} {' '.join(hit['text'].split())[:70]}...")
