---
source: https://github.com/Twingate-Solutions/gatorcast/wiki
type: github
fetched: 2026-12-20
source_version: 86088774359aea83fd6ab03448cbb787ddbe8020
trust: official
---

# Gatorcast Wiki: Architecture, Configuration and Data Model

## Summary
Gatorcast is a single FastAPI container that ingests Twingate Gateway logs, reassembles session recordings (asciicast v2), stores API-request audits for kubectl, web apps and PostgreSQL, and serves a web UI with search and detection. This wiki covers data flow, session lifecycle, the SQLite data model, background jobs, retention and settings. The source material was truncated, so later sections (the rest of the data model, security model, retention) are not covered here.

## Key Information
- Push-based: Gatorcast exposes `POST /ingest` (bearer token) and a syslog TCP listener. It never reaches back into the Gateway, Docker or Kubernetes.
- Three line formats are classified per line: logger-keyed (preview and 2.0.0), category-keyed (newer builds), and legacy envelope records (kept, not extended).
- Pipeline: normalize → classify → in-memory queue → one consumer → per-`conn_id` assembler → storage. Events still queued at process death are lost.
- Storage: SQLite (WAL) at `/data/gatorcast.db` for metadata; `casts/<conn_id>.cast` and `<conn_id>.txt.enc` on the volume. Recording content is never in SQLite or logs.
- Recordings are written as plaintext on each append and encrypted only at seal (if enabled).
- Seal modes: terminal (`session finished`, `asciicast_final`, or close) and reopenable (idle backstop, which a later chunk can resume).
- Connection states: `pending`, `recording`, `api`, `db`, `error`, `empty`. Session statuses: `provisional`, `complete`, `error`.
- Each SSH channel on Gateway 2.0.0 is stored as its own recording.
- Web-app requests are stored with stricter query masking and no detection rules. PostgreSQL rows are plaintext and never encrypted.
- Background jobs (APScheduler): `idle_finalize` every 5–30 s; `retention_purge` every 24 h (first run 24 h after start).
- UI: dashboard, `/search` (one timeline across all kinds), `/systems`, session and cast pages. All frontend assets are vendored.

## Prerequisites
- Docker and Docker Compose (the shipped `docker-compose.yml` is assumed).
- A log shipper (rsyslog omhttp or omfwd, Docker syslog driver, or curl) sending Gateway logs.
- For encryption: a base64 32-byte key (`openssl rand -base64 32`).

## Configuration Values
Secrets belong in `.env`. Nine variables are set in `docker-compose.yml`, which overrides `.env`, so change them there: `HTTP_PORT`, `SYSLOG_TCP_PORT`, `DATA_DIR`, `IDLE_TIMEOUT_SECONDS`, `SESSION_MAX_IDLE_SECONDS`, `RETENTION_DAYS`, `RETENTION_MAX_GB`, `LOG_LEVEL`, `ENCRYPTION_ENABLED`.

| Variable | Default |
| --- | --- |
| `HTTP_PORT` | `8080` |
| `SYSLOG_TCP_PORT` | `6514` (`0` disables) |
| `DATA_DIR` | `/data` |
| `IDLE_TIMEOUT_SECONDS` | `120` (sweep cadence only) |
| `SESSION_MAX_IDLE_SECONDS` | `3600` |
| `RETENTION_DAYS` | `90` (`0` keeps everything) |
| `RETENTION_MAX_GB` | `0` (disabled) |
| `LOG_LEVEL` | `info` |
| `INGEST_TOKEN` | placeholder; set your own |
| `UI_AUTH_USERNAME` / `UI_AUTH_PASSWORD` | `admin` / placeholder |
| `ENCRYPTION_ENABLED` | `false` |
| `GATORCAST_MASTER_KEY` | unset; required with encryption |
| `DETECTION_ENABLED` | `true` |
| `BACKFILL_ON_STARTUP` | `true` |
| `SEARCH_PAGE_SIZE` | `50` |
| `SEARCH_REGEX_MAX_CANDIDATES` | `2000` |
| `KUBECTL_ACTIVITY_GAP_SECONDS` | `900` |
| `KUBECTL_ACTIVITY_MAX_SECONDS` | `14400` |

## Gotchas
- `/ingest` returns `200` with counts even when lines are dropped. Gatorcast older than 0.6.0 silently drops all Gateway 2.0.0 lines, so upgrade Gatorcast before the Gateway.
- `SESSION_MAX_IDLE_SECONDS` must exceed the Gateway's flush interval.
- In-progress recordings are plaintext at rest until sealed.
- Gatorcast requires `0 < KUBECTL_ACTIVITY_GAP_SECONDS <= KUBECTL_ACTIVITY_MAX_SECONDS`, otherwise it refuses to start.
- `conn_id` is client-supplied; unsafe values are replaced by a hashed `unsafe-` id.
- A clean shutdown does not seal sessions; they are re-adopted on next start.
- `RETENTION_MAX_GB` counts recording bytes only.

## Related Docs
Installation, Configuration, Ingestion Overview, Search and Detection, Encryption at Rest, Retention, Troubleshooting, PostgreSQL, Web Apps, kubectl Activity, Data Model, Detection Rules (no URLs given in the source).