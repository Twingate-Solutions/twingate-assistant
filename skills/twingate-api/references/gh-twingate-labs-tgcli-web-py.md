---
source: https://github.com/Twingate-Labs/tgcli-web-py
type: github
fetched: 2026-11-29
source_version: 663036bc90de254cb071194c99da373bf3ba27ef
trust: official
---

# tgcli-web-py

## Summary
Browser-based explorer for Twingate, built on the Twingate CLI (tgcli) Python library. It is a single-file FastAPI app with an embedded SPA frontend that lets you browse, export, and import tenant configurations through a local web interface. All API logic (queries, pagination, rate limiting, retry) stays in the CLI, which the web app imports directly rather than shelling out to.

## Key Information
- Features: entity browsing with search/filter/sort, bulk Fetch All with 429 handling, ZIP export, ZIP import with diff review and conflict resolution, health dashboard (7 categories), saved sessions for multiple tenants, self-update from Settings, three themes (dark, light, WCAG AAA).
- Browse and export are supported for all listed entity types (Remote Networks, Connectors, Groups, Resources, Service Accounts, Service Account Keys, Users, Certificate Authorities, Gateways, Webhooks, DNS Security, Access Requests, Devices, Security Policies, Serial Numbers).
- Import is supported for Remote Networks, Connectors, Groups, Resources, Service Accounts, Users, Gateways, and Webhooks. It is not supported for Service Account Keys, Certificate Authorities, DNS Security, Access Requests, Devices, Security Policies, or Serial Numbers.
- New entity types added to the CLI appear in the web UI automatically.
- Session credentials are stored via the system keyring.

## Prerequisites
- Docker, or Python 3.9+ for pip install.
- A Twingate API key (the README links to the Twingate API overview docs).
- Tenant name: the subdomain of your Twingate URL (`acme` for `acme.twingate.com`).

## Usage / Step-by-Step
**Docker**
```bash
docker run -p 8080:8080 \
  -e TWINGATE_API_KEY=tgp_xxxxxxxxxxxxxxxxxxxx \
  -e TWINGATE_TENANT=acme \
  ghcr.io/twingate-labs/tgcli-web
```
Open http://localhost:8080.

**Docker Compose**: put `TWINGATE_API_KEY` and `TWINGATE_TENANT` in a `.env` file, then run `docker compose up -d`. The `tgcli-data` volume persists sessions; `docker compose down -v` resets them.

**Kubernetes**
```bash
kubectl create namespace tgcli-web
kubectl -n tgcli-web create secret generic tgcli-web-secret \
  --from-literal=TWINGATE_API_KEY=tgp_xxxxxxxxxxxxxxxxxxxx \
  --from-literal=TWINGATE_TENANT=acme
kubectl apply -k k8s/
kubectl -n tgcli-web port-forward svc/tgcli-web 8080:80
```
Update after a new image: `kubectl -n tgcli-web rollout restart deployment/tgcli-web`.

**pip**
```bash
pip install git+https://github.com/Twingate-Labs/tgcli-web-py.git
tgcli-web serve
```
Then enter tenant name and API key in the UI. The CLI is installed as a dependency.

**Update**: Settings → Check for Updates → Update Now → Restart Server, or `pip install --upgrade git+https://github.com/Twingate-Labs/tgcli-web-py.git`.

## Configuration Values
| Name | Required | Default | Purpose |
|---|---|---|---|
| `TWINGATE_API_KEY` | No | none | API key; with `TWINGATE_TENANT`, auto-creates a session on startup |
| `TWINGATE_TENANT` | No | none | Tenant subdomain |
| `TWINGATE_HOSTNAME` | No | `twingate.com` | Custom hostname for staging/dev |

CLI flags: `tgcli-web serve --port 3000 --host 0.0.0.0` (default port 8080).

## Gotchas
- Linux headless/CI environments may need a keyring backend: `pip install keyrings.alt` and `export PYTHON_KEYRING_BACKEND=keyrings.alt.file.PlaintextKeyring`. This stores credentials in plaintext.
- Binding to `0.0.0.0` exposes the UI on the network; the README describes it as a local interface.
- Importing is limited to the entity types listed above.

## Related Docs
- Twingate CLI (https://github.com/Twingate-Labs/Twingate-CLI), the upstream library
- Twingate API overview (https://docs.twingate.com/docs/api-overview), for generating an API key
- Docker install docs (https://docs.docker.com/get-docker/)