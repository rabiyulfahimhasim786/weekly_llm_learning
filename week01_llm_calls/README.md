# Week 1: LLM calls you can trust

**Goal:** call a model, get data in a fixed shape, and handle failures.

## Ideas to understand

- **Messages:** a request is a list. `system` sets the rules, `user` asks, `assistant` is the model's reply.
- **No memory:** the model only sees what is in this request. To continue a chat, you send the earlier messages again.
- **Tokens and context window:** text is counted in pieces called tokens. Cost depends on them, and each model has a limit per request.
- **Structured output:** text is awkward to use in code. Ask for JSON, then check it with Pydantic. Never assume it is right.
- **Failures:** some go away (rate limit, dropped connection), so retry. Others do not (wrong key), so stop.

## Sessions

1. **Read and predict.** Run `python -m week01_llm_calls.solution` once and read its output. Then close the file.
2. **TODO 1 and 2.** Write the schema and `ask()`. Run `python check.py 1` after each.
3. **TODO 3 and 4.** Write the parser and the retry.
4. **Break it.** Put a wrong key in `.env`, then turn off your internet. Is each error clear? Put things back afterwards.

## Go further

- Change the system prompt to "Answer like a strict exam officer" and compare the replies.
- Print `response.usage` to see the tokens used by a short and a long question.

## Quiz

1. Why does the model forget your last question?
2. Why should a wrong API key not be retried?
3. The JSON is valid but `confidence` is `"certain"`. What should happen?

<details><summary>Answers</summary>

1. Each request stands alone. You did not send the earlier messages.
2. It will fail the same way every time, so retrying only wastes time.
3. Pydantic rejects it, and your code asks again.

</details>

## Done when

- [ ] `python check.py 1` passes on your `starter.py`.
- [ ] With the real model, 10 different questions each give valid data or a clear error.
- [ ] You have written this week's notes in `PROGRESS.md`.
