---
source: https://github.com/Twingate-Solutions/twingate-client-userspace-spacelift
type: github
fetched: 2026-12-20
source_version: d50c5dfa0f236065a664e76cc6bf5255beede99f
trust: official
---

# Twingate-Solutions/twingate-client-userspace-spacelift

## Summary
Example showing how to reach private TCP resources (Postgres, MySQL, SSH, etc.) from Spacelift CI/CD runners using Twingate's userspace networking mode. It needs no root, TUN device, or NET_ADMIN. The Twingate client runs as an HTTP CONNECT proxy, and proxytunnel bridges local TCP tools through it. A Docker Compose setup is included for local validation.

## Key Information
- Data path: `psql` -> proxytunnel (local TCP port) -> `twingated` (HTTP proxy 127.0.0.1:9999) -> Twingate network -> private resource.
- All three components run as processes in one runner container, started by `init.sh`, which is called from the `before_init` hook in `.spacelift/config.yml`.
- Runner image: Ubuntu 22.04 with `twingated`, proxytunnel, `postgresql-client`, and `procps`. It runs as user `spacelift` (UID 1983) with a home directory.
- If `TUNNEL_DEST` is unset, only the HTTP proxy starts. Tools that honor `http_proxy`/`https_proxy` can use it directly.
- CI (`.github/workflows/docker-build.yml`) builds on PR and pushes `latest` plus commit SHA tags to Docker Hub on merge to main.
- License: MIT.

## Prerequisites
- Twingate account with a resource for your database
- Twingate service account with access to that resource
- Twingate connector in the same network as the database
- Spacelift account
- Docker Hub account to host the runner image

## Usage / Step-by-Step
**Local validation**
1. `cp .env.example .env` and fill in all values, including the full service key JSON.
2. `docker compose up`. This starts `twingate-client`, `db-local` (proxytunnel), and `app` (psql smoke test).

**Spacelift**
1. Build for AMD64 and push: `docker build --platform linux/amd64 -t <user>/spacelift-twingate:latest .`, then `docker push` the same tag.
2. Set `runner_image` in `.spacelift/config.yml` to your image, with `before_init: ["init.sh"]`.
3. Create a Terraform stack on branch `main` using that image.
4. Add the environment variables below via stack settings or a Context.
5. In the stack's Tasks tab, run a `psql` query against `127.0.0.1:$TUNNEL_LOCAL_PORT`. Expect `connection_ok = 1`.

## Configuration Values
| Variable | Required | Notes |
|---|---|---|
| `TWINGATE_SERVICE_KEY` | Yes (secret) | Full service key JSON |
| `TUNNEL_DEST` | No | e.g. `db.internal:5432` |
| `TUNNEL_LOCAL_PORT` | If `TUNNEL_DEST` set | Local listen port |
| `TWINGATE_PROXY_PORT` | No | Default `9999` |
| `DB_USER`, `DB_PASSWORD` (secret), `DB_NAME` | Smoke test | Testing only |

GitHub secrets for CI: `DOCKERHUB_USERNAME`, `DOCKERHUB_TOKEN`.

## Gotchas
- Spacelift public workers are AMD64, so build with `--platform linux/amd64`.
- Don't use `--no-create-home` for the user; Spacelift needs the home directory for `.terraformrc`.
- Background processes in inline hooks break under `dash`, which is why `init.sh` is used.
- `/run/user/1983` must exist and be owned by UID 1983.
- "tunnel not ready" is often a timing issue; increase `sleep 12` in `init.sh`.
- Logs go to `/tmp/twingate.log` and `/tmp/proxytunnel.log`; view them by running a Task with `cat`.
- After adding or changing `init.sh`, rebuild and push the image, then click Sync on the stack.
- For MySQL, install `mysql-client` in the Dockerfile and set the port to 3306.

## Related Docs
- Twingate Userspace Networking
- Twingate Headless Client
- Spacelift Runtime Configuration
- Spacelift Docker Integration
- Spacelift Tasks