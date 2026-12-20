---
source: https://github.com/Twingate-Solutions/twingate-mdm-connector
type: github
fetched: 2026-12-20
source_version: 836841a6815d5e25927af2052db33d5c84bbeb5b
trust: official
---

# Twingate MDM Connector

## Summary
Open-source middleware that marks devices as trusted in Twingate by cross-referencing MDM and EDR providers. On a schedule it pulls each enabled provider's device inventory, matches devices to Twingate by serial number, and sets `isTrusted: true` on devices that pass the compliance rules. It runs as a stateless Docker container with no database and never untrusts a device. The project is a working example and foundation, provided under Apache 2.0 without warranty.

## Key Information
- Providers: NinjaOne, ManageEngine (cloud and on-prem), Sophos, CrowdStrike, Automox, JumpCloud, FleetDM, Mosyle, Datto RMM, Rippling, plus a "Manual" rules-only evaluator.
- Tested per the README: NinjaOne, ManageEngine cloud, JumpCloud, Manual. The other providers may be implemented but not verified against a live instance.
- Sync cycle: providers are fetched in parallel, indexed by normalised serial (`strip().upper()`), untrusted active Twingate devices are fetched, matched in memory, then `deviceUpdate` mutations are sent. A failed mutation is logged and skipped.
- Trust modes: `any` (compliant in at least one provider) or `all` (compliant in every provider that recognises the device).
- Notifications: optional SMTP email (error alerts, daily digest) and HTTP webhooks (`raw`, `slack`, `teams`, `discord`, `pagerduty`, `opsgenie`), with optional HMAC-SHA256 signing.
- Image: `ghcr.io/twingate-solutions/twingate-mdm-connector:latest`

## Prerequisites
- Docker (or Docker Compose).
- A Twingate API key with Devices Read + Write scopes.
- Credentials for at least one enabled provider.

## Usage / Step-by-Step
1. Create `config.yaml` with `twingate` and `providers` (optionally `trust`, `sync`, `logging`).
2. Run the container, mounting the config read-only and passing secrets as env vars:
   ```bash
   docker run --rm \
     -v "$(pwd)/config.yaml:/app/config.yaml:ro" \
     -e TWINGATE_API_KEY=your-key \
     -e NINJAONE_CLIENT_ID=your-id \
     -e NINJAONE_CLIENT_SECRET=your-secret \
     ghcr.io/twingate-solutions/twingate-mdm-connector:latest
   ```
3. Or use Docker Compose with `restart: unless-stopped`, the config volume, an `env_file`, and an optional healthcheck.
4. Set `sync.dry_run: true` first to log decisions without changing Twingate.

## Configuration Values
| Key | Default | Notes |
| --- | --- | --- |
| `twingate.tenant` | — | Part of the Admin Console URL before `.twingate.com` (`acme` or `acme.us1`) |
| `twingate.api_key` | — | Devices Read + Write |
| `trust.mode` | `any` | `any` or `all` |
| `trust.max_days_since_checkin` | `7` | `null` disables the recency check |
| `sync.interval_seconds` | `300` | Sync frequency |
| `sync.dry_run` | `false` | Log only |
| `logging.level` | `INFO` | `DEBUG`, `INFO`, `WARNING`, `ERROR` |
| `HEALTHZ_PORT` (env) | unset | Enables an HTTP server returning 200 on every request |
| `smtp.templates_dir` | — | Custom email templates |
| `notifications.webhooks` | — | List of webhook destinations |

Any config value can be written as `${ENV_VAR}`.

## Gotchas
- If a referenced `${ENV_VAR}` is unset, the connector exits with an error.
- Devices matched in zero providers are never trusted.
- If a provider returns duplicate serials, the most recently seen record wins.
- A failing provider is skipped for that cycle rather than stopping the connector.
- All provider records are held in memory during matching. This is fine for around 10,000 devices per provider; for larger fleets the README suggests filing an issue.
- Serial numbers in emails are partially masked.
- Manual/evaluator providers are called once per untrusted device rather than fetching an inventory.

## Related Docs
- docs/configuration.md (full reference, manual provider rules)
- docs/providers/ (per-provider setup guides)
- docs/notifications.md
- docs/adding-a-provider.md
- docs/testing/overview.md
- CONTRIBUTING.md
- Twingate (https://www.twingate.com/)