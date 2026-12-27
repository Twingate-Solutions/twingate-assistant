---
source: https://www.twingate.com/docs/pam-web-apps-grafana
type: docs
fetched: 2026-12-27
source_version: be43081d93fdcc0645b6a43031f0fc912b0c700b35ea6d22d2ea9e437c4d7100
trust: official
---

# Grafana SSO with Twingate

## Summary
Grafana can take Twingate user identity from a request header injected by the Twingate Gateway. Two methods are supported: JWT auth (`auth.jwt`, recommended), which verifies the Gateway JWT against the Twingate JWKS, and trusted header (`auth.proxy`), a fallback for when Grafana cannot reach the JWKS endpoint. Verified against Grafana 11.4.

## Key Information
- **JWT auth** (recommended): Grafana reads the signed JWT from a header and validates it via JWKS. It needs outbound HTTPS to your Twingate address.
- **Trusted header**: Grafana reads the username from a plain header. Use it only if JWKS is unreachable, and restrict access to Grafana to the Gateway only.
- Both methods auto-provision users on first request (`auto_sign_up`), so no pre-created accounts are needed.
- Both hide the local login form.
- Role mapping from Twingate Groups is supported with JWT auth only.

## Prerequisites
- A Grafana instance you administer, with access to env vars or `grafana.ini`.
- A Twingate Web App Resource for Grafana, network-isolated so the Gateway is the only path to it.

## Step-by-Step: JWT auth
1. Set the Grafana config (env vars or `grafana.ini`).
2. On the Grafana Web App Resource in Twingate, add a request header: key `X-JWT-Assertion`, value `{{jwt}}`.
3. Optionally set `role_attribute_path` for group-based roles.

## Step-by-Step: Trusted header
1. Set the `auth.proxy` config.
2. Set `whitelist` to the Gateway IP.
3. Add a request header on the Web App Resource: key `X-WEBAUTH-USER`, value `{{username}}`.
4. Restrict network access to Grafana to the Gateway.

## Configuration Values

**JWT (`[auth.jwt]`, env prefix `GF_AUTH_JWT_`)**
- `enabled=true`
- `jwk_set_url=https://<your-tenant>.twingate.com/api/v1/jwk/ec`
- `header_name=X-JWT-Assertion`
- `username_attribute_path=user.username`
- `email_attribute_path=user.email`
- `auto_sign_up=true`
- `[auth] disable_login_form=true` (`GF_AUTH_DISABLE_LOGIN_FORM`)

**Role mapping (JMESPath)**
```
role_attribute_path = contains(user.groups[*], 'grafana-admin') && 'Admin' || contains(user.groups[*], 'grafana-editor') && 'Editor' || 'Viewer'
```
Env var: `GF_AUTH_JWT_ROLE_ATTRIBUTE_PATH`. Use your own group names. Roles are re-evaluated at each sign-in.

**Trusted header (`[auth.proxy]`, env prefix `GF_AUTH_PROXY_`)**
- `enabled=true`
- `header_name=X-WEBAUTH-USER`
- `header_property=username`
- `auto_sign_up=true`
- `whitelist=<gateway-ip>`
- `[auth] disable_login_form=true`

## Gotchas
- Replace `<your-tenant>.twingate.com` with your full Admin Console address, including any regional part (e.g. `acme.us1.twingate.com`).
- `whitelist` alone is not sufficient. Combine it with a network restriction so only the Gateway can reach Grafana.
- Without `role_attribute_path`, auto-created users get Grafana's default role.
- Use the trusted-header method only if the JWT method is impossible.

## Related Docs
- Set up the app (https://www.twingate.com/docs/pam-web-apps#set-up-the-app)
- Privileged Access for Web Apps and HTTP APIs (https://www.twingate.com/docs/pam-web-apps)
- Request headers (https://www.twingate.com/docs/pam-web-apps#request-headers)
- Trusted proxy with identity headers (https://www.twingate.com/docs/pam-web-apps#trusted-proxy-with-identity-headers)
- Jenkins integration guide (https://www.twingate.com/docs/pam-web-apps-jenkins)