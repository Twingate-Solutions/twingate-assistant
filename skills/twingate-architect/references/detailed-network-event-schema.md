---
source: https://www.twingate.com/docs/detailed-network-event-schema
type: docs
fetched: 2026-12-20
source_version: e1b4db1f6f86b6442da4aab98a750e1eac63320c1d967e8d28c27c53db665cf9
trust: official
---

# Detailed Network Event Schemas

## Summary
Reference for the two network event formats Twingate produces: the Admin Console CSV export (one row per completed connection) and the Cloud Sync JSON format (one line per event, with possibly multiple events per connection). Use it to map fields when parsing exports or building SIEM/log pipeline ingestion.

## Key Information

**Admin Console CSV**
- One line per network event, regardless of duration or data volume.
- A connection appears only after it has completed.
- Columns:
  - Timing: `start_time`, `end_time` (empty on error)
  - Identity: `user`, `user_id`, `device_id`, `client_ip` (public IPv4)
  - Connector: `connector`, `connector_id`
  - Resource: `resource_ip` (empty on DNS error), `resource_port`, `resource_domain` (empty if connected by IP), `resource_id`
  - Connection: `protocol` (`tcp`, `udp`, `icmp`), `status`, `bytes_transferred`, `bytes_received` (both empty on error)
  - Network and rule: `remote_network`, `remote_network_id`, `applied_rule`
  - Relay: `relays`, `relay_ips`, `relay_ports`
  - Service accounts: `service_account`, `service_account_id`, `service_account_key`, `service_account_key_id`
- `status` values: `DNS_ERROR`, `CONNECTION_FAILED`, `NORMAL`.
- `resource_id` is the ID of the defined Resource. For a wildcard Resource such as `*.twingate.com`, every matching connection shares the same ID.
- `applied_rule` is the name of the matching Resource definition (e.g. `*.twingate.com` for a connection to `foo.twingate.com`).

**Cloud Sync JSON**
- One event per line.
- Top-level structure: `event_type` is `network_access`, and the `event` object holds the details.
- `event` fields: `version` (1), `time` (ISO 8601, UTC), `status`, `connection`, `connector`, `remote_network`, `resource`, `relays`, `device`, `user`, `service_account`, `location`.
- `status` values: `established_connection`, `closed_connection`, `denied_access`, `failed_to_connect`.
- `connection`: `id`, `client_ip`, `protocol`, `bytes_received`, `bytes_transferred`, `error_message` (optional).
- `resource`: `address`, `applied_rule`, `id`, `ip`, `port`.
- `relays`: array of `{ip, name, port}`.
- `device`: `{id, name}`.
- `user`: `{id, email}`.
- `service_account`: `{id, name, key, key_id}`.
- `location`: `{lat, lon}`.

## Prerequisites
- Admin Console access for CSV export.
- Cloud Sync configured for JSON export (see Related Docs).

## Configuration Values
None. This page is a schema reference only.

## Gotchas
- One connection can produce multiple JSON events (e.g. `established_connection` then `closed_connection`). Correlate them via `connection.id`. CSV does not do this.
- `error_message` appears only when status is `denied_access` or `failed_to_connect`.
- Each event has either `user` or `service_account`, never both. Treat the other as absent.
- `device` is omitted for Service Account connections.
- `relays` is an empty list when no Relay was used.
- `location` is optional and is approximate, derived from IP geolocation.
- CSV fields for bytes and `end_time` are empty on errors, so handle nulls.
- CSV `status` values are uppercase and differ from the JSON `status` values.

## Related Docs
- Cloud Sync (https://www.twingate.com/docs/cloud-events-sync)