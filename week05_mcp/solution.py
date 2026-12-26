"""Week 5 solution. Try the starter first."""
from mcp.server.fastmcp import FastMCP

from aikit.config import POLICY_DIR
from week02_tools_and_agents import college_tools

mcp = FastMCP("college-server", host="127.0.0.1", port=8002)


@mcp.tool()
def student_details(student_id: int) -> dict:
    """Get a student's name and department."""
    return college_tools.get_student(student_id)


@mcp.tool()
def attendance_details(student_id: int) -> dict:
    """Get a student's attendance percentage."""
    return college_tools.get_attendance(student_id)


@mcp.tool()
def exam_eligibility(student_id: int) -> dict:
    """Check whether a student's attendance (75% or more) allows them to sit the exams."""
    attendance = college_tools.get_attendance(student_id)
    if "error" in attendance:
        return attendance
    return {"eligible": attendance["percentage"] >= 75, "percentage": attendance["percentage"]}


@mcp.resource("college://attendance-policy")
def attendance_policy() -> str:
    """The attendance policy."""
    return (POLICY_DIR / "attendance.md").read_text(encoding="utf-8")


if __name__ == "__main__":
    print("MCP server on http://127.0.0.1:8002/mcp  (Ctrl+C to stop)")
    mcp.run(transport="streamable-http")
