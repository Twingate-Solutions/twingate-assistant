---
source: https://www.twingate.com/docs/gateway-audit-logs
type: docs
fetched: 2026-12-27
source_version: 40485203587bcbef5dc2b875156a54dcaa38814ecd2e0d8adc6886621a24e91a
trust: official
---

# Gateway Audit Logs

## Summary
The Twingate Gateway writes one JSON-line audit event for every connection, request, and session it proxies. Each event is attributed to a Twingate user or Service Account, the device, and the Resource. Logs stay in your environment and are never uploaded to Twingate.

## Key Information
- One JSON object per line, so any log shipper that can tail a file can forward events to a SIEM or object storage.
- Captures protocol-level activity (Kubernetes API requests, SQL statements, SSH commands) beyond what Twingate network logs show.
- One connection (`conn_id`) can carry many events, such as several `kubectl` requests.
- Protocol-specific fields live in an object named for the protocol:
  - `http` for Kubernetes and Web App Resources
  - `postgresql` for PostgreSQL
  - `ssh` for SSH

## Prerequisites
- A deployed Twingate Gateway (see Gateway docs, https://www.twingate.com/docs/gateway).

## Configuration Values (Schema Fields)
| Field | Type | Notes |
|---|---|---|
| `ts` | string | UTC ISO 8601 with milliseconds |
| `category` | string | `audit` or `session_recording` |
| `event` | string | Protocol-prefixed type, e.g. `http.request`, `pg.connect`, `ssh.connect` |
| `version` | string | Schema version |
| `conn_id` | string | Twingate connection ID |
| `user.id` | string | User ID, or Service Key ID for a Service Account |
| `user.username` | string | Twingate username |
| `user.groups` | array | Names of Groups granting access to the Resource |
| `device.id` | string | Empty for a Service Account |
| `resource.id` | string | Resource ID |
| `resource.type` | string | `KUBERNETES`, `WEB_APP`, `POSTGRESQL`, or `SSH` |
| `resource.address` | string | Resource address in Twingate |
| `error` | string | Present only when the Gateway could not complete the action |

Example event names: `pg.connect`, `http.request`, `ssh.connect`.

## Gotchas
- A failed Gateway action keeps its event name and adds `error`. Example: `pg.connect` with `"error": "login_rejected"` when the database rejects the Gateway's login.
- Errors returned by the Resource itself (failed SQL, HTTP error responses) are not Gateway failures. Look for them in protocol fields such as `postgresql.error_code` or `http.status_code`, not in `error`.
- `device.id` is empty for Service Accounts.
- For Service Accounts, `user.id` holds the Service Key ID rather than a user ID.
- `category` of `session_recording` marks interactive session recordings, which are separate from standard audit events.

## Related Docs
- Export Audit Logs (https://www.twingate.com/docs/gateway-audit-logs-export): write audit logs to a file and export them to a SIEM or object storage.
- Session Recordings (https://www.twingate.com/docs/gateway-session-recordings): store and replay recordings of interactive sessions.
- Gateway (https://www.twingate.com/docs/gateway)