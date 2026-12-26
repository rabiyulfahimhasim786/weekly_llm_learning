import pytest

from aikit.documents import load_documents
from aikit.embeddings import HashEmbedder
from aikit.testing import load

work = load("week03_embeddings")


def test_1_chunks_overlap_and_cover_the_text():
    assert work.chunk_text("abcdefghij", size=4, overlap=1) == ["abcd", "defg", "ghij"]
    assert work.chunk_text("abc", size=10, overlap=2) == ["abc"]
    assert work.chunk_text("", size=10, overlap=2) == []


def test_1_rejects_an_endless_loop():
    with pytest.raises(ValueError):
        work.chunk_text("abc", size=5, overlap=5)


def test_2_cosine():
    assert work.cosine([1, 0], [2, 0]) == pytest.approx(1)
    assert work.cosine([1, 0], [0, 3]) == pytest.approx(0)
    assert work.cosine([0, 0], [1, 1]) == 0


def test_3_index_keeps_the_source():
    index = work.build_index(load_documents(), HashEmbedder())
    assert len(index) > 15
    assert {item["source"] for item in index} == set(load_documents())
    assert len(index[0]["vector"]) == HashEmbedder.size


def test_4_search_returns_the_best_first():
    embedder = HashEmbedder()
    index = work.build_index(load_documents(), embedder)
    hits = work.search("library books borrow undergraduate", index, embedder, k=3)
    assert len(hits) == 3 and hits[0]["source"] == "library.md"
    assert hits[0]["score"] >= hits[1]["score"] >= hits[2]["score"]
