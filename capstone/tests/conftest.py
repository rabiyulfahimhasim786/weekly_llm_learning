"""Runs the real API and the real MCP server, with a pretend LLM and a temporary database."""
import os
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

with socket.socket() as s:
    s.bind(("127.0.0.1", 0))
    PORT = s.getsockname()[1]

folder = Path(tempfile.mkdtemp(prefix="capstone_tests_"))
# Set before the capstone is imported. These win over the values in .env.
os.environ.update(
    DATABASE_URL=f"sqlite:///{(folder / 'test.db').as_posix()}",
    MCP_PORT=str(PORT), JWT_SECRET="test-secret-" * 4, EMBEDDING_PROVIDER="hash",
    QDRANT_URL="", DEMO_PASSWORD="test-password", QUESTIONS_PER_MINUTE="10",
)

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from langchain_core.language_models.chat_models import BaseChatModel  # noqa: E402
from langchain_core.messages import AIMessage  # noqa: E402
from langchain_core.outputs import ChatGeneration, ChatResult  # noqa: E402

from capstone import main  # noqa: E402
from capstone.database import prepare_database  # noqa: E402


class ScriptedModel(BaseChatModel):
    """Replies with a fixed list of messages and records what it was sent."""
    replies: list = []
    seen: list = []

    @property
    def _llm_type(self):
        return "scripted"

    def bind_tools(self, tools, **kwargs):
        return self

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        self.seen.append(messages)
        return ChatResult(generations=[ChatGeneration(message=self.replies.pop(0))])


@pytest.fixture(scope="session")
def mcp_server():
    root = Path(__file__).resolve().parents[2]
    prepare_database()  # before the server starts, so only one program creates the tables
    process = subprocess.Popen([sys.executable, "-m", "capstone.mcp_server"], cwd=root)
    for _ in range(60):
        assert process.poll() is None, "The MCP server stopped. Read its error above."
        with socket.socket() as s:
            if s.connect_ex(("127.0.0.1", PORT)) == 0:
                break
        time.sleep(0.5)
    else:
        raise RuntimeError("The MCP server did not start")
    yield
    process.terminate()
    process.wait()


@pytest.fixture
def model():
    return ScriptedModel(replies=[], seen=[])


@pytest.fixture
def api(mcp_server, model, monkeypatch):
    monkeypatch.setattr(main, "make_model", lambda: model)
    main.recent_questions.clear()
    with TestClient(main.app) as client:
        yield client


@pytest.fixture
def headers(api):
    def log_in(username):
        token = api.post("/login", json={"username": username, "password": "test-password"}).json()["token"]
        return {"Authorization": f"Bearer {token}"}
    return log_in


def wants(tool, **arguments):
    return AIMessage("", tool_calls=[{"name": tool, "args": arguments, "id": "1", "type": "tool_call"}])
