"""Week 2: write an agent loop by hand, without a framework.

Fill in each TODO, then run:   python check.py 2
Try it with the real model:    python -m week02_tools_and_agents.starter
"""
import json

from week02_tools_and_agents.college_tools import TOOL_SCHEMAS, TOOLS

SYSTEM_PROMPT = (
    "You are a college assistant. Use the tools for facts about students. "
    "Never invent records. If a tool returns an error, tell the user."
)


def run_tool(name: str, arguments: str) -> dict:
    """TODO 1: run one tool. `arguments` is JSON text written by the model.
    Never let a mistake by the model crash your program. Return {"error": "..."} when the
    tool name is unknown, the JSON is broken, or the arguments do not fit the function."""
    raise NotImplementedError("TODO 1: write run_tool()")


def run_agent(client, model: str, question: str, max_steps: int = 5) -> dict:
    """TODO 2: the agent loop. Return {"answer": str, "trace": [...]}.

    Start with a system and a user message. Then, at most max_steps times:
      a. call the model with messages=messages and tools=TOOL_SCHEMAS
      b. if the reply has no tool_calls, return its content as the answer
      c. otherwise add the assistant's reply to messages, including its tool_calls
      d. run every tool call, and for each one add
         {"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)}
      e. add {"tool": name, "arguments": ..., "result": ...} to the trace
    If the limit is reached, return the answer "Stopped: too many steps."
    """
    raise NotImplementedError("TODO 2: write run_agent()")


if __name__ == "__main__":
    from aikit.llm import get_client

    result = run_agent(*get_client(), "What are student 101's attendance and pending fee?")
    for step in result["trace"]:
        print("TOOL  ", step)
    print("ANSWER", result["answer"])
