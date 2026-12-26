"""Creates the LLM client. Every lesson uses this, so the provider is set in one place."""
from openai import OpenAI

from aikit.config import setting

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_MODELS = {
    "openrouter": "nvidia/nemotron-3-ultra-550b-a55b:free",
    "openai": "gpt-5.5",
}


def provider_settings() -> dict:
    """Return the api_key, base_url and model for the provider chosen in .env."""
    provider = setting("LLM_PROVIDER", "openrouter").lower()
    if provider not in DEFAULT_MODELS:
        raise SystemExit(f"LLM_PROVIDER must be 'openrouter' or 'openai', not {provider!r}.")
    key_name = f"{provider.upper()}_API_KEY"
    api_key = setting(key_name)
    if not api_key:
        raise SystemExit(f"{key_name} is empty. Open the .env file and add your key.")
    return {
        "api_key": api_key,
        "base_url": OPENROUTER_BASE_URL if provider == "openrouter" else None,
        "model": setting(f"{provider.upper()}_MODEL", DEFAULT_MODELS[provider]),
    }


def get_client(max_retries: int = 2) -> tuple[OpenAI, str]:
    """Return (client, model name). Requests give up after 60 seconds."""
    s = provider_settings()
    client = OpenAI(api_key=s["api_key"], base_url=s["base_url"], timeout=60, max_retries=max_retries)
    return client, s["model"]


def get_chat_model():
    """Return the same model wrapped for LangChain."""
    from langchain_openai import ChatOpenAI

    s = provider_settings()
    return ChatOpenAI(model=s["model"], api_key=s["api_key"], base_url=s["base_url"], timeout=60, max_retries=2)
