"""YouTube Data API client for public endpoints."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests

from ytfauna.settings import get_youtube_api_key

_API_BASE = "https://www.googleapis.com/youtube/v3"


class YouTubeAPIError(RuntimeError):
    """Raised when the YouTube API returns an error response."""


@dataclass(slots=True)
class ChannelDetails:
    channel_id: str
    title: str
    description: str
    custom_url: str | None
    published_at: str
    subscriber_count: int | None
    view_count: int | None
    video_count: int | None


def _require_api_key() -> str:
    key = get_youtube_api_key()
    if not key:
        raise YouTubeAPIError(
            "YOUTUBE_API_KEY is missing. Refer to docs/yt-api-plan.md for setup instructions."
        )
    return key


def fetch_channel_details(channel_id: str) -> ChannelDetails:
    """Fetch metadata for a single channel using the Data API."""
    params = {
        "part": "snippet,statistics",
        "id": channel_id,
        "key": _require_api_key(),
    }
    response = requests.get(f"{_API_BASE}/channels", params=params, timeout=10)

    try:
        payload = response.json()
    except ValueError as exc:  # pragma: no cover - requests already ensures JSON
        raise YouTubeAPIError("Invalid JSON response from YouTube API.") from exc

    if response.status_code != 200:
        message = payload.get("error", {}).get("message", "Unknown error")
        raise YouTubeAPIError(f"YouTube API error: {message}")

    items = payload.get("items", [])
    if not items:
        raise YouTubeAPIError(f"Channel {channel_id!r} not found or inaccessible.")

    item = items[0]
    snippet: dict[str, Any] = item.get("snippet", {})
    statistics: dict[str, Any] = item.get("statistics", {})

    def _parse_int(value: Any) -> int | None:
        if value is None:
            return None
        try:
            return int(value)
        except (TypeError, ValueError):
            return None

    return ChannelDetails(
        channel_id=item.get("id", channel_id),
        title=snippet.get("title", ""),
        description=snippet.get("description", ""),
        custom_url=snippet.get("customUrl"),
        published_at=snippet.get("publishedAt", ""),
        subscriber_count=_parse_int(statistics.get("subscriberCount")),
        view_count=_parse_int(statistics.get("viewCount")),
        video_count=_parse_int(statistics.get("videoCount")),
    )
