# Conceptual Data Model

## Core Entities
- **Creator**: Canonical representation of a YouTube personality or organisation; may own multiple channels.
- **Channel**: Specific YouTube channel, linked to a creator; stores metadata and statistics snapshots.
- **Video**: Individual video belonging to a channel; includes statistics, topics, and derived annotations.
- **Tag**: Controlled vocabulary entries describing political orientation, roles, affiliations, or attributes.
- **CreatorTag**: Join entity capturing tag assignments with provenance and confidence.
- **Relationship**: Directed link between creators (collaboration, affiliation, shared organisation, etc.).
- **Source**: Reference to external evidence (YouTube API response, article, manual note) supporting data points.

## Suggested Tables (Relational View)
| Table            | Key Fields                                                                                   |
|------------------|-----------------------------------------------------------------------------------------------|
| `creators`       | `id`, `preferred_name`, `aliases`, `country`, `notes`, `created_at`, `updated_at`             |
| `channels`       | `id`, `creator_id`, `youtube_channel_id`, `title`, `description`, `language`, `status`       |
| `channel_stats`  | `id`, `channel_id`, `fetched_at`, `subscriber_count`, `view_count`, `video_count`, `raw_ref` |
| `videos`         | `id`, `channel_id`, `youtube_video_id`, `title`, `published_at`, `duration`, `raw_ref`       |
| `video_stats`    | `id`, `video_id`, `fetched_at`, `view_count`, `like_count`, `comment_count`, `raw_ref`       |
| `tags`           | `id`, `slug`, `label`, `category`, `description`                                             |
| `creator_tags`   | `creator_id`, `tag_id`, `assigned_at`, `assigned_by`, `confidence`, `source_id`, `notes`      |
| `relationships`  | `id`, `from_creator_id`, `to_creator_id`, `type`, `since`, `source_id`, `notes`               |
| `sources`        | `id`, `kind`, `reference`, `retrieved_at`, `notes`                                           |

## Storage Considerations
- Start with SQLite for local development; migrate to PostgreSQL when multi-user collaboration grows.
- Maintain schema migrations (e.g., Alembic) alongside the Python package.
- Preserve raw API payloads in `data/raw/` for auditing and backfills.

## Tagging Guidelines (Draft)
- Use controlled categories (`ideology`, `profession`, `party`, `region`).
- Allow multiple tags per creator with confidence scores (0.0-1.0).
- Require a `source_id` for every tag to trace evidence.

## Relationship Types (Examples)
- `collaboration` - joint video or stream.
- `organisation` - shared membership or employer.
- `endorsement` - public support or recommendation.
- `opposition` - notable disputes or critiques.

## Next Steps
- Decide on serialization format for manual curation (YAML/JSON vs. direct database entry).
- Define seed tag taxonomy and relationship type enumerations.
- Map additional entities if needed (events, organisations, platforms).

