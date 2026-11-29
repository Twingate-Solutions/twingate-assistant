---
source: https://github.com/Twingate-Solutions/twingate-fleet-commander
type: github
fetched: 2026-11-29
source_version: effa0af4844c5f9300dabf26fd45cf53b0680b27
trust: official
---

# Twingate-Solutions/twingate-fleet-commander (Fleet Commander)

## Summary
Fleet Commander (FC) is a single-host, containerized control plane that autoscales Twingate Connectors per Remote Network. It runs an async control loop that discovers managed Connector containers, collects load and liveness signals, and provisions, drains, restarts, or replaces Connectors. It is an example project provided as-is, with no support or warranty (Apache 2.0).

## Key Information
- Actuates via the local Docker socket. The Twingate GraphQL Admin API creates and deletes the logical Connector and mints its tokens.
- FC self-provisions Connectors up to `min_connectors`. There are no seed Connectors and no connector tokens in `.env`.
- Compute backend is set explicitly by `FC_PLATFORM`: `docker` (default), `ecs`, or `aci`. There is no auto-detection.
- Services: `fc` (manager, status UI, `/metrics`), `janus` (Connector version updater), and optional `log-shipper` (the `shipping` compose profile).
- Endpoints on port 8080 (loopback by default): `/` (status UI), `/healthz`, `/readyz`, `/metrics`.
- Observability: one JSON event per line to stdout, including a per-cycle `loop.cycle.complete` heartbeat, plus Prometheus metrics.
- Scale-up trigger policy `scale_up_trigger`: `any`, `mean`, or `quorum` (default, `quorum_fraction` 0.5). Scale-down requires every signal to be at or below its low watermark.
- Manual overrides (scale ±1, cordon/uncordon, replace) are off by default.

## Prerequisites
- A Linux host with Docker (the bootstrap script installs it).
- Twingate network name and an API key.
- For cloud backends: `pip install -e '.[ecs]'` or `pip install -e '.[aci]'`.

## Usage / Step-by-Step
1. Clone the repo and run `./deploy/bootstrap.sh` (interactive, or set `TWINGATE_NETWORK` and `TWINGATE_API_KEY`). It is idempotent.
2. Manual path: `cp .env.example .env`, `cp config/config.example.yaml config/config.yaml`, then `docker compose up -d` (add `--profile shipping` for the log-shipper).
3. Reach the UI over an SSH tunnel: `ssh -L 8080:localhost:8080 <host>`.
4. Teardown: run `docker compose exec fc fc-teardown`, then `docker compose --profile shipping down -v`.

## Configuration Values
- `TWINGATE_NETWORK`: the labels before `.twingate.com` (e.g. `acme` or `acme.us1`).
- `TWINGATE_API_KEY`: Twingate API key.
- `FC_PLATFORM`: `docker`, `ecs`, or `aci`.
- `FC_OVERRIDE_ENABLED` (default `false`) and `FC_OVERRIDE_SECRET` (≥16 chars, sent in the `X-FC-Override-Secret` header).
- `TWINGATE_SHIPPER_*`: shipper settings, including `S3_ENDPOINT_URL`, `S3_ACCESS_KEY_ID`, `S3_SECRET_ACCESS_KEY`, and `DOCKER_CONTAINER_NAME_FILTER`.
- `DOCKER_HOST`: used with the socket-proxy variant.
- YAML policy (`config/config.yaml`): connector image, watermarks, windows, cooldowns, floor/ceiling, collectors, labels, and the `janus:` block.

## Gotchas
- The Docker socket is root-equivalent. Treat the host as a trusted control-plane node. The socket-proxy variant narrows the API surface but is not a safe network boundary.
- Connectors are not compose-managed, so plain `docker compose down` leaves them running and registered. Run `fc-teardown` first.
- Removing a Connector below `min_connectors` just triggers an auto-fill. Lower `min_connectors` and restart instead.
- The override secret is a static bearer credential sent in clear text. Use it only behind TLS or loopback, and make sure proxies don't log the header.
- The shipper's default name filter (`twingate/connector`) doesn't match the custom image. Set the filter to a substring of the image you provision.
- A persistently high `hot_connector_max` with one hot Connector indicates a load-balancing problem, not a capacity problem.

## Related Docs
- `documentation/ARCHITECTURE.md`, `documentation/CONFIGURATION.md`, `documentation/OBSERVABILITY.md`
- `documentation/platforms/ecs.md`, `aci.md`, `ec2.md`
- `deploy/cloud-init/README.md`, `deploy/compose/`
- `CONTRIBUTING.md` (gates: `ruff check`, `ruff format --check`, `mypy`, `pytest`)