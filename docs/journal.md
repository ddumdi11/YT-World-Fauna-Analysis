# research & build journal

| date       | highlights | decisions | follow-ups |
|------------|------------|-----------|------------|
| 2025-09-17 | Repository skeleton created (docs, src, tests, scripts). Drafted vision, API plan, and data model outlines. | Python chosen as primary stack; documentation-first workflow established. | Decide on dependency manager (Poetry vs. uv). Capture initial list of YouTubers to ingest. |
| 2025-09-17 | Selected uv and updated pyproject tooling configuration. Attempted to create .venv but uv CLI missing locally. | Adopt uv for dependency management; pending local installation. | Install uv CLI, then run `uv venv .venv` and `uv sync`. |
| 2025-09-17 | Installed uv, fixed documentation encoding, created `.venv`, and synced dev dependencies. Added helper script to scan docs for encoding issues. | Use `uv sync --extra dev` for dev tooling. | Remove helper script or integrate into tooling once not needed; begin planning ingestion tasks. |
| 2025-09-17 | Updated README with explicit virtualenv activation instructions to enforce using `.venv` when running project commands. | Treat venv activation as a required step in every session. | Reinforce the practice in future automation and contributor guides. |
| 2025-09-17 | Added automation-specific reminders: docs now flag venv activation before scripts, helper script documents the requirement. | Future automation must always bootstrap within `.venv`. | Incorporate the rule into CI and contributor docs once they exist. |
| 2025-09-17 | Documented `.env` setup workflow in API plan and clarified that values can be quoted or unquoted; updated `sample.env` accordingly. | Support both styles when loading environment variables. | Implement the loader in ingestion code and note any additional secrets. |
| 2025-09-17 | Drafted roadmap (`docs/roadmap.md`) covering Q4 2025 foundation through long-term aspirations. | Roadmap guides development priorities; revisit quarterly. | Break roadmap items into actionable issues/tasks as we progress. |
| 2025-09-17 | Added settings helper and pytest to enforce presence of `YOUTUBE_API_KEY`; documented access pattern. | Use `ytfauna.settings.get_youtube_api_key()` when accessing the key. | Extend settings loader for other credentials as they appear. |
| 2025-09-17 | Implemented YouTube channel metadata client with request mocking tests; added `requests` dependency. | `fetch_channel_details` will serve as building block for future ingestion. | Expand client for playlists/videos; design OAuth flow for subscriptions. |

> Use this table to log each working session. Keep entries concise and link to relevant commits or issues when available.
