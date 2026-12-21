---
source: https://github.com/Twingate-Solutions/gwops
type: github
fetched: 2026-12-20
source_version: eab8113d0ed78e9dad95e609470f4e2c6c4202a4
trust: official
---

# Twingate-Solutions/gwops

## Summary
gwops is a Python asyncio control plane that runs as PID 1 in a container alongside the official Twingate Gateway binary (`twingate/gateway`, pinned to 3.0.0). It manages certificates, syncs Twingate resources from a declarative YAML seed file, renders and supervises the gateway config, and exposes an admin API. It is an example project provided as-is, with no support or warranty, and was developed with an LLM-based coding assistant. Review and test it before any production use.

## Key Information
- Certificates: generates X.509 and SSH CAs on first run, or uses CAs you supply. It mints and renews a TLS leaf covering all upstream addresses and web-app aliases. Public certificate mode supports your own files or ACME issuance (Let's Encrypt, Cloudflare DNS-01).
- Tenant sync: creates, updates and deletes SSH, Kubernetes and web-app resources to match the seed, including group and security policy assignment. It touches only objects it created, never those made in the Admin Console.
- Gateway config: each candidate config is validated by starting the binary on it before swap. The gateway restarts only when the config changes. Renewed certificates hot-reload.
- Web apps: L7 reverse proxy for internal HTTP(S) apps, with optional injection of the Twingate access token and identity headers. A header and TLS policy rejects unsafe combinations.
- Optional recording delivery: SSH and `kubectl exec` recordings and HTTP audit lines go to an HTTP NDJSON receiver, buffered in a bounded on-disk spool.
- Admin API: bearer-authenticated HTTP. Changes persist as overlays on the seed and are reconciled before the response.
- Traffic path: Twingate Client → Connector → gateway on port 8443 → upstreams. The container does not join the Twingate network itself.
- Pinned versions: gateway `3.0.0`, ACME client `goacme/lego:v5.5.2`, base `python:3.12-slim`, hash-locked Python dependencies, GitHub Actions pinned to commit SHAs.

## Prerequisites
- Docker Engine with Docker Compose v2.
- A Twingate tenant with a Remote Network and a healthy Connector that can reach the Docker host on TCP 8443.
- A Twingate API key with read/write access, including resources, certificate authorities and gateways.
- A linux/amd64 host (the image is amd64 only).

## Usage / Step-by-Step
1. Follow the Quickstart (`quickstart/README.md` in the repo), which deploys a first gateway fronting one SSH host.
2. Describe your SSH hosts, Kubernetes API server and web apps in the seed file, mounted read-only at `/config/seed.yaml`.
3. State persists on the `/data` volume.

## Configuration Values
- Secrets, set via environment variables only: `TWINGATE_API_KEY`, `GWOPS_ADMIN_TOKEN`, `GWOPS_AUTOMATION_TOKEN`, `GWOPS_RECORDING_TOKEN`.
- Seed key `admin_api.bind`: defaults to `127.0.0.1` in the container. The quickstart and `seed.example.yaml` set `0.0.0.0`.
- Admin API is published by `compose.yaml` as `127.0.0.1:8081:8081`.
- Full key list: `reference/seed.md` in the repo.

## Gotchas
- The admin API is plain HTTP. Do not expose it on a routable interface without a TLS proxy.
- With the default loopback bind inside the container, the compose publish cannot reach the admin API. Set `admin_api.bind: 0.0.0.0`.
- Shipped recordings are not redacted. Output, URLs and headers reach the spool and receiver as written.
- `docker logs` includes user id, username and groups per connection. Audit lines and recordings never reach it.
- Licensed Apache 2.0, with no warranty.

## Related Docs
In-repo docs: Quickstart, Recipes, Guides (including session recording), Operations (including upgrades and pins), Architecture (including the security model), and Reference (seed, admin API, image, known limitations).