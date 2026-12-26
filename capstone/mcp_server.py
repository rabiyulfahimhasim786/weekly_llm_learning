"""MCP server with read-only student tools.

Permissions are checked here, next to the data. Whatever the model asks for, and whatever a
document tells it to do, a student can only ever read their own record.
"""
from mcp.server.fastmcp import Context, FastMCP

from capstone.auth import can_read_student, read_token
from capstone.config import MCP_PORT
from capstone.database import SessionLocal, Student, prepare_database

mcp = FastMCP("college-records", host="127.0.0.1", port=MCP_PORT, stateless_http=True)
NOT_ALLOWED = {"error": "Not allowed: you can only read your own record"}


def allowed(ctx: Context, student_id: int) -> bool:
    user = read_token(ctx.request_context.request.headers.get("authorization"))
    return can_read_student(user, student_id)


@mcp.tool()
def student_details(student_id: int, ctx: Context) -> dict:
    """Get a student's name, department and semester."""
    if not allowed(ctx, student_id):
        return NOT_ALLOWED
    with SessionLocal() as db:
        s = db.get(Student, student_id)
        return {"name": s.name, "department": s.department, "semester": s.semester} if s else {"error": "Student not found"}


@mcp.tool()
def attendance_details(student_id: int, ctx: Context) -> dict:
    """Get classes attended, total classes and attendance percentage for a student."""
    if not allowed(ctx, student_id):
        return NOT_ALLOWED
    with SessionLocal() as db:
        s = db.get(Student, student_id)
        if not s or not s.classes_total:
            return {"error": "Attendance not found"}
        return {"attended": s.classes_attended, "total": s.classes_total,
                "percentage": round(s.classes_attended / s.classes_total * 100, 2)}


@mcp.tool()
def fee_details(student_id: int, ctx: Context) -> dict:
    """Get total, paid and pending tuition fees for a student, in rupees."""
    if not allowed(ctx, student_id):
        return NOT_ALLOWED
    with SessionLocal() as db:
        s = db.get(Student, student_id)
        if not s:
            return {"error": "Fee record not found"}
        return {"total": s.fee_total, "paid": s.fee_paid, "pending": s.fee_total - s.fee_paid}


if __name__ == "__main__":
    prepare_database()
    mcp.run(transport="streamable-http")
