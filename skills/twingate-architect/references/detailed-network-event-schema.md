---
source: https://www.twingate.com/docs/detailed-network-event-schema
type: docs
fetched: 2026-12-06
source_version: ee83e8e74d2a7e42f281b4ec62a645862a4ebf8185203c8ded4f2b5bcb099d7f
trust: official
---

# Detailed Network Event Schemas

**Source:** https://www.twingate.com/docs/detailed-network-event-schema

## Summary
Describes the schema of Twingate network events in two export formats: CSV (downloaded from the Admin Console) and JSON (synced to AWS S3 buckets). Each event is one line/record, regardless of connection duration or data volume, and is reported only after the connection completes.

## Key Information
- **CSV export** (Admin Console): one line per event.
- **S3 sync**: JSON, one event per line, top-level `event_type: "network"` with an `event` object.
- Events are written only once the connection has completed.

### CSV Columns
- **Time:** `start_time`, `end_time` (empty on error)
- **Identity:** `user` (email), `user_id`, `device_id`, `client_ip` (public IPv4)
- **Connector:** `connector`, `connector_id`
- **Resource:** `resource_ip` (empty on DNS error), `resource_port`, `resource_domain` (empty if direct-to-IP), `resource_id`
- **Connection:** `protocol` (`tcp`, `udp`, `icmp`), `status`, `bytes_transferred`, `bytes_received` (both empty on error)
- **Network/rules:** `remote_network`, `remote_network_id`, `applied_rule` (Resource name matched, e.g. `*.twingate.com` for a connection to `foo.twingate.com`)
- **Relay:** `relays`, `relay_ips`, `relay_ports`

### S3 JSON Structure (`event` object)
- `status`: `closed_connection`, `denied_access`, `established_connection`, `failed_to_connect`
- `connection`: `client_ip`, `protocol`, `bytes_received`, `bytes_transferred`, optional `error_message`
- `connector`: `id`, `name`
- `device`: `id`
- `relays`: list of `{ip, name, port}`; empty list if no relay was used
- `remote_network`: `id`, `name`
- `resource`: `address`, `applied_rule`, `id`, `ip`, `port`
- `time`: ISO date-time string, always UTC
- `user`: `email`, `id`
- `service_account`: `name`, `id`, `key`, `key_id`

## Prerequisites
- Admin Console access for CSV export.
- An AWS S3 sync configured for JSON export (setup is not covered on this page).

## Configuration Values
- CSV `status` values: `NORMAL`, `DNS_ERROR`, `CONNECTION_FAILED`
- JSON `status` values: see list above (lowercase, different from CSV)

## Gotchas
- CSV and JSON status vocabularies differ (`DNS_ERROR`/`CONNECTION_FAILED`/`NORMAL` vs. `closed_connection`/`denied_access`/etc.).
- `error_message` appears only when status is `denied_access` or `failed_to_connect`.
- Each event has either `user` or `service_account`, never both. Handle both as optional.
- `resource_id` is the ID of the defined Resource, so wildcard Resources (e.g. `*.twingate.com`) share one ID across all matching domains.
- `end_time`, `bytes_transferred`, `bytes_received` are empty in CSV on error. `resource_ip` is empty on DNS errors.
- The sample JSON on the page is not strictly valid (e.g., `device` has a trailing comma, `service_account` fields have no values, and comments are embedded), so do not use it as a parser fixture as-is.
- CSV has no `service_account` columns documented.

## Related Docs
- No related page URLs appear in the source.