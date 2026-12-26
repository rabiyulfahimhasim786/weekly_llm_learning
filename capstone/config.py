"""Capstone settings, read from the .env file in the main folder."""
from aikit.config import ROOT, setting

DATABASE_URL = setting("DATABASE_URL", f"sqlite:///{(ROOT / 'capstone' / 'college.db').as_posix()}")
MCP_PORT = int(setting("MCP_PORT", "8001"))
MCP_URL = f"http://127.0.0.1:{MCP_PORT}/mcp"
DEMO_PASSWORD = setting("DEMO_PASSWORD", "learn-ai-demo")
QUESTIONS_PER_MINUTE = int(setting("QUESTIONS_PER_MINUTE", "10"))


def jwt_secret() -> str:
    """Refuse to run with a missing or short secret: it is what stops people forging a login."""
    secret = setting("JWT_SECRET")
    if len(secret) < 32:
        raise SystemExit("JWT_SECRET is missing or too short. Run: python make_env.py, or see TROUBLESHOOTING.md")
    return secret
