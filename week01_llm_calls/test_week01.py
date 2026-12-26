import httpx
import openai
import pytest

from aikit.testing import FakeClient, load

work = load("week01_llm_calls")
GOOD = '{"answer": "A credit measures workload.", "key_points": ["workload"], "confidence": "high"}'


def test_1_schema_rejects_unknown_confidence():
    assert set(work.StudyAnswer.model_fields) == {"answer", "key_points", "confidence"}
    with pytest.raises(ValueError):
        work.StudyAnswer(answer="a", key_points=[], confidence="certain")


def test_2_ask_returns_the_text():
    client = FakeClient("Hello")
    assert work.ask(client, "m", "Hi?") == "Hello", "ask() must RETURN the text"
    messages = client.requests[0]["messages"]
    assert [m["role"] for m in messages] == ["system", "user"]
    assert messages[1]["content"] == "Hi?"


def test_3_parse_handles_fences_and_bad_text():
    assert work.parse_answer(f"Sure!\n```json\n{GOOD}\n```").confidence == "high"
    for bad in ("no json here", '{"answer": "only this"}'):
        with pytest.raises(ValueError):
            work.parse_answer(bad)


def test_4_retries_after_bad_json():
    client = FakeClient("oops", GOOD)
    assert work.ask_structured(client, "m", "q", wait=0).answer.startswith("A credit")
    assert len(client.requests) == 2


def test_4_retries_after_a_dropped_connection():
    dropped = openai.APIConnectionError(request=httpx.Request("POST", "http://test"))
    assert work.ask_structured(FakeClient(dropped, GOOD), "m", "q", wait=0).confidence == "high"


def test_4_gives_up_with_a_clear_error():
    client = FakeClient("bad", "bad", "bad")
    with pytest.raises(RuntimeError):
        work.ask_structured(client, "m", "q", attempts=3, wait=0)
    assert len(client.requests) == 3


def test_4_does_not_retry_a_wrong_key():
    response = httpx.Response(401, request=httpx.Request("POST", "http://test"))
    client = FakeClient(openai.AuthenticationError("wrong key", response=response, body=None))
    with pytest.raises(openai.AuthenticationError):
        work.ask_structured(client, "m", "q", wait=0)
    assert len(client.requests) == 1
