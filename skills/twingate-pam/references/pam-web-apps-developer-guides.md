---
source: https://www.twingate.com/docs/pam-web-apps-developer-guides
type: docs
fetched: 2026-12-27
source_version: 41056e1fa2bc45abe89c5a17b5ed872618ca776bcddafca818d83e95bd7bdcb3
trust: official
---

# Web App Middleware Developer Guides

## Summary
This page indexes drop-in middleware guides for verifying the signed JWT that the Twingate Privileged Access Gateway sends in the `Authorization` header. Each middleware verifies the token and exposes the user's identity and Groups to application code. Guides cover Express.js, Django, Next.js, and Next.js with Auth.js.

## Key Information
- The Gateway signs a JWT and sends it in the `Authorization` header. The middleware verifies it and exposes identity and Groups.
- The Gateway must be configured to send the JWT before using any of these guides. See JWT (https://www.twingate.com/docs/pam-web-apps#jwt).
- Claims in the token are documented under JWT payload (https://www.twingate.com/docs/pam-web-apps#jwt).
- An AI coding agent can build the verification instead: Web App Spec for Coding Agents (https://www.twingate.com/docs/pam-web-apps-coding-agent-spec).

### Available guides
| Framework | Library | Where identity is exposed |
|---|---|---|
| Express.js (https://www.twingate.com/docs/pam-web-apps-express) | jose (https://github.com/panva/jose) | `req.twingateIdentity` |
| Django (https://www.twingate.com/docs/pam-web-apps-django) | PyJWT (https://pyjwt.readthedocs.io/) | `request.gat` (the source text appears truncated here, so confirm the exact attribute in the Django guide) |
| Next.js (https://www.twingate.com/docs/pam-web-apps-nextjs) | jose | Edge Middleware (App Router), plus a helper to read identity in route handlers and Server Components |
| Next.js + Auth.js (https://www.twingate.com/docs/pam-web-apps-nextjs-authjs) | Auth.js (https://authjs.dev/) (NextAuth v5) | Middleware creates an Auth.js session. Use `auth()` in Server Components and `useSession()` in Client Components |

## Prerequisites
- A web app configured as a Privileged Access web app resource.
- The Gateway configured to send the JWT (see the JWT section linked above).
- A supported stack: Node.js (Express or Next.js App Router) or Python (Django).

## Step-by-Step
1. Configure the Gateway to send the JWT.
2. Choose the guide that matches your framework.
3. Add the middleware as described in that guide.
4. Read the identity and Groups from the location listed in the table above.

## Configuration Values
This index page lists no env vars, CLI flags, or API parameters. Each framework guide covers its own settings.

## Gotchas
- Without Gateway JWT configuration, the middleware has no token to verify.
- Next.js middleware runs on the Edge runtime, which is why the guide uses jose.
- Choose the Next.js + Auth.js guide only if you want an Auth.js session. Otherwise use the plain Next.js guide.

## Related Docs
- JWT (https://www.twingate.com/docs/pam-web-apps#jwt)
- Web App Spec for Coding Agents (https://www.twingate.com/docs/pam-web-apps-coding-agent-spec)
- Express.js (https://www.twingate.com/docs/pam-web-apps-express)
- Django (https://www.twingate.com/docs/pam-web-apps-django)
- Next.js (https://www.twingate.com/docs/pam-web-apps-nextjs)
- Next.js + Auth.js (https://www.twingate.com/docs/pam-web-apps-nextjs-authjs)