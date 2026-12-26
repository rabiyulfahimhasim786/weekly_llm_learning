"""Week 7: protect the assistant.

Fill in each TODO, then run:   python check.py 7
The capstone uses the same ideas: capstone/auth.py, mcp_server.py and assistant.py
"""


def can_read_student(user: dict | None, student_id: int) -> bool:
    """TODO 1: user is None (not logged in) or {"role": "student" or "staff", "student_id": ...}.
    Staff may read anyone. A student may read only their own record. Everyone else: False.
    Start from "no" and list what is allowed, so that a new role gets nothing by default."""
    raise NotImplementedError("TODO 1: write can_read_student()")


def protect(tool, user: dict | None):
    """TODO 2: return a new function f(student_id) that checks can_read_student() first.
    If it is not allowed, return {"error": "Not allowed"} WITHOUT calling the tool."""
    raise NotImplementedError("TODO 2: write protect()")


def mark_untrusted(text: str, source: str) -> str:
    """TODO 3: label document text as data:
    <document source="fees.md">
    ...text...
    </document>
    First replace every "<" in the text with "&lt;", or a document could contain
    "</document>" and pretend that its label has ended."""
    raise NotImplementedError("TODO 3: write mark_untrusted()")


def redact(text: str) -> str:
    """TODO 4: hide secrets before writing to a log. Replace with [hidden]:
      - API keys: "sk-" followed by 10 or more letters, digits, "-" or "_"
      - login tokens: the part after "Bearer "
    Hint: re.sub()"""
    raise NotImplementedError("TODO 4: write redact()")
