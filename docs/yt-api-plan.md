# YouTube Data API Plan

## Objectives
- Maintain up-to-date metadata for each tracked YouTube channel (title, description, statistics, topics).
- Gather video-level statistics (view count, like count, publish date) for historical analysis.
- Discover collaborations and related channels via playlists, featured channels, and manual curation.

## Key Resources
- API: [YouTube Data API v3](https://developers.google.com/youtube/v3)
- Quota: 10,000 units/day (standard free allocation per Google project)
- Auth: OAuth 2.0 Client ID or API key (server-to-server reads can start with API key)

## Target Endpoints and Costs
| Endpoint            | Purpose                                       | Cost |
|---------------------|-----------------------------------------------|------|
| `channels.list`     | Channel metadata, statistics, brand settings  | 1    |
| `playlistItems.list`| Retrieve uploads playlist for channel videos  | 1    |
| `videos.list`       | Video statistics, topics, content details     | 1    |
| `search.list`       | Discovery by keyword or channel               | 100  |
| `subscriptions.list`| Map channel relationships (requires auth)     | 1    |

## Data Refresh Strategy
- Channels: Re-fetch core metadata weekly; statistics daily for active channels.
- Videos: Pull new videos via uploads playlist incrementally; refresh stats for recent 90 days daily, older monthly.
- Quotas: Batch channel IDs to minimise calls; cache responses and persist raw payloads for auditing.

## Data Handling
- Activate the project virtual environment (`.\\.venv\\Scripts\\Activate.ps1` on Windows or `source .venv/bin/activate` on Unix shells) before running any manual ingestion.
- Prefer automation through `uv run <command>` and CI workflows to ensure scripts execute inside the `.venv` environment.
- Persist raw API JSON in an object store (`data/raw/youtube/`) for reproducibility.
- Normalise into relational tables (channels, videos, playlists, topics) via ETL jobs.
- Record `fetched_at`, `source_endpoint`, and checksum hashes to detect changes.

## Error and Backoff Policies
- Respect rate limits using exponential backoff when encountering HTTP 403 or 429.
- Log quota consumption per job run.
- Alert (CLI or issue tracker) when quota usage exceeds 70 percent of daily budget.

## Credential Management
- Store API keys or OAuth secrets in `.env` (excluded via `.gitignore`).
- Use the included `sample.env` as a template and keep the real `.env` out of version control.
- Populate `.env` as follows:
  1. Duplicate `sample.env` to `.env`.
  2. Add your key as `YOUTUBE_API_KEY=your-key` or `YOUTUBE_API_KEY="your-key"`. Both forms will be supported by the loader.
  3. Optional credentials (OAuth client ID/secret) can follow the same pattern.
  4. Reload your shell or use `uv run` commands so the process sees the updated variables.
- Introduce `python-dotenv` or a minimal loader to read `.env` when scripts run; document any additional variables alongside future features.

## Roadmap
1. Register Google Cloud project and enable YouTube Data API v3.
2. Implement minimal Python client (`src/ytfauna/integrations/youtube.py`) with typed responses.
3. Build CLI script to fetch and cache channel metadata.
4. Add video ingestion workflow with pagination and stateful checkpoints.
5. Integrate structured logging and persistent storage layer.
6. Document manual enrichment procedures for relationships and tags.
7. Ensure automation (CI, scripts) uses `uv run` or equivalent bootstrap to avoid missing dependencies.
8. Implement `.env` loading in ingestion scripts and document any new required variables.
