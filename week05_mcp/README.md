# Week 5: MCP and the final project

**Goal:** publish tools through a standard protocol, then run the complete college assistant.

## Ideas to understand

- **MCP (Model Context Protocol):** a standard way for AI apps to find and call tools. Write a tool once, and any MCP app can use it.
- **Server and client:** the server offers tools. The client is inside the AI app and calls them. MCP is neither a model nor an agent.
- **Tool or resource:** a tool does something with arguments. A resource is text that can be read, like a file.
- **Rules belong in code.** The model asks whether a student is eligible. Your function decides.

## Sessions

1. **TODO 1 and 2.** Add the two tools.
2. **TODO 3.** Add the resource. Start the server, then run the client in a second `start.bat` window.
3. **Run the final project.** Follow `capstone/README.md`. Log in as `arun` and ask a question that needs both a record and a policy.
4. **Extend it.** The capstone database already has a `library_loans` table, but no tool reads it. Add a read-only `library_loans` tool, using the steps in `capstone/README.md`.

## Go further

- If you use an AI app that supports MCP, connect it to your server and call a tool from a chat.

## Quiz

1. Why use MCP instead of ordinary Python functions?
2. Should the attendance policy be a tool or a resource?
3. Why does the server compare with 75 instead of asking the model?

<details><summary>Answers</summary>

1. Other programs, in any language, can find and use the tools without your code.
2. A resource. It is fixed text with no arguments.
3. Code gives the same correct answer every time.

</details>

## Done when

- [ ] `python check.py 5` passes on your `starter.py`.
- [ ] One question to the capstone uses both a student record and a policy.
- [ ] Your `library_loans` tool works in the capstone, and `python check.py capstone` still passes.
- [ ] You have written this week's notes in `PROGRESS.md`.
