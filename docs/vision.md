# Vision & Scope

## Purpose
Create an open, research-friendly catalogue of political YouTube creators that captures quantitative metrics, qualitative context, and networks in a sustainable, extensible way.

## Guiding Principles
- **Open knowledge**: Everything we compile should remain transparent and reproducible.
- **Traceability**: Every data point must reference its origin (API response, article, manual research).
- **Human-in-the-loop**: Tagging and qualitative insights will combine automation with expert curation.
- **Incremental delivery**: Ship usable slices early (e.g., core data ingest, basic tagging) and iterate.
- **Ethical handling**: Respect platform terms, privacy expectations, and journalistic standards.

## Intended Users
- Investigative researchers tracking political discourse on YouTube.
- Journalists or civic groups monitoring influence networks.
- Community contributors who maintain the dataset and add qualitative insights.

## In-Scope
- Structured catalogue of YouTube creators booked by the project owner.
- Automated collection of channel/video metadata from the YouTube Data API v3.
- Manual and semi-automated tagging of ideology, profession, affiliations, and notable events.
- Knowledge graph elements (collaborations, organisations, shared appearances).
- Documentation, scripts, and tooling for reproducible analysis.

## Out-of-Scope (Initial Phase)
- Real-time monitoring or alerting.
- Full-fledged web UI (may follow later).
- Automated sentiment or transcription analysis of videos.
- Paid data providers beyond the free YouTube API tier.

## Success Criteria
- Core dataset kept current with minimal manual effort.
- Contributors can understand the project quickly through documentation.
- Analysts can query relationships, tags, and statistics without bespoke tooling.
- Community adoption measured via GitHub contributors, issues, or downstream usage.

## Open Questions
- Preferred storage backend (SQLite, PostgreSQL, document store, etc.).
- Strategy for handling multi-channel personalities or shared brands.
- Governance model for validating data contributions.
- Licensing choice for data and code components.
