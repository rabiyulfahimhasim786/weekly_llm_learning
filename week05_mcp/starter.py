"""Week 5: publish college tools with MCP, so that any AI app can use them.

Fill in each TODO, then run:   python check.py 5
Start your server:             python -m week05_mcp.starter
Call it from a 2nd window:     python -m week05_mcp.client
"""
from mcp.server.fastmcp import FastMCP

from week02_tools_and_agents import college_tools

mcp = FastMCP("college-server", host="127.0.0.1", port=8002)


@mcp.tool()
def student_details(student_id: int) -> dict:
    """Get a student's name and department."""
    return college_tools.get_student(student_id)


# TODO 1: add a tool attendance_details(student_id), using college_tools.get_attendance.

# TODO 2: add a tool exam_eligibility(student_id). Return {"eligible": bool, "percentage": float}.
# Eligible means at least 75. Pass on the error if the student does not exist.
# The rule lives in code, so the model never does the arithmetic.

# TODO 3: add a resource with the address "college://attendance-policy" that returns the text of
# attendance.md. Hint: @mcp.resource("college://...") and POLICY_DIR from aikit.config.


if __name__ == "__main__":
    print("MCP server on http://127.0.0.1:8002/mcp  (Ctrl+C to stop)")
    mcp.run(transport="streamable-http")
