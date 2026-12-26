"""The same search in Qdrant, a real vector database. Compare its results with yours.

Run: python -m week03_embeddings.with_qdrant
"""
from aikit.documents import chunk_documents, load_documents
from aikit.embeddings import get_embedder
from aikit.vector_store import VectorStore, connect
from week03_embeddings.starter import QUESTIONS


def main() -> None:
    store = VectorStore(connect(), "week03_policies", get_embedder())
    print(store.rebuild(chunk_documents(load_documents())), "chunks stored")
    for question in QUESTIONS:
        best = store.search(question, k=1)[0]
        print(f"{best['score']:.3f}  {best['source']:20} {question}")


if __name__ == "__main__":
    main()
