---
source: https://www.twingate.com/docs/openclaw-docker-compose
type: docs
fetched: 2026-12-20
source_version: dc0f7bd34b1bc8952e3d70dc9a7b0942e8f6b9818aca694c6206613eee00c40a
trust: official
---

# How to Set Up and Secure OpenClaw with Docker Compose

## Summary
Deploys OpenClaw (formerly ClawdBot/MoltBot), an AI-powered WhatsApp/Telegram assistant, on any Docker host using Docker Compose with a Caddy reverse proxy. Optionally adds a Twingate Connector for Zero Trust remote/team access with no public ports, SSH tunnels, or VPN. Takes about 10 minutes for local-only and 20 minutes with remote access.

## Key Information
- Architecture: the `openclaw-gateway` binds to `localhost:18789` inside its container. Caddy and the CLI share its network namespace (`network_mode: "service:openclaw-gateway"`). Only port 80 is mapped to the host, bound to `127.0.0.1`.
- The Twingate Connector runs with `network_mode: host` (required) and a sysctl for ICMP ping support.
- Bind mounts: `./config` → `/home/node/.openclaw`, `./workspace` → `/home/node/.openclaw/workspace`.
- The CLI service uses the `cli` profile, so it only runs on demand.
- The Twingate Resource points to the Docker host IP, protocol HTTP, port **80** (not 18789).

## Prerequisites
- Docker Engine 20.10+ or Docker Desktop
- Docker Compose v2 (`docker compose`, not `docker-compose`)
- 4GB+ RAM, 10GB+ disk
- An Anthropic or OpenAI API key
- For remote access: a Twingate account

## Step-by-Step
1. Create `~/openclaw-docker` with `config/` and `workspace/` subdirectories.
2. Create a `Caddyfile`: `:80 { reverse_proxy localhost:18789 }`
3. Create `docker-compose.yml` with services `openclaw-gateway` (image `ghcr.io/openclaw/openclaw:latest`, healthcheck on `http://localhost:18789/health`), `openclaw-cli` (entrypoint `node openclaw.mjs`), and `caddy` (`caddy:latest`, Caddyfile mounted read-only).
4. Create `.env` with the provider API key and an empty `OPENCLAW_GATEWAY_TOKEN`.
5. Run `docker compose run --rm openclaw-cli onboard`.
6. Run `docker compose run --rm openclaw-cli dashboard --no-open` to get the token, then put it in `.env`. It is also stored at `./config/gateway-token`.
7. Run `docker compose up -d` and `docker compose ps`.
8. Open `http://localhost/?token=<token>`.
9. **Remote access (optional):**
   - Add the `twingate-connector` service (`twingate/connector:latest`).
   - In the Admin Console, create a Remote Network and generate Docker Connector tokens.
   - Add the tokens to `.env`.
   - Run `docker compose up -d twingate-connector`.
   - Verify the Connector shows Connected.
   - Create a Resource (host IP, HTTP, port 80) and assign access to a group.
   - Connect from a device with the Twingate Client and browse to `http://<host-ip>/?token=<token>`.

## Configuration Values
- `CLAUDE_AI_SESSION_KEY`: Anthropic key
- `OPENAI_API_KEY`: OpenAI key (set only one provider)
- `OPENCLAW_GATEWAY_TOKEN`: gateway auth token
- `TWINGATE_NETWORK`: network name only, without `.twingate.com`
- `TWINGATE_ACCESS_TOKEN`, `TWINGATE_REFRESH_TOKEN`: from the Admin Console
- `TWINGATE_LOG_LEVEL=3`, `TWINGATE_LOG_ANALYTICS=v3`
- sysctl: `net.ipv4.ping_group_range: "0 2147483647"`

## Gotchas
- Resource address by environment:
  - Local/homelab: the machine's local IP.
  - VPS/cloud: the host's private IP.
  - Docker Desktop: `host.docker.internal` on macOS/Windows, or the host IP on Linux.
- Port 80 conflicts: check with `lsof -i :80`.
- Linux volume permission errors: `chown -R $(id -u):$(id -g) config/ workspace/`.
- A 401 or "Invalid token" error usually means a wrong or stale token. Re-run the dashboard command, update `.env`, restart the gateway, and clear the browser cache.
- If the Connector is disconnected, check its logs and regenerate the tokens if they are expired.
- Back up `config/`, `workspace/`, `.env`, `docker-compose.yml`, and `Caddyfile` before updating.
- Update with `docker compose pull`, then `docker compose up -d --force-recreate`.
- `.env` holds secrets, so keep it protected.

## Related Docs
- Connector Deployment Options (https://www.twingate.com/docs/connector-deployment)
- Remote Network Best Practices (https://www.twingate.com/docs/remote-network-best-practices)
- Docker Compose Source Files (https://github.com/Twingate-Community/openclaw-secure-access/tree/main/docker-compose)
- OpenClaw security docs (https://docs.openclaw.ai/security)
- OpenClaw documentation (https://docs.openclaw.ai)
- OpenClaw Getting Started (https://docs.openclaw.ai/start/getting-started)
- OpenClaw Model Providers (https://docs.openclaw.ai/concepts/model-providers)