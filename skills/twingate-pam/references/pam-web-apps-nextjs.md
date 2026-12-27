---
source: https://www.twingate.com/docs/pam-web-apps-nextjs
type: docs
fetched: 2026-12-27
source_version: 1f4b2f523303059a40c508a4f77756949e9e2fd87c17bb1b7e773d63ca8f662e
trust: official
---

# Next.js JWT Middleware (Twingate Privileged Access)

## Summary
Shows how to verify Twingate Privileged Access Management JWTs in Next.js using the `jose` library. A thin Edge Middleware gates chosen routes with a 401, and a shared helper re-verifies the JWT in route handlers and Server Components to obtain user identity.

## Key Information
- Gateway attaches the JWT to every request; the helper reads it from the `Authorization` header (Bearer scheme).
- `jose` runs in the Edge Runtime, which Next.js middleware requires.
- Helper `verifyTwingateJWT(authHeader)` lives in `src/twingate.ts`. It returns the identity or `null` (missing, malformed, or failed token).
- Verification settings: algorithm `ES256`, issuer `twingate`, audience = `TWINGATE_AUDIENCE`, required claims `exp` and `iat`, clock tolerance `30s`.
- `createRemoteJWKSet` caches the Gateway public keys, so there is no network call after the first fetch.
- Middleware (`src/middleware.ts` or root `middleware.ts`) only gates with 401. It does **not** forward identity downstream. Handlers and Server Components re-verify, so the JWT remains the single source of truth.
- Identity shape: `user {id, username, email?, groups[]}`, `device? {id}`, `resource? {id, type, address, aliases[]}`.
- Route selection via `config.matcher`:
  - Allowlist: `["/api/:path*", "/dashboard/:path*"]`
  - Gate everything except public paths: `["/((?!health|_next/static|_next/image|favicon.ico).*)"]`
  - Or branch on `request.nextUrl.pathname` inside the middleware and return `NextResponse.next()` early.
- Group authorization: check `identity.user.groups.includes("engineering")` and return 403 if absent.
- Server Components: `const headersList = await headers()` from `next/headers`, then pass `headersList.get("authorization")` to the helper.

## Prerequisites
- Next.js 14+ with App Router
- Web App Resource configured in Twingate
- `npm install jose`

## Step-by-Step
1. On the Web App Resource, set the `Authorization` request header to `Bearer {{jwt}}`. If you use a different header, change the helper to read it.
2. Install `jose`.
3. Create `src/twingate.ts` with the helper (`createRemoteJWKSet` + `jwtVerify`).
4. Create `src/middleware.ts` that calls the helper with `request.headers.get("authorization")`, returns `NextResponse.json({error:"Unauthorized"},{status:401})` on null, otherwise `NextResponse.next()`. Export `config.matcher` (default `["/api/:path*"]`).
5. In route handlers and Server Components, call the helper again to read identity.
6. Add env vars to `.env.local` in the project root.

## Configuration Values
| Variable | Description |
|---|---|
| `TWINGATE_JWKS_URL` | `https://<your-tenant>.twingate.com/api/v1/jwk/ec` |
| `TWINGATE_AUDIENCE` | Twingate network name; must match the token `aud` claim (e.g. `autoco` for `https://autoco.twingate.com`) |

## Gotchas
- The helper uses non-null assertions on both env vars, so missing values fail at runtime.
- The audience is the network name only, not the full URL.
- A custom header name requires editing both the Gateway config and the helper/middleware.
- Middleware does not pass identity along. Every consumer must call the helper itself.
- Routes outside `config.matcher` are not gated, but can still verify the JWT directly.
- For `useSession()` in Client Components or session persistence, use the Auth.js guide instead.

## Related Docs
- Next.js + Auth.js guide (https://www.twingate.com/docs/pam-web-apps-nextjs-authjs)
- Privileged Access for Web Apps and HTTP APIs (https://www.twingate.com/docs/pam-web-apps)
- JWT payload (https://www.twingate.com/docs/pam-web-apps#jwt)
- Request headers (https://www.twingate.com/docs/pam-web-apps#request-headers)
- Express.js guide (https://www.twingate.com/docs/pam-web-apps-express)
- Django guide (https://www.twingate.com/docs/pam-web-apps-django)