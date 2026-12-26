# Final project: College Assistant

A signed-in student asks a question. An agent looks up their own record and the college policies, then answers with sources.

```
Web page -> FastAPI (login, rate limit) -> Agent -> MCP server (checks permission) -> SQLite
                                             |
                                             +----> Policy search -> Qdrant
```

## Run it

1. Finish the setup in `START_HERE.md`.
2. In a `start.bat` window: `python -m capstone.run`
3. Open http://127.0.0.1:8000 and log in as `arun`, `rahul` or `staff`. The password is `learn-ai-demo`.

Try these as `arun`:

- What is my attendance, and is it enough for the exams?
- How much do I still owe, and what is the fine if I pay late?
- What are Rahul's fees? His ID is 102. (This should be refused.)

## Files

| File | Job |
| --- | --- |
| `run.py` | Starts the MCP server and the web API |
| `main.py` | Web API: login, chat, rate limit, trace log |
| `assistant.py` | The agent and the policy search tool |
| `mcp_server.py` | Record tools, with a permission check in each |
| `auth.py` | Passwords, login tokens, permissions |
| `database.py` | Tables and sample data |
| `tests/` | Real servers with a pretend LLM. Run `python check.py capstone` |

## Exercise: add a tool

1. In `mcp_server.py`, copy `fee_details` and rename it `library_loans`.
2. Read rows from `LibraryLoan` where `student_id` matches, and return `{"loans": [{"title": ..., "due_date": ...}]}`.
3. Keep the `allowed()` check, and write a clear docstring for the model.
4. Restart and ask "Which books must I return, and what if I am late?"
5. Add `library_loans` to the list in `test_a_student_cannot_read_another_record`.

## Before using it with real people

This is a learning project with fictional data. Real use needs, at least: the college's own sign-in, a hosted database with migrations and backups, HTTPS, audit logs, a rate limit shared between servers, and a privacy review.
