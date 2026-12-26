"""Tools for week 6. Reading is safe. Writing changes something, so it needs approval."""
from week02_tools_and_agents import college_tools

SENT_REMINDERS: list[dict] = []


def send_fee_reminder(student_id: int, message: str) -> dict:
    """Pretends to send a message: it only adds it to a list."""
    SENT_REMINDERS.append({"student_id": student_id, "message": message})
    return {"status": "sent"}


READ_TOOLS = {
    "get_student": college_tools.get_student,
    "get_attendance": college_tools.get_attendance,
    "get_fee_balance": college_tools.get_fee_balance,
}
WRITE_TOOLS = {"send_fee_reminder": send_fee_reminder}
