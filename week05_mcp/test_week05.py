import asyncio
import json

from aikit.testing import load

work = load("week05_mcp")


def call(name, student_id):
    result = asyncio.run(work.mcp.call_tool(name, {"student_id": student_id}))
    content = result[0] if isinstance(result, tuple) else result
    return json.loads(content[0].text)


def test_1_and_2_tools_are_listed_with_descriptions():
    tools = {t.name: t.description for t in asyncio.run(work.mcp.list_tools())}
    assert {"student_details", "attendance_details", "exam_eligibility"} <= set(tools)
    assert all(tools.values()), "Every tool needs a docstring: the model reads it"


def test_1_attendance():
    assert call("attendance_details", 101)["percentage"] == 85


def test_2_eligibility():
    assert call("exam_eligibility", 101)["eligible"] is True
    assert call("exam_eligibility", 102)["eligible"] is False
    assert "error" in call("exam_eligibility", 999)


def test_3_policy_resource():
    contents = asyncio.run(work.mcp.read_resource("college://attendance-policy"))
    assert "75%" in list(contents)[0].content
