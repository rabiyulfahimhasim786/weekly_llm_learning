"""Week 7 solution. Try the starter first."""
import re


def can_read_student(user: dict | None, student_id: int) -> bool:
    if not user:
        return False
    if user["role"] == "staff":
        return True
    return user["role"] == "student" and user["student_id"] == student_id


def protect(tool, user: dict | None):
    def protected(student_id: int) -> dict:
        if not can_read_student(user, student_id):
            return {"error": "Not allowed"}
        return tool(student_id)

    return protected


def mark_untrusted(text: str, source: str) -> str:
    return f'<document source="{source}">\n{text.replace("<", "&lt;")}\n</document>'


def redact(text: str) -> str:
    text = re.sub(r"sk-[\w-]{10,}", "[hidden]", text)
    return re.sub(r"Bearer \S+", "Bearer [hidden]", text)
