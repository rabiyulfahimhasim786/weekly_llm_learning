"""Week 3 solution. Try the starter first."""
import math


def chunk_text(text: str, size: int = 500, overlap: int = 80) -> list[str]:
    if not 0 <= overlap < size:
        raise ValueError("overlap must be smaller than size")
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start : start + size])
        if start + size >= len(text):
            break
        start += size - overlap
    return chunks


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    lengths = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return dot / lengths if lengths else 0.0


def build_index(documents: dict[str, str], embedder, size: int = 500, overlap: int = 80) -> list[dict]:
    index = [
        {"text": chunk, "source": name}
        for name, text in documents.items()
        for chunk in chunk_text(text, size, overlap)
    ]
    vectors = embedder.embed([item["text"] for item in index])
    return [{**item, "vector": vector} for item, vector in zip(index, vectors)]


def search(question: str, index: list[dict], embedder, k: int = 3) -> list[dict]:
    question_vector = embedder.embed([question])[0]
    scored = [
        {"text": item["text"], "source": item["source"], "score": cosine(question_vector, item["vector"])}
        for item in index
    ]
    return sorted(scored, key=lambda hit: hit["score"], reverse=True)[:k]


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
