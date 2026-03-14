# YT World Fauna Analysis

A public knowledge base and analytics toolkit for cataloguing political YouTubers ("YT fauna"), their content, networks, and metadata.

## Objectives
- Maintain a structured directory of YouTube creators with rich, extensible metadata.
- Track channel statistics and publishing activity via the YouTube Data API v3 and vetted secondary sources.
- Capture relationships, collaborations, and ideological tagging to support qualitative analysis.
- Provide open tooling for research and reporting on the political YouTube landscape.

## Repository Layout
- `docs/` - living documentation (vision, data model, API plan, research journal).
- `src/` - Python package for data ingestion, enrichment, and serving (to be scaffolded).
- `scripts/` - operational scripts and utilities.
- `tests/` - automated tests for data pipelines and services.

## Workflow Notes
- Always activate the project virtual environment before manual commands: `.\\.venv\\Scripts\\Activate.ps1` (Windows PowerShell) or `source .venv/bin/activate` (Unix shells).
- Prefer automation via `uv run <command>` (e.g., `uv run pytest`, `uv run python scripts/foo.py`) to ensure the `.venv` environment is bootstrapped automatically.
- Record session summaries, open questions, and next tasks in `docs/journal.md`.
- Update `docs/data-model.md` and `docs/yt-api-plan.md` as schemas or API usage evolve.
- Track noteworthy changes in `CHANGELOG.md`; tag releases once the project stabilises.
- Keep sensitive credentials (API keys, tokens) outside the repository; use environment variables or a secret manager.

## Technology Choices
- Primary language: Python 3.11+ for data ingestion, analysis, and service layers.
- Package management: uv (keep `.venv` via `uv venv`, synchronise packages with `uv sync`, execute commands with `uv run`).
- Optional frontend layer (React/TypeScript) can be introduced later for interactive exploration.

## Getting Started
1. Clone the repository.
2. Create the local virtual environment if it does not exist: `uv venv .venv`.
3. For manual work, activate the environment: `.\\.venv\\Scripts\\Activate.ps1` (Windows PowerShell) or `source .venv/bin/activate` (Unix shells).
4. Install project and developer dependencies: `uv sync --extra dev`.
5. Run project commands via `uv run …` to automatically bootstrap the environment.
6. Follow the API plan in `docs/yt-api-plan.md` to obtain credentials and configure environment variables.
7. Run the initial data ingestion scripts (to be added) or explore documentation in `docs/`.

## Roadmap Snapshot
- Define the conceptual data model and storage strategy.
- Implement the YouTube API client and persistent caching layer.
- Ingest initial seed list of creators and enrich with manual research.
- Build tagging and relationship mapping workflows.
- Publish dashboards or reports for public consumption.

## Contributing
Contributions, issues, and feature suggestions are welcome. Please document context in `docs/journal.md` and propose updates via pull requests. A detailed contribution guide and code of conduct will follow as the project matures.
