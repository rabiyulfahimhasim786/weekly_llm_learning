# Troubleshooting

| What you see | What to do |
| --- | --- |
| `Python 3.11 or newer was not found` | Install Python and tick **Add python.exe to PATH**, then open a new window |
| `ModuleNotFoundError: No module named 'openai'` | You are not in a `start.bat` window. Open one, or run `setup.bat` again |
| `No module named 'aikit'` or `'week01_llm_calls'` | Run commands from the main folder, like `python -m week01_llm_calls.starter` |
| `OPENROUTER_API_KEY is empty` | Paste your key into `.env`, save, and run again. The file is `.env`, not `.env.txt` |
| You cannot see `.env` | It is in the main folder. In File Explorer choose View > Show > File name extensions, so you see full names |
| Error 401 from the model | The key is wrong or deleted. Create a new one |
| Error 429 from the model | You reached a limit. Wait a minute. If it continues, you may have used the day's free requests |
| Error 404, or "model not found" | Free models change. Choose another at openrouter.ai/models that supports tools, and set `OPENROUTER_MODEL` |
| The model never uses a tool | Try another model that supports tools. Small free models can be unreliable |
| `Could not load model` when embedding | The model could not download. Check your connection or company proxy. Until it works, set `EMBEDDING_PROVIDER=hash` |
| `DLL load failed` for onnxruntime (Windows) | Install the [Microsoft Visual C++ Redistributable](https://learn.microsoft.com/cpp/windows/latest-supported-vc-redist) (x64) and restart |
| `.qdrant is already accessed by another instance` | Close the other window that uses it |
| `Port 8001 is already in use` | Close the other window running the capstone, or set `MCP_PORT=8011` in `.env` |
| `JWT_SECRET is missing or too short` | Run `python -c "import secrets; print(secrets.token_hex(32))"` and paste the result after `JWT_SECRET=` in `.env` |
| You changed `DEMO_PASSWORD` but the old one still works | Stop the capstone, delete `capstone/college.db`, and start again |
| The capstone answers "could not answer" | Look in the window running it. The error is printed there with the same reference |

To start setup again, delete the `.venv` folder and run `setup.bat`. Your code and `.env` are not affected.
