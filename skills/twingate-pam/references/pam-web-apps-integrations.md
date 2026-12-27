---
source: https://www.twingate.com/docs/pam-web-apps-integrations
type: docs
fetched: 2026-12-27
source_version: 0ad938362ab990d90949593316ed91331ca30ce50e21d6165af39e660cc2dce1
trust: official
---

# Web App Integrations for Privileged Access Management

## Summary
This page is an index for configuring off-the-shelf, self-hosted web apps to trust Twingate Privileged Access Management (PAM) headers, with no code changes. When the app is a Web App Resource, the Gateway writes the signed JWT, or plain values such as the username and Groups, into the headers the app already reads. The app authenticates the user and maps Twingate Groups to its own roles.

## Key Information
- Applies to apps you run but cannot modify. For apps you build, use the developer guides (https://www.twingate.com/docs/pam-web-apps-developer-guides).
- No OIDC integration is required.
- Two header modes are available:
  - Signed JWT written by the Gateway.
  - Trusted identity headers (plain username and Groups values). These carry network restrictions.
- Apps with built-in header-based auth are supported, for example Grafana (`auth.jwt` or `auth.proxy`) and Jenkins (Reverse Proxy Auth plugin).
- Twingate Groups are mapped to the app's own roles.

## Prerequisites
- A self-hosted app that can authenticate users from a request header.
- The app configured as a Web App Resource in Twingate.
- A decision on JWT versus trusted headers (see "Set up the app" in the Web Apps PAM docs: https://www.twingate.com/docs/pam-web-apps#set-up-the-app).

## Step-by-Step
The page itself has no procedure. Per-app steps are in these guides:
1. Choose JWT or trusted headers using "Set up the app".
2. Open the guide for your app:
   - Grafana (https://www.twingate.com/docs/pam-web-apps-grafana): `auth.jwt` with the Gateway JWT, or `auth.proxy` with a trusted header. Twingate Groups map to Grafana roles.
   - Jenkins (https://www.twingate.com/docs/pam-web-apps-jenkins): Reverse Proxy Auth plugin with trusted headers. Twingate Groups map to roles via Role-Based Strategy.

## Configuration Values
No specific env vars, CLI flags, or API params are given on this page. Named settings and components:
- Grafana: `auth.jwt`, `auth.proxy`
- Jenkins: Reverse Proxy Auth plugin, Role-Based Strategy

## Gotchas
- Trusted identity headers require network restrictions (so only the Gateway can reach the app and headers can't be spoofed). Details are in "Set up the app".
- This approach is for apps you cannot modify; custom apps should follow the developer guides instead.

## Related Docs
- Set up the app (https://www.twingate.com/docs/pam-web-apps#set-up-the-app)
- Developer guides (https://www.twingate.com/docs/pam-web-apps-developer-guides)
- Grafana (https://www.twingate.com/docs/pam-web-apps-grafana)
- Jenkins (https://www.twingate.com/docs/pam-web-apps-jenkins)