"""Week 1: call an LLM and get data you can trust.

Fill in each TODO, then run:   python check.py 1
Try it with the real model:    python -m week01_llm_calls.starter
"""
import time
from typing import Literal

import openai
from pydantic import BaseModel

SYSTEM_PROMPT = "You are a helpful college assistant. Do not invent official college rules."

JSON_PROMPT = SYSTEM_PROMPT + (
    ' Reply with JSON only, in this shape: {"answer": "...", "key_points": ["..."],'
    ' "confidence": "low" or "medium" or "high"}'
)

# Errors that may go away if you wait and try again.
TEMPORARY_ERRORS = (openai.APIConnectionError, openai.RateLimitError, openai.InternalServerError)


class StudyAnswer(BaseModel):
    """TODO 1: add the fields answer (str), key_points (list[str]) and
    confidence (only "low", "medium" or "high"). Hint: use Literal for confidence."""


def ask(client, model: str, question: str, system: str = SYSTEM_PROMPT) -> str:
    """TODO 2: call client.chat.completions.create(model=..., messages=[...]) with a
    system message and a user message. RETURN the reply's text, or "" if it is None."""
    raise NotImplementedError("TODO 2: write ask()")


def parse_answer(text: str) -> StudyAnswer:
    """TODO 3: turn the model's text into a StudyAnswer.
    Models sometimes add ```json fences or a sentence around the JSON, so cut out the part
    from the first { to the last } first. Raise ValueError if there is no JSON.
    Hint: StudyAnswer.model_validate_json(...) already raises a ValueError on bad data."""
    raise NotImplementedError("TODO 3: write parse_answer()")


def ask_structured(client, model: str, question: str, attempts: int = 3, wait: float = 2.0) -> StudyAnswer:
    """TODO 4: call ask() with JSON_PROMPT, then parse_answer().
    On a ValueError or one of TEMPORARY_ERRORS, wait (time.sleep(wait)) and try again.
    After the last attempt raise RuntimeError with a clear message.
    Do not catch other errors: a wrong API key will never fix itself."""
    raise NotImplementedError("TODO 4: write ask_structured()")


if __name__ == "__main__":
    from aikit.llm import get_client

    # max_retries=0 because you are writing the retry yourself this week.
    client, model = get_client(max_retries=0)
    print(ask(client, model, "Explain what attendance percentage means in simple terms."))
    print(ask_structured(client, model, "What is the difference between a semester and a credit?"))
