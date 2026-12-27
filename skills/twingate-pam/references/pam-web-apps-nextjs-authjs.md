---
source: https://www.twingate.com/docs/pam-web-apps-nextjs-authjs
type: docs
fetched: 2026-12-27
source_version: 396295bac770d2791c361cbf05306fd5789a6a38d5a69a860c540912a5eb4ebd
trust: official
---

# Next.js + Auth.js JWT Middleware

## Summary
Combines Twingate Privileged Access Management with Auth.js (NextAuth v5) in a Next.js app. Middleware verifies the Twingate JWT from the `Authorization` header and mints an Auth.js session cookie. This exposes `auth()` in Server Components and `useSession()` in Client Components.

## Key Information
- Use this guide if you need `useSession()` in Client Components, session persistence across navigation, or already use Auth.js. Otherwise use the plain Next.js middleware (https://www.twingate.com/docs/pam-web-apps-nextjs).
- Middleware flow:
  1. Checks for an existing, unexpired Auth.js session cookie. If valid, passes the request through without re-verifying.
  2. Otherwise verifies the Twingate JWT with `jose` (`createRemoteJWKSet`, `jwtVerify`): ES256, issuer `twingate`, audience from env, required claims `exp` and `iat`, 30s clock tolerance.
  3. Requires `user.id` and `user.username` in the payload; otherwise returns 401.
  4. Encodes a session token (1-hour `maxAge`) with `sub`, `email`, `name`, and `twingateGroups`.
  5. Sets the cookie on both the request (so `auth()` works in the same request) and the response (so the browser persists it).
- If no Authorization header is present, the request continues without a session. A malformed header returns 401.
- Cookie name: `authjs.session-token` (dev), `__Secure-authjs.session-token` (production). The cookie name is also used as the `salt`.
- `auth.ts` uses no providers and `session: { strategy: "jwt" }`. The `session` callback maps `sub` to `session.user.id` and `twingateGroups` into the session. TypeScript module augmentation adds `twingateGroups` to `Session`.
- Middleware matcher excludes `_next/static`, `_next/image`, `favicon.ico`, and `api/health`.

## Prerequisites
- Next.js 14+ with App Router
- Auth.js v5 (`next-auth@beta`)
- Gateway configured on the Web App Resource: set the `Authorization` request header to `Bearer {{jwt}}`

## Step-by-Step
1. In the Twingate Web App Resource, set the `Authorization` header to `Bearer {{jwt}}`.
2. Install dependencies: `npm install next-auth@beta jose`
3. Generate the secret: `npx auth secret` (creates `.env.local` with `AUTH_SECRET`).
4. Add `src/middleware.ts` (JWT verification and session minting, as described above).
5. Add `src/auth.ts` (NextAuth config exporting `auth` and `handlers`).
6. Wrap `src/app/layout.tsx` children in `<SessionProvider>` from `next-auth/react`.
7. Use `await auth()` in Server Components and `useSession()` in Client Components (with `"use client"`).
8. For group authorization, check `session.user.twingateGroups.includes("admin")` and `redirect("/")` if not.

## Configuration Values
| Variable | Description |
|---|---|
| `TWINGATE_JWKS_URL` | `https://<your-tenant>.twingate.com/api/v1/jwk/ec` |
| `TWINGATE_AUDIENCE` | Twingate network name, must match the `aud` claim (e.g. `autoco` for `https://autoco.twingate.com`) |
| `AUTH_SECRET` | Random secret for encrypting session cookies |

All go in `.env.local`.

## Gotchas
- Must use Auth.js v5 (`next-auth@beta`).
- The cookie is set `secure` only when the request protocol is HTTPS.
- A valid session cookie skips JWT re-verification until it expires (1 hour), so changes to group membership won't appear until then.
- `TWINGATE_AUDIENCE` is the network name only, not the full URL.
- The `salt` must match the cookie name for `encode`/`decode` to agree.

## Related Docs
- Privileged Access for Web Apps and HTTP APIs (https://www.twingate.com/docs/pam-web-apps)
- Plain Next.js middleware (https://www.twingate.com/docs/pam-web-apps-nextjs)
- JWT payload (https://www.twingate.com/docs/pam-web-apps#jwt)
- Request headers (https://www.twingate.com/docs/pam-web-apps#request-headers)
- Express.js (https://www.twingate.com/docs/pam-web-apps-express)
- Django (https://www.twingate.com/docs/pam-web-apps-django)