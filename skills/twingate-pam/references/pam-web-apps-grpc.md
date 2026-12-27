---
source: https://www.twingate.com/docs/pam-web-apps-grpc
type: docs
fetched: 2026-12-27
source_version: 98580ed6e7f59190f30f180c2901a15560ec964b2126c67016180edc9f22b7eb
trust: official
---

# APIs and gRPC (Twingate Web App Resources)

## Summary
Any HTTP service, including gRPC, REST, and GraphQL APIs, can be exposed as a Twingate Web App Resource. Callers use their normal clients (`grpcurl`, `curl`, gRPC libraries), and the Gateway injects the caller's Twingate identity into each request and logs every call, including gRPC status, under that identity. Non-human callers (CI runners, agent sandboxes) use a Service Account.

## Key Information
- gRPC requires HTTP/2 to the app. Whether HTTP/2 is used depends on the Resource's downstream and upstream `tlsMode`.
- REST and GraphQL work with every TLS combination.
- Caller identity is delivered as a JWT via a configured request header, `Authorization: Bearer {{jwt}}`. gRPC servers read it from the `authorization` metadata key (via an interceptor). Authorize on the caller's Groups.
- A configured header replaces any same-named header sent by the client, so callers must not send their own `Authorization` header.
- Non-human callers: run a headless Client with a Service Account.

## Prerequisites
- Web App requirements apply (see Web Apps doc).
- Request headers configured to send the JWT.
- For downstream `TLS13` with a private CA: the CA cert must be trusted by clients.

## TLS / HTTP/2 Matrix
| Downstream | Upstream | HTTP/2 to app | gRPC |
|---|---|---|---|
| TLS13 | VERIFY_FULL / VERIFY_CA / INSECURE | Negotiated over TLS | Supported |
| NONE | NONE | h2c (if client sends h2c) | Supported |
| NONE | VERIFY_FULL / VERIFY_CA / INSECURE | Negotiated over TLS | Supported |
| TLS13 | NONE | No (HTTP/1.1) | Not supported |

## Steps
1. Create a Web App Resource, setting the app's gRPC/HTTP port as the `upstream` port and choosing TLS settings per the matrix.
2. Configure request headers to send `Authorization: Bearer {{jwt}}`.
3. Verify the JWT in the service and authorize on Groups.
4. If using a private CA with downstream `TLS13`, distribute the CA cert to device trust stores.
5. Call the API at the Resource address or alias.

## Configuration Values
- `tlsMode` (downstream): `TLS13`, `NONE`
- `tlsMode` (upstream): `NONE`, `VERIFY_FULL`, `VERIFY_CA`, `INSECURE`
- Client examples:
  - Downstream TLS13: `grpcurl orders.int:443 list`
  - Downstream NONE: `grpcurl -plaintext orders.int:80 list`
- Clients that ignore the system trust store: `grpcurl -cacert`, `NODE_EXTRA_CA_CERTS` (Node.js), or a Java trust store.

## Audit Log
- Each request and response is logged under the caller's identity.
- gRPC result is in `grpc-status` and `grpc-message` trailers, recorded in the `http.response` event under `http.trailers`, with `http.status_code`.
- Trailers-Only responses (failure before any message) put `grpc-status`/`grpc-message` in response headers (`http.headers`), and `http.status_code` can still be 200. Check both locations for failed calls.

## Gotchas
- Downstream `TLS13` + upstream `NONE` falls back to HTTP/1.1, so gRPC fails. Use TLS to the app or plain HTTP on both sides.
- Downstream `NONE` + upstream `NONE` with an HTTP/1.1-only app returns `502 Bad Gateway`.
- Every upstream `tlsMode` except `NONE` requires TLS 1.3 on the app.
- Failed gRPC calls can show HTTP 200; inspect trailers and headers.

## Related Docs
- Privileged Access for Web Apps and HTTP APIs (https://www.twingate.com/docs/pam-web-apps): request headers, JWT payload, TLS reference
- Service Accounts (https://www.twingate.com/docs/services)
- Headless Clients (https://www.twingate.com/docs/services-headless-clients)
- Export Audit Logs (https://www.twingate.com/docs/gateway-audit-logs-export): export to SIEM