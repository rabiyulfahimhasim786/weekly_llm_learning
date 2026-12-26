"""Week 2 solution. Try the starter first."""
import json

from week02_tools_and_agents.college_tools import TOOL_SCHEMAS, TOOLS

SYSTEM_PROMPT = (
    "You are a college assistant. Use the tools for facts about students. "
    "Never invent records. If a tool returns an error, tell the user."
)


def run_tool(name: str, arguments: str) -> dict:
    if name not in TOOLS:
        return {"error": f"Unknown tool: {name}"}
    try:
        return TOOLS[name](**json.loads(arguments))
    except (json.JSONDecodeError, TypeError) as error:
        return {"error": f"Bad arguments: {error}"}


def run_agent(client, model: str, question: str, max_steps: int = 5) -> dict:
    messages = [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": question}]
    trace = []
    for _ in range(max_steps):
        response = client.chat.completions.create(model=model, messages=messages, tools=TOOL_SCHEMAS)
        reply = response.choices[0].message
        if not reply.tool_calls:
            return {"answer": reply.content or "", "trace": trace}
        messages.append({
            "role": "assistant",
            "content": reply.content,
            "tool_calls": [
                {"id": c.id, "type": "function",
                 "function": {"name": c.function.name, "arguments": c.function.arguments}}
                for c in reply.tool_calls
            ],
        })
        for call in reply.tool_calls:
            result = run_tool(call.function.name, call.function.arguments)
            trace.append({"tool": call.function.name, "arguments": call.function.arguments, "result": result})
            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
    return {"answer": "Stopped: too many steps.", "trace": trace}


if __name__ == "__main__":
    from aikit.llm import get_client

    result = run_agent(*get_client(), "What are student 101's attendance and pending fee?")
    for step in result["trace"]:
        print("TOOL  ", step)
    print("ANSWER", result["answer"])
