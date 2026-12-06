---
source: https://www.twingate.com/docs/scim-provisioning-api
type: docs
fetched: 2026-12-06
source_version: be076a6b0aa9ed5012ad824c78c446e521bf442ca6bbddd1eb53e43150cbf8d9
trust: official
---

# SCIM Provisioning API

**Source:** https://www.twingate.com/docs/scim-provisioning-api

## Summary
Twingate supports automatic user and group provisioning via SCIM 2.0. The page documents the endpoints that back Twingate's existing identity provider integrations. These endpoints are **not intended for self-serve use**.

## Key Information
- Base URL: `https://{network}.twingate.com/api/scim/v2/` (e.g. `https://autoco.twingate.com/api/scim/v2/`).
- Auth: long-lived bearer token in the `Authorization: Bearer <token>` header.
- Content types: `application/scim+json` and `application/json`.
- Errors follow RFC-7644 section 3.12.
- Rate limit: 25 requests/second per Twingate account.
- Only the most recently generated token is valid.

### Users
- Operations: `GET /Users` (search/filter, paginated), `POST /Users`, `GET|PUT|PATCH|DELETE /Users/{id}`.
- `{id}` is the Twingate user ID returned in the SCIM `id` field.
- `DELETE` removes the user in Twingate.

| Twingate field | SCIM attribute | Required | Unique |
|---|---|---|---|
| Twingate ID | `id` | Yes | Yes |
| Origin ID | `externalId` | Yes | Yes |
| Username | `userName` | Yes | Yes |
| Email | `emails[primary eq true]` | No | No |
| First name | `name.givenName` | No | No |
| Last name | `name.lastName` | No | No |
| Active | `active` | No | No |

### Groups
- Operations: `GET /Groups` (paginated), `POST /Groups`, `GET|PUT|PATCH|DELETE /Groups/{id}`.
- `DELETE` removes the group in Twingate.
- Attributes: `displayName` (required), `members` (multi-valued, optional), `id` (required, unique).

## Prerequisites
- A Twingate network name.
- A SCIM bearer token generated in the Twingate Admin Console.

## Step-by-Step (token usage)
1. Generate a token in the Admin Console. This invalidates any earlier token.
2. Send requests to the base URL with `Authorization: Bearer <token>`.
3. Example: `GET /Users?count=100` with `Accept: application/scim+json`.

## Configuration Values
- `{network}`: Twingate network name.
- Header: `Authorization: Bearer <token>`.
- Query param: `count` (pagination, per the example).

## Gotchas
- Twingate stores only one email from the multi-valued `emails`. It picks the one with `primary=true` or `type="work"`.
- Regenerating the token breaks any integration using the old one.
- Service Provider Configuration endpoint is "coming soon".
- Unsupported:
  - `POST /.search`
  - `/Bulk`
  - `/Me`
  - Sorting on filter queries
  - `attributes` and `excludedAttributes` query params
- Deleting via SCIM is destructive in Twingate.

## Related Docs
- Identity providers (https://www.twingate.com/docs/identity-providers): supported self-serve integrations
- SCIM 2.0 (http://www.simplecloud.info)
- RFC-7644 section 8.1 (https://tools.ietf.org/html/rfc7644#section-8.1)
- RFC-7644 section 3.12 (https://tools.ietf.org/html/rfc7644#section-3.12)
- RFC-7644 section 3.4.3 (https://tools.ietf.org/html/rfc7644#section-3.4.3)
- RFC-7644 section 3.7 (https://tools.ietf.org/html/rfc7644#section-3.7)
- RFC-7644 section 3.11 (https://tools.ietf.org/html/rfc7644#section-3.11)
- RFC-7644 section 3.4.2.3 (https://tools.ietf.org/html/rfc7644#section-3.4.2.3)
- RFC-7644 section 3.4.2.5 (https://tools.ietf.org/html/rfc7644#section-3.4.2.5)
- RFC-7644 section 3.9 (https://tools.ietf.org/html/rfc7644#section-3.9)