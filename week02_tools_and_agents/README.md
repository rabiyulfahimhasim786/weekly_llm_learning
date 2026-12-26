# Week 2: tools and agents

**Goal:** build an agent loop yourself, then see what LangChain does for you.

## Ideas to understand

- **The model never runs your code.** It replies with a tool name and arguments. Your program runs the tool and sends the result back.
- **Agent = model + tools + loop.** The loop repeats until the model answers without asking for a tool.
- **Chain or agent:** a chain follows steps you fixed. An agent chooses its steps. Use a chain when you already know the steps.
- **Tool descriptions are instructions.** The model picks tools by reading them.
- **Always set a step limit.** Otherwise a confused model can loop and spend money.

## Sessions

1. **Follow one question.** Read `college_tools.py`. On paper, write the messages for "What is 101's attendance?"
2. **TODO 1.** Write `run_tool()` and run `python check.py 2`.
3. **TODO 2.** Write the loop, then try the real model.
4. **Compare.** Run `python -m week02_tools_and_agents.with_langchain`. Match each printed message to a line in your loop.

## Go further

- Add a `days_until(date)` tool, with its schema.
- Change a tool description to something vague. Does the model still choose correctly?

## Quiz

1. Who runs the tool, the model or your program?
2. Why does each tool result need a `tool_call_id`?
3. A task always looks up a record and then writes a summary. Chain or agent?

<details><summary>Answers</summary>

1. Your program.
2. The model can ask for several tools at once, and the ID matches each result to its request.
3. A chain. The steps never change.

</details>

## Done when

- [ ] `python check.py 2` passes on your `starter.py`.
- [ ] You can explain every message between the model and a tool without looking at the code.
- [ ] You have written this week's notes in `PROGRESS.md`.
