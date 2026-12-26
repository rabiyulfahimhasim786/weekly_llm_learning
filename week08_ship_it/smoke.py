"""Checks a running copy of the capstone, on your computer or online.

  python -m week08_ship_it.smoke                                 http://127.0.0.1:8000
  python -m week08_ship_it.smoke https://your-app.example --ask  also ask one real question
It logs in with DEMO_PASSWORD from .env.
"""
import sys

import httpx

from aikit.config import setting


def main() -> int:
    urls = [a for a in sys.argv[1:] if not a.startswith("--")]
    base = (urls[0] if urls else "http://127.0.0.1:8000").rstrip("/")
    password = setting("DEMO_PASSWORD", "learn-ai-demo")
    results = []

    def check(name: str, passed: bool) -> None:
        results.append(passed)
        print(f"[{' OK ' if passed else 'FAIL'}] {name}")

    try:
        with httpx.Client(base_url=base, timeout=120) as web:
            check("the app is running", web.get("/health").status_code == 200)
            check("the page opens", "College Assistant" in web.get("/").text)
            check("chat without a login is refused", web.post("/chat", json={"question": "Hello there"}).status_code == 401)
            check("a wrong password is refused", web.post("/login", json={"username": "arun", "password": "wrong"}).status_code == 401)
            login = web.post("/login", json={"username": "arun", "password": password})
            check("a correct login works", login.status_code == 200)
            if not base.startswith(("http://127.0.0.1", "http://localhost")):
                check("the address uses https", base.startswith("https://"))
                check("the demo password was changed", password != "learn-ai-demo")
            if "--ask" in sys.argv and login.status_code == 200:
                reply = web.post("/chat", json={"question": "What is my attendance, and is it enough for the exams?"},
                                 headers={"Authorization": f"Bearer {login.json()['token']}"})
                check("a real question gets an answer", reply.status_code == 200)
                print(reply.text)
    except httpx.HTTPError as error:
        print(f"Could not reach {base}: {error}\nStart it with: python -m capstone.run")
        return 1
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
