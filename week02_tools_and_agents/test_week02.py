import json

from aikit.testing import FakeClient, load, tool_reply

work = load("week02_tools_and_agents")


def test_1_runs_a_tool():
    assert work.run_tool("get_attendance", '{"student_id": 101}') == {"percentage": 85.0}


def test_1_model_mistakes_become_errors_not_crashes():
    for name, arguments in [("delete_everything", "{}"), ("get_student", "{broken"), ("get_student", '{"id": 1}')]:
        assert "error" in work.run_tool(name, arguments)


def test_2_answers_directly_without_tools():
    result = work.run_agent(FakeClient("Hello!"), "m", "Hi")
    assert result["answer"] == "Hello!" and result["trace"] == []


def test_2_sends_the_tool_result_back():
    client = FakeClient(tool_reply("get_attendance", {"student_id": 101}, "abc"), "It is 85%.")
    result = work.run_agent(client, "m", "Attendance for 101?")
    assert result["answer"] == "It is 85%."
    assert result["trace"][0]["tool"] == "get_attendance"
    assert client.requests[0]["tools"], "Pass tools=TOOL_SCHEMAS to the model"
    assistant, tool = client.requests[1]["messages"][-2:]
    assert assistant["role"] == "assistant" and assistant["tool_calls"], "Add the assistant's tool request to messages"
    assert tool["role"] == "tool" and tool["tool_call_id"] == "abc"
    assert json.loads(tool["content"]) == {"percentage": 85.0}


def test_2_stops_at_the_limit():
    client = FakeClient(*[tool_reply("get_student", {"student_id": 101})] * 3)
    assert "Stopped" in work.run_agent(client, "m", "Loop", max_steps=3)["answer"]
    assert len(client.requests) == 3
