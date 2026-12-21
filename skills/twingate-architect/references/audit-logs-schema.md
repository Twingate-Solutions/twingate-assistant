---
source: https://www.twingate.com/docs/audit-logs-schema
type: docs
fetched: 2026-12-20
source_version: b8b5d6bd6312f4618f1eac9cf7577743b360409007fa75383b798f78d16ea10a
trust: official
---

# Audit Logs Schema

## Summary
Defines the JSON schema for Twingate audit log events, both as downloaded from the Admin Console and as delivered through Cloud Sync. Each event has a version, time, actor, action, and up to two targets, and each target type has its own schema.

## Key Information
- **Two formats**: downloaded logs use the event object at the root. Cloud Sync wraps it as `{"event_type": "audit_log", "event": {...}}`.
- **Format differences**:
  - Downloaded: `time` is `"2021-08-15 14:30:00.00 UTC"`, `version` is the string `"1"`, and actor types are lowercase-first (`user`, `publicAPIKey`, `SCIM`, `idpSync`, `Twingate`).
  - Synced: `time` is ISO 8601 (`2021-08-15T14:30:00.123456+00:00`), `version` is the number `1`, and actor types are capitalized (`User`, `PublicAPIKey`, `SCIM`, `IdpSync`, `Twingate`).
- **Top-level fields**: `version`, `time` (UTC), `actor`, `action`, `targets`.
- **actor**: `type`, `id`, `info` (`email`, `name`), `ip` (only when known).
  - For a `Twingate` actor, `type` is the only field.
  - For an API key actor, `info` contains only `name` (the key name).
- **action values**: `create`, `edit`, `delete`, `add_relation`, `remove_relation`, `unlock`, `approve`, `reject`.
- **targets**: up to two objects per event. Each has `version` (`"1.0"`), `type`, `name`, and `id`.

## Target Schemas (type: extra fields)
- **RemoteNetwork**: `location`, `isActive`
- **Connector**: `remoteNetwork` {`id`, `name`}
- **Resource**: `address` {`type`, `value`}, `protocols` {`allowIcmp`, `tcp`/`udp` each with `policy` and `ports`}, `isActive`
- **PublicAPIKey**: `permission`, `allowedIpRanges`
- **User**: `email`, `isAdmin`, `isActive`
- **Group**: no extra fields
- **Device**: `platform`, `osName`, `serialNumber`, `user` {`id`, `email`, `name`}, `trustedState`, `activeState`, `clientVersion`, `nodeType`
- **ServiceAccount**: no extra fields
- **ServiceAccountKey**: `state`, `serviceAccount` {`id`, `name`}

## Configuration Values
- `PublicAPIKey.permission`: `read only`, `read write`, `provision`
- `ServiceAccountKey.state`: `active`, `expired`, `revoked`
- Example Device values: `trustedState` `NOT_VERIFIED`, `activeState` `Active`, `nodeType` `CN`
- Example Resource values: address type `DNS`, protocol policy `ALLOW_ALL`

## Gotchas
- Parsers that handle both downloaded and synced logs must normalize the differences in actor type casing, `version` type, and `time` format.
- `actor.ip` may be absent.
- `Twingate` actors have no `id`, `info`, or `ip`.
- `targets` may contain at most two objects, so don't assume a fixed count.

## Related Docs
- Cloud Sync (https://www.twingate.com/docs/cloud-events-sync)