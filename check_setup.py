"""Run after setup: python check_setup.py   (add --offline to skip the LLM call)"""
import sys


def step(name, action) -> bool:
    try:
        print(f"[ OK ] {name}: {action()}")
        return True
    except (Exception, SystemExit) as error:
        print(f"[FAIL] {name}: {error}")
        return False


def python_version():
    if sys.version_info < (3, 11):
        raise RuntimeError(f"you have {sys.version.split()[0]}, but 3.11 or newer is needed")
    return sys.version.split()[0]


def packages():
    import fastapi, langchain, langchain_openai, mcp, openai, qdrant_client  # noqa: F401
    return "installed"


def documents():
    from aikit.documents import chunk_documents, load_documents
    docs = load_documents()
    return f"{len(docs)} files, {len(chunk_documents(docs))} chunks"


def search():
    from aikit.config import setting
    from aikit.documents import chunk_documents, load_documents
    from aikit.embeddings import get_embedder
    from aikit.vector_store import VectorStore, connect
    store = VectorStore(connect(memory=True), "setup_check", get_embedder())
    store.rebuild(chunk_documents(load_documents()))
    hit = store.search("How much attendance do I need to sit the exam?")[0]
    return f"{setting('EMBEDDING_PROVIDER', 'fastembed')} works, best match is {hit['source']}"


def llm():
    from aikit.llm import get_client
    client, model = get_client()
    reply = client.chat.completions.create(model=model, messages=[{"role": "user", "content": "Reply with the word ready."}])
    return f"{model} replied {(reply.choices[0].message.content or '').strip()[:40]!r}"


if __name__ == "__main__":
    print("The search step downloads a small model the first time. That can take a few minutes.\n")
    checks = [("Python", python_version), ("Packages", packages), ("Documents", documents), ("Search", search)]
    if "--offline" not in sys.argv:
        checks.append(("LLM", llm))
    results = [step(name, action) for name, action in checks]
    print("\nAll good. Open week01_llm_calls/README.md." if all(results)
          else "\nSomething failed. Look it up in TROUBLESHOOTING.md.")
    sys.exit(0 if all(results) else 1)
