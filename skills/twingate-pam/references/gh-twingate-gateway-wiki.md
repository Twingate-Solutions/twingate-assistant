---
source: https://github.com/Twingate/gateway/wiki
type: github
fetched: 2026-12-20
source_version: 25084ef8e64f32a88609a0cf0cecba6d0b44738d
trust: official
---

# Twingate Gateway

## Summary
The Twingate Gateway is an open-source Layer 7 reverse proxy deployed within your environment that enables identity propagation and auditing for privileged access to infrastructure. It is part of Twingate Privileged Access Management (PAM), which extends Zero Trust controls to every user, resource, and agent in an organization. It integrates with Twingate's Zero Trust network to provide secure access to Kubernetes clusters, SSH servers, PostgreSQL databases, and web applications without storing credentials on end-user machines. All audit logs and session recordings remain within your infrastructure and are never uploaded to Twingate.

## Key Information
- **Supported protocols:** Kubernetes, SSH, Web App, PostgreSQL (resource types in audit logs: `KUBERNETES`, `WEB_APP`, `POSTGRESQL`, `SSH`)
- **Authentication:** Gateway Access Token (GAT) issued by Twingate control plane after policy evaluation (MFA, device trust, geo-location, JIT)
- **Identity propagation:** Forwards user identity to upstream services via impersonation headers (Kubernetes) or equivalent mechanisms
- **Audit logs (Gateway 3.0.0+):** One JSON line per connection, request, and session, attributed to user, device, and resource. Common fields: `ts` (UTC ISO 8601 with ms), `category` (`audit` or `session_recording`), `event` (protocol-prefixed, e.g. `http.request`, `pg.connect`, `ssh.connect`), `version` (schema version, `"1"`), `conn_id`, `user` (`id`, `username`, `groups`), `device.id`, `resource` (`id`, `type`, `address`), and `error` (only on failure; the event name is unchanged). Protocol-specific fields go in an object named `http` (Kubernetes and Web App), `postgresql`, or `ssh`.
- **Session recording:** Asciicast v2 format, emitted as structured JSON to stderr with `category: "session_recording"` (was `logger`; earlier renamed from `gateway.audit` in 2.0). Each recording is split into segments (one log line each) with `asciicast`, `asciicast_sequence_num` (starts at 1), and `asciicast_final` (`true` on the last segment). Kubernetes recordings are identified by `http.id`; SSH recordings by `conn_id` plus `ssh.channel.id`. Routable via Vector, Fluentd, Fluent Bit, etc.
- **Metrics:** Prometheus endpoint on port 9090; supports PodMonitor, ServiceMonitor, PrometheusRule, and Grafana dashboards
- **Deployment:** Helm chart hosted at `ghcr.io/twingate/helmcharts/gateway`; recommended as subchart of Twingate Operator
- **Minimum client version:** 2025.175; Privileged Access available on macOS, Windows, Linux only
- **Releases:** Semantic versioning via `make cut-release` (dev) or `make cut-release-prod`
- **Service annotations:** Instead of a standalone `TwingateResource`, the operator can create a resource from annotations on a Service (`resource.twingate.com/downstreamPort`, `resource.twingate.com/upstreamPort`; `upstreamPort` defaults to the Service's port if it exposes only one). See the operator wiki's "Annotating a Service" section in the Privileged Access Management User Guide.

## Migration to 3.0
Gateway 3.0 changes the audit and session recording log format; the config file and Helm values are unchanged. It matters only if you parse, filter, route, or alert on those lines.
- `logger` is now `category`; audit lines no longer have `levelname` or `message`, and use `event` plus an `error` code instead.
- `version` is the log schema version, not the Gateway build version.
- Session recordings: use `asciicast_final` instead of `message == "session finished"`, and `http.id` instead of `request_id`.
- Timestamps are UTC in all logs, including the system log.
- Default keys when type/size are unset: ECDSA P-384 or RSA 3072; the SSH Gateway key defaults to ECDSA rather than Ed25519. If a Vault role, Google Cloud CA pool, or upstream `sshd` restricts key types, allow these first or set key `type` and `bits` explicitly.
- The Helm chart fails to render if the Gateway service account resolves to `default` (e.g. `serviceAccount.create: false` with an empty or `default` name, or `fullnameOverride` producing `default`). Set a dedicated `serviceAccount.name` or `serviceAccount.create: true`.
- Other migration pages: 1.0 to 2.0, 0.21 to 1.0.

## Prerequisites
- Twingate account with admin privileges
- Twingate Client (≥2025.175) and Connector deployed
- Kubernetes deployments: Helm, kubectl, Kubernetes cluster v1.31+
- SSH deployments: Docker, Linux host reachable from Connector on port 8443
- Development: asdf, Docker, KinD, kubectl, helm-unittest, Caddy; add `127.0.0.1 acme.test` to `/etc/hosts`

## Usage / Step-by-Step (Kubernetes)

1. Choose a Remote Network for the cluster (an existing one, such as the cluster's VPC network, or a new one) and note its ID; create an API key in Twingate Admin Console. The operator creates the Connector and the cluster's Resource in that Remote Network.
2. Install Gateway via Twingate Operator Helm chart with `gateway.enabled: true`
3. Define the cluster API server resource in values under `gateway.twingateOperator.kubernetesResource` (`name`, `alias`); this replaces the earlier `gateway.twingate.resource` annotation settings
4. Deploy a `TwingateConnector` in the cluster
5. Assign user/group to the resource in Admin Console
6. In Twingate Client, click "Sync Kubernetes Configuration" — kubeconfig updated automatically
7. Verify: `kubectl --context twingate-<cluster> auth whoami` — output includes `twingate:authenticated` in the Groups field

## Web App Integration Spec (for Coding Agents)

A natural-language specification (`Web-App-Integration-Spec.md`) is provided for admins to share with developers or AI coding agents building internal web apps behind the Gateway. Admins fill in the "Settings from your admins" table before distributing it.

### Token verification rules
- The Gateway adds an `Authorization: Bearer <token>` header (a JWT signed by Twingate, type `GAT`) to every inbound request server-side; browsers never see it. The app needs only this header; request any additional Gateway-set headers from admins.
- Verify on every request in a single app-wide layer before routing; per-route or per-action group checks may follow. Covers every path and method, including static files, framework built-ins, non-existent paths (return `401`, not `404`), WebSocket and SSE upgrade requests; close WebSocket with code `1008` when token `exp` passes.
- Default exemption: `GET /healthz` (exact match), returns `ok`. Additional exempt endpoints (e.g. readiness checks) must be explicitly approved by admins, matched exactly, and must never return user data or sensitive content.
- Never log, store, or display the token or `Authorization` header.
- **Never trust any request header for identity or decisions** regardless of name (`X-Twingate-User` included). Only the verified token counts. The Gateway overwrites only the headers admins configure it to set; any other header comes from the browser.
- Only forward the token to backend services that are deployed