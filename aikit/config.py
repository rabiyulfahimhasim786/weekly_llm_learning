"""Loads settings from the .env file in the main folder."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
POLICY_DIR = ROOT / "data" / "policies"
EVAL_FILE = ROOT / "data" / "eval" / "questions.json"

load_dotenv(ROOT / ".env")


def setting(name: str, default: str = "") -> str:
    """Read a setting. An empty value in .env counts as missing."""
    return (os.getenv(name) or "").strip() or default
