"""Pretend LLM used by the checks, so they are free and give the same result every time."""
import importlib
import json
import os
from types import SimpleNamespace


def load(week: str):
    """Load the learner's starter.py, or solution.py when --solution is used."""
    return importlib.import_module(f"{week}.{os.getenv('KIT_TARGET', 'starter')}")


def text_reply(text):
    return SimpleNamespace(content=text, tool_calls=None, role="assistant")


def tool_reply(name, arguments, call_id="call_1"):
    arguments = arguments if isinstance(arguments, str) else json.dumps(arguments)
    call = SimpleNamespace(id=call_id, type="function", function=SimpleNamespace(name=name, arguments=arguments))
    return SimpleNamespace(content=None, tool_calls=[call], role="assistant")


class FakeClient:
    """Acts like OpenAI(): returns the scripted replies in order and records each request."""

    def __init__(self, *replies):
        self.replies, self.requests = list(replies), []
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    def _create(self, **request):
        self.requests.append({**request, "messages": list(request["messages"])})
        assert self.replies, "Your code called the LLM more times than expected"
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        reply = text_reply(reply) if isinstance(reply, str) else reply
        return SimpleNamespace(choices=[SimpleNamespace(message=reply)])
