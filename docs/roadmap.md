# Project Roadmap

## Q4 2025 – Foundation
- Finalise conceptual data model (creators, channels, videos, tags, relationships).
- Implement YouTube API client and basic ingestion workflow for channel metadata.
- Ingest initial seed list of creators (manual CSV/YAML) and persist to local storage (SQLite + raw JSON dumps).
- Set up automated linting/testing (ruff, mypy, pytest) and continuous integration pipeline.
- Document contributor onboarding, including `.venv` activation and `uv` usage.

## Q1 2026 – Data Enrichment
- Extend ingestion to video-level statistics and incremental updates.
- Introduce tagging workflow with confidence scores and provenance tracking.
- Add relationship mapping (collaborations, organisations) with manual and automated sources.
- Build basic CLI or service endpoints to query the catalogue.
- Establish data quality checks and reporting dashboards.

## Q2 2026 – Collaboration and Expansion
- Migrate storage to PostgreSQL (or provide migration path) for multi-user collaboration.
- Launch contributor portal or web UI prototype for browsing and editing entries.
- Integrate additional data sources (Wikipedia, external datasets) with citation tracking.
- Develop governance model for reviewing community contributions.
- Prepare first public dataset release with documentation and licensing.

## Long-Term Aspirations
- Advanced analytics (network graphs, trend analysis, alerts).
- Multimedia enrichment (transcripts, sentiment, topic modelling) pending resource constraints.
- Partnerships with research institutions or civic organisations for sustained maintenance.
