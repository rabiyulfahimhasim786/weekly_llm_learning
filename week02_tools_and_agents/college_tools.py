"""Practice data and tools. The students are fictional."""
STUDENTS = {
    101: {"name": "Arun", "department": "Computer Science", "attended": 85, "classes": 100, "fee": 50000, "paid": 40000},
    102: {"name": "Rahul", "department": "Electrical Engineering", "attended": 70, "classes": 100, "fee": 45000, "paid": 45000},
}


def get_student(student_id: int) -> dict:
    s = STUDENTS.get(student_id)
    return {"name": s["name"], "department": s["department"]} if s else {"error": "Student not found"}


def get_attendance(student_id: int) -> dict:
    s = STUDENTS.get(student_id)
    return {"percentage": round(s["attended"] / s["classes"] * 100, 2)} if s else {"error": "Student not found"}


def get_fee_balance(student_id: int) -> dict:
    s = STUDENTS.get(student_id)
    return {"pending": s["fee"] - s["paid"]} if s else {"error": "Student not found"}


TOOLS = {"get_student": get_student, "get_attendance": get_attendance, "get_fee_balance": get_fee_balance}


def _schema(name: str, description: str) -> dict:
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {"student_id": {"type": "integer", "description": "College student ID"}},
                "required": ["student_id"],
            },
        },
    }


# This is what the model sees. It chooses tools by reading these descriptions.
TOOL_SCHEMAS = [
    _schema("get_student", "Look up a student's name and department."),
    _schema("get_attendance", "Get a student's attendance percentage."),
    _schema("get_fee_balance", "Get the fees a student still has to pay."),
]
