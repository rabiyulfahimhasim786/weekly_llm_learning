"""The web API. Start everything with: python -m capstone.run"""
import json
import logging
import time
from collections import defaultdict, deque
from contextlib import asynccontextmanager
from pathlib import Path
from uuid import uuid4

from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from capstone.assistant import Assistant
from capstone.auth import log_in, read_token
from capstone.config import QUESTIONS_PER_MINUTE, jwt_secret
from capstone.database import prepare_database

log = logging.getLogger("capstone")
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
recent_questions: dict[str, deque] = defaultdict(deque)


def make_model():
    from aikit.llm import get_chat_model

    return get_chat_model()


@asynccontextmanager
async def lifespan(app: FastAPI):
    jwt_secret()
    prepare_database()
    app.state.assistant = Assistant(make_model())
    yield


app = FastAPI(title="College Assistant", lifespan=lifespan)


class Login(BaseModel):
    username: str = Field(max_length=50)
    password: str = Field(max_length=200)


class Question(BaseModel):
    question: str = Field(min_length=3, max_length=2000)


class Answer(BaseModel):
    answer: str
    tools_used: list[str]
    request_id: str


def current_user(authorization: str | None = Header(default=None)) -> dict:
    user = read_token(authorization)
    if not user:
        raise HTTPException(401, "Please log in")
    return user


def check_rate(username: str) -> None:
    """Allow a few questions per minute, because every question costs an LLM call."""
    times, now = recent_questions[username], time.monotonic()
    while times and now - times[0] > 60:
        times.popleft()
    if len(times) >= QUESTIONS_PER_MINUTE:
        raise HTTPException(429, "Too many questions. Wait a minute and try again.")
    times.append(now)


@app.get("/", include_in_schema=False)
def page():
    return FileResponse(Path(__file__).with_name("index.html"))


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/login")
def login(body: Login):
    token = log_in(body.username, body.password)
    if not token:
        raise HTTPException(401, "Wrong username or password")
    return {"token": token}


@app.post("/chat", response_model=Answer)
async def chat(body: Question, request: Request, user: dict = Depends(current_user)):
    check_rate(user["sub"])
    request_id, start = str(uuid4()), time.perf_counter()
    status, tools = "failed", []
    try:
        result = await request.app.state.assistant.ask(body.question, user, request.headers["authorization"])
        status, tools = "ok", result["tools_used"]
        return {**result, "request_id": request_id}
    except Exception as error:
        log.exception("request %s failed", request_id)
        raise HTTPException(502, f"The assistant could not answer. Reference: {request_id}") from error
    finally:
        # The trace names the tools, never the question or the records.
        log.info(json.dumps({"request_id": request_id, "user": user["sub"], "status": status,
                             "tools": tools, "ms": round((time.perf_counter() - start) * 1000)}))
