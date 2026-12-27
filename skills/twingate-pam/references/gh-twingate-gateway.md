---
source: https://github.com/Twingate/gateway
type: github
fetched: 2026-12-27
source_version: 4d6fa06ea4f93025c0fed0367980ffbb270b6ed6
trust: official
---

# Twingate Gateway

## Summary
The Twingate Gateway is a Layer 7 reverse proxy, part of Twingate Privileged Access Management (PAM), deployed inside your environment. It propagates user identity to upstream services such as Kubernetes API servers, SSH servers and web apps, and audits the activity. Release v3.0.0 changes the audit log schema in ways that break existing consumers.

## Key Information
- Supported protocols: Kubernetes (identity propagation, RBAC integration, `kubectl` session recording), SSH (certificate-based auth, CA management, shell/exec/SFTP/port forwarding), and Web App (identity via injected request headers, HTTP request auditing).
- Databases are listed as "Coming Soon" in the README, but the v3.0.0 changelog adds PostgreSQL support (including Amazon RDS and Cloud SQL IAM auth).
- Activity is logged per identity, with session recording and replay.
- PAM is free for up to five Kubernetes, SSH or Web App resources, per the README.
- Images are published on Docker Hub as `twingate/gateway`.
- Default branch: `master`.

### v3.0.0 highlights
- Breaking: SSH, HTTP and PostgreSQL audit lines move to the audit log schema.
- Breaking: shared base fields added to audit and session recording logs.
- Breaking: HTTP `http.url` split into `http.path` and `http.query`.
- Breaking: the final session recording segment is now marked.
- New: HTTP audit lines log response trailers.
- New: gRPC clients connecting to web apps without TLS are supported.
- New: default key types are ECDSA P-384 and RSA 3072.
- New: `project_id` and `instance_id` added to PostgreSQL GCP IAM auth.
- Fixes: the Helm chart now requires a dedicated service account for the Gateway, and credential header values are redacted in the HTTP audit log.

## Prerequisites
The README does not list any. See the protocol quick start guides in the wiki.

## Usage / Step-by-Step
Setup is documented in the wiki, not the README. Use the Kubernetes, SSH or Web App Quick Start Guide for your protocol.

## Configuration Values
None are listed in the source material. Note that the Helm chart requires a dedicated service account.

## Gotchas
- Read the v2 → v3 migration guide ("Migration-2.0-to-3.0" in the Gateway wiki) before upgrading. Any tooling that parses audit logs will need updating.
- Anything that parses `http.url` must switch to `http.path` and `http.query`.
- Helm deployments must provide a dedicated service account for the Gateway.
- New default key types (ECDSA P-384, RSA 3072) may affect key expectations.

## Related Docs
- Gateway Wiki (https://github.com/Twingate/gateway/wiki)
- How It Works (https://github.com/Twingate/gateway/wiki/How-It-Works)
- Migration 2.0 to 3.0 (https://github.com/Twingate/gateway/wiki/Migration-2.0-to-3.0)
- Kubernetes Overview (https://github.com/Twingate/gateway/wiki/Kubernetes-Overview)
- Kubernetes Quick Start Guide (https://github.com/Twingate/gateway/wiki/Kubernetes-Quick-Start-Guide)
- SSH Overview (https://github.com/Twingate/gateway/wiki/SSH-Overview)
- SSH Quick Start Guide (https://github.com/Twingate/gateway/wiki/SSH-Quick-Start-Guide)
- Web App Overview (https://github.com/Twingate/gateway/wiki/Web-App-Overview)
- Web App Quick Start Guide (https://github.com/Twingate/gateway/wiki/Web-App-Quick-Start-Guide)
- Developer Guide (https://github.com/Twingate/gateway/wiki/Developers)
- Twingate Privileged Access Management (https://www.twingate.com/docs/privileged-access-management)
- Twingate forum (https://forum.twingate.com/)
- Support tickets (https://help.twingate.com/)
- Docker Hub image (https://hub.docker.com/r/twingate/gateway)