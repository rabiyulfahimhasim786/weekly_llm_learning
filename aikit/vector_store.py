"""A small wrapper around Qdrant, a vector database."""
import uuid

from qdrant_client import QdrantClient, models

from aikit.config import ROOT, setting


def connect(memory: bool = False) -> QdrantClient:
    """Use memory, Qdrant Cloud (if QDRANT_URL is set), or a folder on this computer."""
    if memory:
        return QdrantClient(":memory:")
    if setting("QDRANT_URL"):
        return QdrantClient(url=setting("QDRANT_URL"), api_key=setting("QDRANT_API_KEY") or None, timeout=30)
    return QdrantClient(path=str(ROOT / ".qdrant"))


class VectorStore:
    def __init__(self, client: QdrantClient, collection: str, embedder) -> None:
        self.client, self.collection, self.embedder = client, collection, embedder

    def rebuild(self, chunks: list[dict]) -> int:
        """Replace this collection with the given chunks. Only touches this one collection."""
        vectors = self.embedder.embed([c["text"] for c in chunks])
        if self.client.collection_exists(self.collection):
            self.client.delete_collection(self.collection)
        self.client.create_collection(
            self.collection,
            vectors_config=models.VectorParams(size=len(vectors[0]), distance=models.Distance.COSINE),
        )
        points = [
            models.PointStruct(id=str(uuid.uuid4()), vector=v, payload=c) for c, v in zip(chunks, vectors)
        ]
        self.client.upsert(self.collection, points=points, wait=True)
        return len(points)

    def search(self, question: str, k: int = 4) -> list[dict]:
        """Return the k closest chunks, best first: [{"text", "source", "score"}]."""
        vector = self.embedder.embed([question])[0]
        hits = self.client.query_points(self.collection, query=vector, limit=k).points
        return [{**hit.payload, "score": round(hit.score, 4)} for hit in hits]
