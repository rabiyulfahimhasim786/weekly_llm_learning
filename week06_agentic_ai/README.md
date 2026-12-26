# Week 6: agentic AI with limits

**Goal:** let the model plan its own steps while your code keeps control.

## Ideas to understand

- **Agentic:** the system works towards a goal over several steps, looks at each result, and decides what comes next.
- **The model proposes, your code decides.** It cannot do anything that your loop does not allow.
- **Read or write:** reading is safe to repeat. Writing (sending, paying, deleting) needs a person's approval.
- **Trace:** a record of every step. Without it you cannot explain what the agent did.
- **Ways to stop:** finished, failed, refused, or out of steps. Every run must end in one of them.

## Sessions

1. **Read the code.** Study `tools.py` and `Decision`. Draw the loop as boxes and arrows, with every way to stop.
2. **Write `run()`** for reading and finishing. Run `python check.py 6` often.
3. **Add** approval, failures and the step limit.
4. **Try the real model.** Answer `yes` once and `no` once. Compare the traces.

## Go further

- Let the agent recover: after a failed read, allow one more try before stopping.
- Read the [LangGraph RAG tutorial](https://docs.langchain.com/oss/python/langgraph/agentic-rag.md) and find the parts that match your loop.

## Quiz

1. Why is the approval check in your code and not in the prompt?
2. What does a trace give you that the final answer does not?
3. When should you not build an agent?

<details><summary>Answers</summary>

1. A model can ignore a prompt. It cannot skip your code.
2. Which tools ran, with which arguments and results.
3. When the steps are always the same. Ordinary code is cheaper and more reliable.

</details>

## Done when

- [ ] `python check.py 6` passes on your `starter.py`.
- [ ] With the real model, a refused reminder is not sent, and the trace shows it.
- [ ] You have written this week's notes in `PROGRESS.md`.
