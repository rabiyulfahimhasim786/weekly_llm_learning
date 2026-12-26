# Start here

An 8-week course in building AI applications with Python. You write the code, automatic checks tell you if it works, and you finish with a complete project.

Plan for 6 to 8 hours a week. If you have less time, take two weeks for each one.

## Before you begin

You should be able to read and write Python functions, loops, dictionaries, lists and simple classes. If any of those are new, spend a week on the [official Python tutorial](https://docs.python.org/3/tutorial/), chapters 3 to 9.

## Set up on Windows

1. Install [Python 3.13](https://www.python.org/downloads/). In the installer, tick **Add python.exe to PATH**.
2. Extract the zip to a normal folder such as `C:\AI-Engineering-Learning`. Do not work inside the zip or in OneDrive.
3. Double-click **setup.bat** and wait for "Setup finished".
4. Get a free key from [openrouter.ai/keys](https://openrouter.ai/keys). Open `.env` in Notepad and paste it after `OPENROUTER_API_KEY=`.
5. Double-click **start.bat**. In the black window, type `python check_setup.py`.

When every line says OK, open `week01_llm_calls/README.md`.

**Mac or Linux:** run `bash setup.sh`, add your key to `.env`, then run `source .venv/bin/activate` and `python check_setup.py`.

## How each week works

1. Read the week's `README.md`.
2. Write your code in `starter.py`, where it says TODO.
3. Run `python check.py 1` (use the week's number). Fix the first failure and repeat.
4. Try your code with the real model.
5. Tick the "Done when" list and write your notes in `PROGRESS.md`.

Stuck for more than 30 minutes? Read only the function you need in `solution.py`, close it, and write it again from memory. You can ask an AI assistant to explain an error, but write the first attempt yourself.

## The 8 weeks

| Week | Folder | You build |
| --- | --- | --- |
| 1 | `week01_llm_calls` | LLM calls with checked, structured answers |
| 2 | `week02_tools_and_agents` | An agent loop written by hand |
| 3 | `week03_embeddings` | A search engine that works by meaning |
| 4 | `week04_rag_and_evaluation` | Answers from documents, with a score |
| 5 | `week05_mcp` | An MCP server, and your first run of the final project |
| 6 | `week06_agentic_ai` | An agent that plans, with limits and approval |
| 7 | `week07_safety` | Permissions, injection defence and tests |
| 8 | `week08_ship_it` | Docker, CI and an online demo |

## Other folders

- `capstone`: the final project, complete and working. You run it in week 5, then extend it.
- `data`: seven practice policies and the 20 test questions.
- `aikit`: shared code, so each lesson stays short.

## Safety rules

- Keys go in `.env` only. Never share, zip or upload that file.
- Use only the fictional data here. The free default model logs what you send it.
- Set a spending limit with your provider before using a paid model.

If something breaks, see `TROUBLESHOOTING.md`. New words are explained in `GLOSSARY.md`.
