"""Turns text into vectors (lists of numbers)."""
import hashlib
import math
import re

from aikit.config import ROOT, setting

STOP_WORDS = set("a an and are as at be by can do does for from how i if in is it my of on or the to what when which who will with you".split())


class FastEmbedder:
    """A real embedding model that runs on your computer. Downloads once into .models."""

    def __init__(self) -> None:
        from fastembed import TextEmbedding

        name = setting("FASTEMBED_MODEL", "BAAI/bge-small-en-v1.5")
        self._model = TextEmbedding(model_name=name, cache_dir=str(ROOT / ".models"))

    def embed(self, texts: list[str]) -> list[list[float]]:
        return [[float(x) for x in vector] for vector in self._model.embed(texts)]


class HashEmbedder:
    """A stand-in that only matches words, not meaning. Used by the tests; needs no download."""

    size = 1024

    def embed(self, texts: list[str]) -> list[list[float]]:
        return [self._one(text) for text in texts]

    def _one(self, text: str) -> list[float]:
        vector = [0.0] * self.size
        for word in re.findall(r"[a-z0-9]+", text.lower()):
            if word in STOP_WORDS:
                continue
            word = word[:-1] if word.endswith("s") and len(word) > 3 else word
            vector[int(hashlib.md5(word.encode()).hexdigest(), 16) % self.size] += 1.0
        length = math.sqrt(sum(x * x for x in vector)) or 1.0
        return [x / length for x in vector]


_cached = {}


def get_embedder():
    """Return the embedder chosen by EMBEDDING_PROVIDER."""
    name = setting("EMBEDDING_PROVIDER", "fastembed").lower()
    if name not in ("fastembed", "hash"):
        raise SystemExit(f"EMBEDDING_PROVIDER must be 'fastembed' or 'hash', not {name!r}.")
    if name not in _cached:
        _cached[name] = FastEmbedder() if name == "fastembed" else HashEmbedder()
    return _cached[name]
