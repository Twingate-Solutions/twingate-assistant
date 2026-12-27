---
source: https://www.twingate.com/docs/pam-web-apps-django
type: docs
fetched: 2026-12-27
source_version: f42906366ef0fcd2ea7949821c54767990db8b54a6a958c039ffdd3b17ad1c9b
trust: official
---

# Django JWT Middleware (Twingate Privileged Access)

## Summary
Guide for verifying Twingate Privileged Access Management JWTs in a Django app using PyJWT. A custom middleware reads the `Authorization: Bearer` header injected by the Twingate Gateway, verifies the ES256 signature against the tenant JWKS endpoint, and logs the user into Django's session.

## Key Information
- Middleware file: `twingate_middleware.py`, containing `TwingateMiddleware` and `TwingateVerifier`.
- Verified claims are attached to `request.gat`. User info is in `gat["user"]` (`username`, `email`, `first_name`, `last_name`, `groups`).
- Allowed issuer is `twingate`. The audience must match your Twingate network name.
- Verification flow:
  1. Decode without verifying the signature to read `iss` and `aud`.
  2. Reject disallowed issuers and audiences.
  3. Read `kid` from the token header.
  4. Fetch the signing key from JWKS.
  5. Re-decode with full verification using `ES256`.
  6. `exp` is validated automatically.
- The JWKS key set is cached for 24 hours (`PyJWKClient`, timeout 5s).
- Missing, malformed, or invalid tokens pass through to the next middleware. The failure is logged as a warning. This lets the middleware coexist with other auth, public routes, and health checks.
- On a valid token, the middleware provisions a Django user via `get_or_create` on first sight.
  - If a different user is already logged in, it calls `logout()` first.
  - If the same user is already logged in, it skips straight through.

## Prerequisites
- Python 3.8+ and a Django project.
- A Twingate Web App Resource with the `Authorization` request header set to `Bearer {{jwt}}`.

## Step-by-Step
1. On the Web App Resource, set the `Authorization` header to `Bearer {{jwt}}`.
2. Install dependencies: `pip install pyjwt[crypto]`. The `[crypto]` extra installs `cryptography`, which is needed for signature verification.
3. Save the middleware code as `twingate_middleware.py` in your app directory.
4. Set `TWINGATE_JWKS_URL` and `AUDIENCE` at the top of the file.
5. Register the middleware in `settings.py` `MIDDLEWARE`, after `SessionMiddleware` and `AuthenticationMiddleware`:
   ```python
   "django.contrib.sessions.middleware.SessionMiddleware",
   "django.contrib.auth.middleware.AuthenticationMiddleware",
   "yourapp.twingate_middleware.TwingateMiddleware",
   ```
6. In views, read `request.gat`. Return 401 if it is `None`.
7. For group authorization, check `gat["user"]["groups"]`. Return 403 if the required group is missing.

## Configuration Values
| Setting | Description |
|---|---|
| `TWINGATE_JWKS_URL` | Constant in `twingate_middleware.py`: `https://<your-tenant>.twingate.com/api/v1/jwk/ec` |
| `AUDIENCE` | Constant in `twingate_middleware.py`: your Twingate network name, which must match the token's `aud` claim |

## Gotchas
- Middleware order matters. It must come after the session and auth middleware because it uses `request.user`, `login()`, and `logout()`.
- Because invalid tokens fall through rather than being rejected, protect views yourself by checking `request.gat` (or Django's auth) and returning 401/403.
- Replace the `<your-tenant>` placeholders in both the JWKS URL and the audience.
- Only the `ES256` algorithm is accepted.
- Group names are compared as plain strings, for example `"admin"`.

## Related Docs
- [Privileged Access for Web Apps and HTTP APIs](https://www.twingate.com/docs/pam-web-apps)
- [JWT payload](https://www.twingate.com/docs/pam-web-apps#jwt)
- [Request headers](https://www.twingate.com/docs/pam-web-apps#request-headers)
- [Express.js guide](https://www.twingate.com/docs/pam-web-apps-express)
- [Next.js guide](https://www.twingate.com/docs/pam-web-apps-nextjs)
- [Next.js + Auth.js guide](https://www.twingate.com/docs/pam-web-apps-nextjs-authjs)