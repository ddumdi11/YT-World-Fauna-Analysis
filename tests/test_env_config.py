"""Tests that ensure the YouTube API key is configured for development."""

from __future__ import annotations

from pathlib import Path

from ytfauna.settings import ENV_FILENAME, get_youtube_api_key, load_env


def test_youtube_api_key_is_configured() -> None:
    """Fail with guidance if the API key is missing from env vars or .env."""
    key = get_youtube_api_key()
    if key:
        assert key.strip(), "YOUTUBE_API_KEY is present but empty."
        return

    env_file = Path.cwd() / ENV_FILENAME
    assert env_file.exists(), (
        "YOUTUBE_API_KEY not found in environment. "
        "Create a .env file (copy sample.env) and set YOUTUBE_API_KEY."
    )

    parsed = load_env(env_file)
    assert parsed.get("YOUTUBE_API_KEY"), (
        "Set YOUTUBE_API_KEY in .env (quoted or unquoted). See docs/yt-api-plan.md."
    )
