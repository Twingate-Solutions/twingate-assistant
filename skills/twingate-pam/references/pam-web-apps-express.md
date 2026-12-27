---
source: https://www.twingate.com/docs/pam-web-apps-express
type: docs
fetched: 2026-12-27
source_version: 8ead67c841cba150f0d6c1a5b9d849111f947309f9a622e06cb815a06be018b7
trust: official
---

# Express.js JWT Middleware

## Summary
Guide for verifying Twingate Privileged Access Management (PAM) JWTs in an Express.js app using the `jose` library. The Twingate Gateway injects a JWT into a request header, and the middleware verifies it against the tenant's JWKS endpoint and attaches the identity to `req.twingateIdentity`.

## Key Information
- Middleware file: `twingate-middleware.js`, exporting `twingateAuth(jwksUrl, audience)`.
- Uses `createRemoteJWKSet` from `jose`. It fetches and caches the Gateway's public keys, and handles rotation and refresh. Create it once at initialization.
- Verification via `jwtVerify`:
  - algorithm: `ES256`
  - issuer: `twingate`
  - audience: your Twingate network name
  - required claims: `exp`, `iat`
  - clock tolerance: 30s
- No `Authorization` header: sets `req.twingateIdentity = null` and calls `next()`. This lets health checks and public routes work.
- Malformed header (not `Bearer <token>`): 401 `{error: "Malformed Authorization header"}`.
- Invalid token: 401 `{error: "Invalid token"}`.
- On success, the full JWT payload is attached to `req.twingateIdentity`. It includes `user`, `device`, `resource`, and `user.groups`.

## Prerequisites
- Node.js (LTS recommended)
- An Express.js application
- A Web App Resource on the Gateway with the `Authorization` request header set to `Bearer {{jwt}}`

## Step-by-Step
1. On the Web App Resource, set the `Authorization` request header to `Bearer {{jwt}}`.
2. Install the dependency: `npm install jose`
3. Save the middleware as `twingate-middleware.js` (uses `createRemoteJWKSet`, `jwtVerify`; ES module `import` syntax).
4. Register it:
   ```js
   app.use(twingateAuth(process.env.TWINGATE_JWKS_URL, process.env.TWINGATE_AUDIENCE));
   ```
5. Use the identity in routes:
   - `/me`: return 401 if `req.twingateIdentity` is null, otherwise return `{user, device, resource}`.
   - `/admin`: return 401 if there is no identity, then check `req.twingateIdentity.user.groups.includes("admin")`, returning 403 if not.

## Configuration Values
| Variable | Description |
|---|---|
| `TWINGATE_JWKS_URL` | Tenant JWKS endpoint: `https://<your-tenant>.twingate.com/api/v1/jwk/ec` |
| `TWINGATE_AUDIENCE` | Twingate network name; must match the token's `aud` claim. For `https://autoco.twingate.com`, use `autoco`. |

## Gotchas
- Unauthenticated requests pass through the middleware with a null identity. Each protected route must check `req.twingateIdentity` itself, or you must add a global rejection.
- The audience is the network name only (e.g. `autoco`), not the full URL.
- The middleware reads the `Authorization` header, so the Gateway header must be configured exactly as `Bearer {{jwt}}`.
- Only ES256 tokens are accepted.
- The code uses ES module `import`/`export`, so the project must support ESM.

## Related Docs
- Privileged Access for Web Apps and HTTP APIs (https://www.twingate.com/docs/pam-web-apps)
- JWT payload reference (https://www.twingate.com/docs/pam-web-apps#jwt)
- Request headers (https://www.twingate.com/docs/pam-web-apps#request-headers)
- Django guide (https://www.twingate.com/docs/pam-web-apps-django)
- Next.js guide (https://www.twingate.com/docs/pam-web-apps-nextjs)
- Next.js + Auth.js guide (https://www.twingate.com/docs/pam-web-apps-nextjs-authjs)