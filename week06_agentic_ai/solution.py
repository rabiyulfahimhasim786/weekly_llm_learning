"""Week 6 solution. Try the starter first."""
import json
from typing import Literal

from pydantic import BaseModel

from week06_agentic_ai.tools import READ_TOOLS, WRITE_TOOLS


class Decision(BaseModel):
    """What the model wants to do next."""
    reason: str
    action: Literal["use_tool", "finish"]
    tool: str | None = None
    arguments: dict = {}
    answer: str | None = None


PROMPT = """You work towards a goal one step at a time. Reply with JSON only:
{"reason": "why", "action": "use_tool" or "finish", "tool": "name", "arguments": {}, "answer": "final answer when finishing"}
Tools: get_student(student_id), get_attendance(student_id), get_fee_balance(student_id),
send_fee_reminder(student_id, message). Only remind students who owe money.
Finish as soon as the goal is met. Never claim something was done unless a result shows it."""


def llm_decide(goal: str, trace: list[dict]) -> Decision:
    """Ask the real model for the next step. Finished for you: it reuses week 1's ideas."""
    from aikit.llm import get_client

    client, model = get_client()
    user = f"Goal: {goal}\nSteps so far: {json.dumps(trace)}"
    messages = [{"role": "system", "content": PROMPT}, {"role": "user", "content": user}]
    text = client.chat.completions.create(model=model, messages=messages).choices[0].message.content or ""
    return Decision.model_validate_json(text[text.find("{") : text.rfind("}") + 1])


def ask_human(tool: str, arguments: dict) -> bool:
    """Ask the person at the keyboard. Anything except "yes" means no."""
    return input(f"Allow {tool} with {arguments}? Type yes to allow: ").strip().lower() == "yes"


def run(goal: str, decide, approve, max_steps: int = 6) -> dict:
    trace: list[dict] = []

    def stop(status: str, answer: str | None = None) -> dict:
        return {"status": status, "answer": answer, "trace": trace}

    for _ in range(max_steps):
        try:
            step = decide(goal, trace)
        except ValueError:
            return stop("failed")
        if step.action == "finish":
            return stop("completed", step.answer)

        tool = READ_TOOLS.get(step.tool) or WRITE_TOOLS.get(step.tool)
        entry = {"tool": step.tool, "arguments": step.arguments}
        trace.append(entry)
        if tool is None:
            entry["result"] = {"error": "Unknown tool"}
            return stop("failed")
        if step.tool in WRITE_TOOLS and not approve(step.tool, step.arguments):
            entry["result"] = {"error": "The human said no"}
            return stop("rejected")
        try:
            entry["result"] = tool(**step.arguments)
        except Exception as error:
            entry["result"] = {"error": str(error)}
        if "error" in entry["result"]:
            return stop("failed")
    return stop("step_limit")


if __name__ == "__main__":
    result = run(
        "Check whether student 101 owes fees. If so, send a polite reminder with the amount.",
        llm_decide,
        ask_human,
    )
    print(json.dumps(result, indent=2))
