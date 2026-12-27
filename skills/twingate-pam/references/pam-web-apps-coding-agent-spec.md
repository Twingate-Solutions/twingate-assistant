---
source: https://www.twingate.com/docs/pam-web-apps-coding-agent-spec
type: docs
fetched: 2026-12-27
source_version: d0fdb5a5c6b20baba3d66bc730dcd1934aed4df4ec9d45062ff624b1352650f6
trust: official
---

# Web App Spec for Coding Agents

## Summary
A natural-language spec that admins copy, fill in with their network settings, and hand to app builders, who give it to their AI coding agent. It tells the agent how to verify the JWT that the Twingate Gateway sends to internal web apps, and how to do group-based authorization. Source URL: https://www.twingate.com/docs/pam-web-apps-coding-agent-spec

## Key Information
- Verify the token on every request in one app-wide check before routing. This covers static files, framework built-ins (e.g. FastAPI `/docs`), unknown paths, WebSockets, and SSE. The only default exemption is exact `GET /healthz`.
- No bypass flag or dev mode, and no login, sessions, or OAuth. Never trust identity headers (including `X-Twingate-User`).
- Never log, store, or display the token. Forward it only to backends owned and deployed with the app.
- Verification rules:
  - `ES256` only, and `kid` required.
  - `aud` must equal `TWINGATE_AUDIENCE`, always passed explicitly.
  - `exp` and `iat` required, with 30s skew.
  - Do not require `nbf` or `typ` (currently `GAT`, will change to `JWT`), and do not check `iss`.
  - Require `user.username` and `user.groups`, but not `user.email`.
  - `Bearer` scheme is case-insensitive.
- Cache JWKS for 1 day with a 5s fetch timeout. Refetch for an unknown `kid` at most about once a minute.
- Responses: `401` (plain text `Unauthorized`, `WWW-Authenticate: Bearer`, no redirect), `403` (`Forbidden`), `503` when no key is available (or `401`). Never `500`, and never let a request through.
- `GET /me` returns exactly `{"username":..., "groups":...}` (use `/_twingate/me` if `/me` is taken).
- Authorization: use `user.groups` on the server, on every request, deny by default, match case-insensitively. Ignore `Everyone` and `twingate:*` groups, and don't cache groups across requests. Tell admins every group the app checks.
- Protect state-changing actions from CSRF, never change data on `GET`, and check `Origin` on WebSocket upgrades.

## Prerequisites (admins)
- Give the app its own Twingate Resource with a specific address (no shared wildcard).
- Configure the Gateway to send `Authorization: Bearer {{jwt}}` (it adds no headers by default).
- Restrict in-cluster access to the Gateway only (e.g. NetworkPolicy).
- Allow outbound HTTPS from the app to your Twingate address for signing keys.

## Step-by-Step
1. Copy the spec from the page.
2. Fill in the "Settings from your admins" table.
3. Share it with app builders, who give it to their agent with a sentence on who can do what.
4. After deploy, open `/me` through Twingate to confirm username and groups.

## Configuration Values
- `TWINGATE_JWKS_URL` = `https://<your Twingate address>/api/v1/jwk/ec`
- `TWINGATE_AUDIENCE` = network name (the `acme` in `acme.us1.twingate.com`)
- The app must refuse to start if either is unset, blank, or contains `<` or `>`.
- Use the full regional address, since the short form can redirect.
- Header setting: `request_header_rewrites` (Terraform), `requestHeaderRewrites` (Kubernetes Operator), or `webApp.requestHeaders` (Helm, Gateway-wide).

## Library Notes
- **Node:** use `jose` (not `jsonwebtoken` + `jwks-rsa`). `createRemoteJWKSet` with `timeoutDuration: 5000`, `cacheMaxAge: 86400000`, `cooldownDuration: 60000`. `jwtVerify` with `algorithms: ["ES256"]`, `audience`, `clockTolerance: 30`, `requiredClaims: ["exp","iat"]`, `maxTokenAge: "1d"`. Check `kid` manually. Verify WebSockets in the HTTP server's `upgrade` event.
- **Python:** PyJWT 2.14+, `PyJWKClient(url, timeout=5, lifespan=86400, cooldown_duration=60)`. Catch all key-lookup and decode exceptions. For FastAPI/Starlette, use pure ASGI middleware handling both `http` and `websocket`.
- **Go:** `golang-jwt` v5 with `keyfunc` v3, using valid methods, audience, leeway, issued-at, and required expiration options. Check `iat` and `kid` manually. Use `HTTPTimeout: 5s`, a rate-limited `RefreshUnknownKID`, and `RateLimitWaitMax: 5s`.

## Gotchas
- Most libraries refetch keys every 5-10 minutes and fail if that refetch fails, so set the cache lifetime explicitly.
- Some libraries skip the audience check if `aud` is undefined.
- Requiring `nbf` rejects every real request.
- Apps without server code need a small server added to do the check.
- Don't add a test bypass. Test with two locally generated ES256 key pairs served as a local JWKS.
- Expected tests: `401` for the invalid-token cases, `200` for valid tokens (including with the JWKS server stopped), `403` for missing groups.

## Related Docs
- Set up the app (https://www.twingate.com/docs/pam-web-apps#set-up-the-app)