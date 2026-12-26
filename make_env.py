"""Creates .env from .env.example with a random JWT_SECRET. Never overwrites an existing .env."""
import secrets
from pathlib import Path

root = Path(__file__).resolve().parent
target = root / ".env"
if target.exists():
    print(".env already exists, left unchanged.")
else:
    text = (root / ".env.example").read_text(encoding="utf-8")
    target.write_text(text.replace("JWT_SECRET=", f"JWT_SECRET={secrets.token_hex(32)}"), encoding="utf-8")
    print("Created .env. Open it and add your API key.")
