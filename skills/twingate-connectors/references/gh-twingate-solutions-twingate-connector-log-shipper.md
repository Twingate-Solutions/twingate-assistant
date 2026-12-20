---
source: https://github.com/Twingate-Solutions/twingate-connector-log-shipper
type: github
fetched: 2026-12-20
source_version: cfd3a888d6845f5cc99705feaefe5f283aeda17c
trust: official
---

# twingate-log-shipper

## Summary
A Python service that reads Twingate connector analytics from stdout (Docker or journald), batches them as gzip-compressed NDJSON, and uploads them to an S3-compatible bucket. It is experimental and unsupported: a community resource from Twingate Solutions, not an official product, with no SLA.

## Key Information
- Three modes: Docker sidecar (one connector), Docker host-level (all matching containers, dynamic discovery), and journald (systemd-managed connector).
- On stdout, only lines starting with `ANALYTICS ` are kept. Lines Docker splits at ~16 KB are reassembled.
- Connector stderr is shipped by default; set `TWINGATE_SHIPPER_INCLUDE_STDERR=false` for analytics only.
- Each record has a `_record_type` field (`analytics` or `stderr`). Non-JSON stderr lines are stored as `{"_raw": ..., "_record_type": "stderr"}`.
- S3 key format: `{prefix}/{YYYY}/{MM}/{DD}/{HH}-{MM}_{uuid8}.ndjson.gz` (UTC).
- Works with AWS S3, MinIO, Cloudflare R2, Backblaze B2, DigitalOcean Spaces, etc.
- License: Apache 2.0.

## Prerequisites
- A Twingate connector with `TWINGATE_LOG_ANALYTICS=v2` set.
- An S3-compatible bucket with an access key ID and secret.
- Docker with Compose (Docker modes), or Python 3.12 and systemd (journald mode).

## Usage / Step-by-Step
**Docker sidecar:**
1. Create `.env` with the Twingate credentials (`TWINGATE_NETWORK`, `TWINGATE_ACCESS_TOKEN`, `TWINGATE_REFRESH_TOKEN`) and `S3_BUCKET`, `S3_ACCESS_KEY_ID`, `S3_SECRET_ACCESS_KEY`.
2. `docker compose -f docker-compose.sidecar.yml up -d`
3. `docker compose -f docker-compose.sidecar.yml logs -f twingate-log-shipper`

**Docker host-level:** same as above, but the `.env` needs only the S3 values and you use `docker-compose.host.yml`. The shipper mounts `/var/lib/docker/containers` read-only. Set `TWINGATE_LOG_ANALYTICS=v2` on each connector manually.

**systemd:**
1. Create a venv at `/opt/twingate-log-shipper/venv` and pip-install the package from the repo, constrained by the repo's `requirements.txt`.
2. Create user `twingate-shipper` and add it to the `systemd-journal` group.
3. Write `/etc/twingate/log-shipper.env` (mode 600, owner `root:twingate-shipper`) with `TWINGATE_SHIPPER_MODE=journald` and the S3 settings.
4. Copy `systemd/twingate-log-shipper.service` to `/etc/systemd/system/`, run `daemon-reload`, then `systemctl enable --now twingate-log-shipper`.
5. Add `Environment="TWINGATE_LOG_ANALYTICS=v2"` to the connector unit via `systemctl edit`, then restart the connector.

## Configuration Values
All use the `TWINGATE_SHIPPER_` prefix.
- `MODE` (`auto`|`docker`|`journald`, default `auto`)
- `S3_BUCKET`, `S3_ACCESS_KEY_ID`, `S3_SECRET_ACCESS_KEY` (required)
- `S3_ENDPOINT_URL` (unset = AWS), `S3_REGION` (`us-east-1`), `S3_PREFIX` (`twingate-analytics`)
- `DOCKER_LOG_PATH` (`/var/lib/docker/containers`)
- `DOCKER_CONTAINER_NAME_FILTER` (`twingate/connector`, matched against name or image)
- `DOCKER_DISCOVERY_INTERVAL_SECONDS` (5; range 1–300)
- `DOCKER_MAX_LINE_BYTES` (1048576; min 65536)
- `INCLUDE_STDERR` (`true`)
- `JOURNALD_UNIT` (`twingate-connector.service`)
- `BATCH_INTERVAL_SECONDS` (60; range 10–3600), `BATCH_MAX_EVENTS` (10000), `BATCH_MAX_BYTES` (10485760)
- `UPLOAD_MAX_RETRIES` (3; range 0–10), `UPLOAD_BACKOFF_BASE` (2.0), `UPLOAD_BACKOFF_MAX` (60.0)
- `SHUTDOWN_TIMEOUT_SECONDS` (30)
- `LOG_LEVEL` (`INFO`)

## Gotchas
- Compose `.env` files use short names (e.g. `S3_BUCKET`). With plain `docker run`, use the full `TWINGATE_SHIPPER_*` names.
- Twingate tokens are visible via `docker inspect`. Prefer Docker Secrets or a secrets manager in production.
- Batches are discarded after the maximum upload retries are exhausted.
- stderr may contain connector error text; disable it if you don't want that in the bucket.
- Install against the pinned `requirements.txt`. Unpinned installs can pull a newer botocore whose default checksum some S3-compatible endpoints reject.

## Related Docs
- LICENSE (Apache 2.0) in the repo
- `docker-compose.sidecar.yml`, `docker-compose.host.yml`, and `systemd/twingate-log-shipper.service` in the repo