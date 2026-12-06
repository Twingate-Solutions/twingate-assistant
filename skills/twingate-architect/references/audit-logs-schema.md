---
source: https://www.twingate.com/docs/audit-logs-schema
type: docs
fetched: 2026-12-06
source_version: 13e0d22c97c3820da539d4e6df2df20a4119b7a49a0f469aa76d2e2693dc66f4
trust: official
---

# Audit Logs Schema

## Summary
Twingate audit logs are JSON events describing admin actions (create, edit, delete) on Twingate objects. Each event has a version, timestamp, actor, action, and a list of targets whose schemas vary by object type. For logs synced to S3, events are wrapped in an envelope object.

## Key Information
- **Top-level fields**
  - `version`: root-level schema version (currently `"1"`).
  - `time`: UTC ISO 8601 date-time of the admin action.
  - `actor`: who made the change.
  - `action`: `create`, `edit`, or `delete`.
  - `targets`: array of objects affected by the action.
- **Actor `type`** values: `User`, `API`, `Twingate Support`.
  - `User` actor: `info` has `email` and `name`.
  - `API` actor: `info` has `name` only (e.g., the API key name).
  - `Twingate Support` actor: `info` is `null`.
- **S3 envelope**: `{ "event_type": "audit_log", "event": { ...event... } }`.
- Every target carries its own `version`, `type`, and `id`.

## Target Schemas (by `type`)
- `remoteNetwork`: name, location, isActive.
- `connector`: name, remoteNetwork {id, name}.
- `resource`: name, address {type, value}, protocols {allowIcmp, tcp {policy, ports}, udp {policy, ports}}, isActive.
- `publicAPIKey`: name, permission, allowedIpRange.
- `user`: name, email, isAdmin, isActive.
- `group`: name.
- `device`: name, displayName, platform, osName, serialNumber, user {id, email, name}, isTrusted, clientVersion.
- `serviceAccount`: name.
- `serviceAccountKey`: name, state, serviceAccount (nested service account target).

## Enumerated Values
- `publicAPIKey.permission`: `read only`, `read write`, `provision`.
- `serviceAccountKey.state`: `active`, `expired`, `revoked`, `deleted`.
- `resource.protocols.tcp/udp.policy`: example shows `ALLOW_ALL` with empty `ports` array.

## Gotchas
- The `actor.info` shape differs per actor type; parsers must branch on `actor.type` and handle `null`.
- S3-synced logs need unwrapping from the `event` key before applying the schema.
- `targets` is an array and may contain multiple object types; dispatch on each target's `type`.
- Target schemas are versioned individually; check each target's `version`.
- The page's `targets` example elides contents (`...`); refer to the per-type schemas.

## Related Docs
- No related page links are given in the source material.