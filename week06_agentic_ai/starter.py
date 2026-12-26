"""Week 6: let the model choose the next step, inside limits you control.

Fill in the TODO, then run:    python check.py 6
Try it with the real model:    python -m week06_agentic_ai.starter
"""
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
    """TODO: the controlled loop. Return {"status": ..., "answer": ..., "trace": [...]}.

    At most max_steps times, call decide(goal, trace). Then:
      - decide raises ValueError (unreadable reply): status "failed"
      - action "finish": status "completed", with the model's answer
      - the tool is in neither READ_TOOLS nor WRITE_TOOLS: status "failed"
      - the tool is in WRITE_TOOLS and approve(tool, arguments) is False: do NOT run it.
        Add a trace entry with result {"error": "The human said no"} and stop: status "rejected"
      - otherwise run the tool and add {"tool", "arguments", "result"} to the trace
      - the tool raises an exception or its result has an "error": status "failed"
    If the steps run out: status "step_limit".
    When there is no answer from the model, "answer" is None.
    """
    raise NotImplementedError("TODO: write run()")


if __name__ == "__main__":
    result = run(
        "Check whether student 101 owes fees. If so, send a polite reminder with the amount.",
        llm_decide,
        ask_human,
    )
    print(json.dumps(result, indent=2))
