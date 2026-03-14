"""Configuration helpers for environment-based settings."""

from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

ENV_FILENAME = ".env"
_KEY = "YOUTUBE_API_KEY"


def _strip_quotes(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        return value[1:-1]
    return value


@lru_cache(maxsize=1)
def load_env(path: Path | None = None) -> dict[str, str]:
    """Return key-value pairs from the project's .env file if it exists."""
    env_path = path or Path.cwd() / ENV_FILENAME
    if not env_path.exists():
        return {}

    data: dict[str, str] = {}
    for line in env_path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if "=" not in stripped:
            continue
        key, raw_value = stripped.split("=", 1)
        key = key.strip()
        value = _strip_quotes(raw_value)
        data[key] = value
    return data


def get_youtube_api_key() -> str | None:
    """Fetch the YouTube API key from the environment or .env file."""
    env_value = os.getenv(_KEY)
    if env_value:
        return _strip_quotes(env_value)

    return load_env().get(_KEY)
