# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [Unreleased]
### Added
- Initial repository structure, documentation scaffolding, and Python package skeleton.
- Documented workflow requirements for activating `.venv` and using `uv run` in automation.
- Clarified `.env` usage and updated `sample.env` to allow quoted and unquoted values.
- Settings helper (`ytfauna.settings`) and pytest ensuring `YOUTUBE_API_KEY` is configured.
- YouTube channel client (`ytfauna.integrations.youtube.fetch_channel_details`) with mocked tests and `requests` dependency.
