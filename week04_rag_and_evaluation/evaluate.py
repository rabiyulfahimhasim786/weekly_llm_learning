"""Measures your RAG on the 20 questions in data/eval/questions.json.

  python -m week04_rag_and_evaluation.evaluate             search only: free, no LLM
  python -m week04_rag_and_evaluation.evaluate --answers   also grade answers: 20 LLM calls
  add --solution to use solution.py instead of your starter.py
"""
import importlib
import json
import sys
import time

from aikit.config import EVAL_FILE
from aikit.documents import chunk_documents, load_documents
from aikit.embeddings import get_embedder
from aikit.vector_store import VectorStore, connect

CHUNK_SETTINGS = [(250, 40), (500, 80), (1000, 150)]


def make_search(size: int, overlap: int):
    store = VectorStore(connect(memory=True), "evaluation", get_embedder())
    count = store.rebuild(chunk_documents(load_documents(), size, overlap))
    return store.search, count


def main() -> None:
    target = "solution" if "--solution" in sys.argv else "starter"
    work = importlib.import_module(f"week04_rag_and_evaluation.{target}")
    questions = json.loads(EVAL_FILE.read_text(encoding="utf-8"))

    print("SEARCH: how often the text with the answer is found")
    print(f"{'chunk size':>10} {'chunks':>7} {'top 1':>7} {'top 2':>7} {'top 4':>7}")
    for size, overlap in CHUNK_SETTINGS:
        search, count = make_search(size, overlap)
        rates = [work.hit_rate(questions, search, k) for k in (1, 2, 4)]
        print(f"{size:>10} {count:>7} " + " ".join(f"{rate:>7.0%}" for rate in rates))

    if "--answers" not in sys.argv:
        print("\nAdd --answers to grade the LLM's answers too.")
        return

    from aikit.llm import get_client

    client, model = get_client()
    search, _ = make_search(500, 80)
    correct = failed = 0
    print(f"\nANSWERS from {model}")
    for q in questions:
        try:
            result = work.answer(client, model, q["question"], search)
        except Exception as error:  # one failed request should not lose the whole run
            failed += 1
            print(f"ERROR {q['id']:>2}. {q['question']} -> {error}")
        else:
            ok = work.grade(q, result)
            correct += ok
            print(f"{'ok   ' if ok else 'WRONG'} {q['id']:>2}. {q['question']}")
            if not ok:
                print(f"         expected {q['must_mention']} from {q['source']}, got: {result['answer'][:150]}")
        time.sleep(3)  # free models limit how fast you can ask
    print(f"\nCorrect: {correct}/{len(questions)}, failed requests: {failed}. Write the score in PROGRESS.md.")


if __name__ == "__main__":
    main()
