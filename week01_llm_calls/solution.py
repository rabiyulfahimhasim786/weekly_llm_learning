"""Week 1 solution. Try the starter first."""
import time
from typing import Literal

import openai
from pydantic import BaseModel

SYSTEM_PROMPT = "You are a helpful college assistant. Do not invent official college rules."

JSON_PROMPT = SYSTEM_PROMPT + (
    ' Reply with JSON only, in this shape: {"answer": "...", "key_points": ["..."],'
    ' "confidence": "low" or "medium" or "high"}'
)

TEMPORARY_ERRORS = (openai.APIConnectionError, openai.RateLimitError, openai.InternalServerError)


class StudyAnswer(BaseModel):
    answer: str
    key_points: list[str]
    confidence: Literal["low", "medium", "high"]


def ask(client, model: str, question: str, system: str = SYSTEM_PROMPT) -> str:
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "system", "content": system}, {"role": "user", "content": question}],
    )
    return response.choices[0].message.content or ""


def parse_answer(text: str) -> StudyAnswer:
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end < start:
        raise ValueError("The model did not return JSON")
    return StudyAnswer.model_validate_json(text[start : end + 1])


def ask_structured(client, model: str, question: str, attempts: int = 3, wait: float = 2.0) -> StudyAnswer:
    last_error = None
    for attempt in range(1, attempts + 1):
        try:
            return parse_answer(ask(client, model, question, JSON_PROMPT))
        except (ValueError, *TEMPORARY_ERRORS) as error:
            last_error = error
            if attempt < attempts:
                time.sleep(wait)
    raise RuntimeError(f"No valid answer after {attempts} attempts: {last_error}") from last_error


if __name__ == "__main__":
    from aikit.llm import get_client

    client, model = get_client(max_retries=0)
    print(ask(client, model, "Explain what attendance percentage means in simple terms."))
    print(ask_structured(client, model, "What is the difference between a semester and a credit?"))
