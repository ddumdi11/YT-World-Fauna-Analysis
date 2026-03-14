"""Tests for the YouTube API client."""

from __future__ import annotations

import pytest
from requests_mock import Mocker

from ytfauna.integrations.youtube import ChannelDetails, YouTubeAPIError, fetch_channel_details


@pytest.fixture()
def youtube_api_mock(requests_mock: Mocker) -> Mocker:
    return requests_mock


def test_fetch_channel_details_success(monkeypatch: pytest.MonkeyPatch, youtube_api_mock: Mocker) -> None:
    monkeypatch.setenv("YOUTUBE_API_KEY", "test-key")
    youtube_api_mock.get(
        "https://www.googleapis.com/youtube/v3/channels",
        json={
            "items": [
                {
                    "id": "UC123",
                    "snippet": {
                        "title": "Test Channel",
                        "description": "Description",
                        "customUrl": "testchannel",
                        "publishedAt": "2020-01-01T00:00:00Z",
                    },
                    "statistics": {
                        "subscriberCount": "1000",
                        "viewCount": "50000",
                        "videoCount": "25",
                    },
                }
            ]
        },
    )

    details = fetch_channel_details("UC123")
    assert details == ChannelDetails(
        channel_id="UC123",
        title="Test Channel",
        description="Description",
        custom_url="testchannel",
        published_at="2020-01-01T00:00:00Z",
        subscriber_count=1000,
        view_count=50000,
        video_count=25,
    )


def test_fetch_channel_details_missing_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("YOUTUBE_API_KEY", raising=False)
    monkeypatch.setattr("ytfauna.settings.load_env", lambda path=None: {})

    with pytest.raises(YouTubeAPIError) as exc:
        fetch_channel_details("UC123")
    assert "YOUTUBE_API_KEY is missing" in str(exc.value)


def test_fetch_channel_details_http_error(monkeypatch: pytest.MonkeyPatch, youtube_api_mock: Mocker) -> None:
    monkeypatch.setenv("YOUTUBE_API_KEY", "test-key")
    youtube_api_mock.get(
        "https://www.googleapis.com/youtube/v3/channels",
        status_code=403,
        json={"error": {"message": "quotaExceeded"}},
    )

    with pytest.raises(YouTubeAPIError) as exc:
        fetch_channel_details("UC123")
    assert "quotaExceeded" in str(exc.value)


def test_fetch_channel_details_not_found(monkeypatch: pytest.MonkeyPatch, youtube_api_mock: Mocker) -> None:
    monkeypatch.setenv("YOUTUBE_API_KEY", "test-key")
    youtube_api_mock.get(
        "https://www.googleapis.com/youtube/v3/channels",
        json={"items": []},
    )

    with pytest.raises(YouTubeAPIError) as exc:
        fetch_channel_details("UC123")
    assert "not found" in str(exc.value)
