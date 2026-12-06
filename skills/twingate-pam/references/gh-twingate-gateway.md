---
source: https://github.com/Twingate/gateway
type: github
fetched: 2026-12-06
source_version: a467f79de2d31101dc1cec395f5b43633d68a0ea
trust: official
---

# Twingate Gateway

## Summary
The Twingate Gateway is a Layer 7 reverse proxy, part of Twingate Privileged Access Management (PAM), deployed inside your environment. It propagates user identity to upstream services (Kubernetes API servers, SSH servers, web apps) and audits user activity, including session recording and replay.

## Key Information
- Supported protocols: Kubernetes (RBAC integration, session recording for `kubectl`), SSH (certificate-based auth, CA management, shell/exec/SFTP/port forwarding), Web App (identity passed via injected request headers, HTTP request auditing).
- Databases are listed as "Coming Soon."
- PAM is free for up to five Kubernetes, SSH or Web App resources; contact Twingate for further pricing.
- Container images are published on Docker Hub (https://hub.docker.com/r/twingate/gateway).
- Default branch: `master`.
- Latest release highlights:
  - Feature: the `TwingateGateway` address can be set in the Helm chart (#681).
  - Feature: HTTP/2 support for Kubernetes and Web App (#686).
  - Fix: SSH connections still being set up are now closed on shutdown (#658).
  - Other: protocol client TLS handshake now happens in HTTP backends (#684); Go bumped to 1.27.4 plus dependency updates.

## Prerequisites
The README does not list any. Per-protocol requirements are in the wiki quick start guides.

## Usage / Step-by-Step
The README has no install steps. Follow the per-protocol quick start guides in the wiki:
1. Pick a protocol (Kubernetes, SSH or Web App).
2. Open its Overview and Quick Start Guide in the wiki (https://github.com/Twingate/gateway/wiki).

## Configuration Values
Not documented in the README. The release notes confirm a Helm chart setting for the `TwingateGateway` address (#681), but no parameter name or values are given.

## Gotchas
- Configuration details live in the wiki, not the README.
- The Helm chart address setting and HTTP/2 support are only available in releases that include #681 and #686.

## Related Docs
- Wiki (https://github.com/Twingate/gateway/wiki)
- How It Works (https://github.com/Twingate/gateway/wiki/How-It-Works)
- Kubernetes Overview (https://github.com/Twingate/gateway/wiki/Kubernetes-Overview)
- Kubernetes Quick Start Guide (https://github.com/Twingate/gateway/wiki/Kubernetes-Quick-Start-Guide)
- SSH Overview (https://github.com/Twingate/gateway/wiki/SSH-Overview)
- SSH Quick Start Guide (https://github.com/Twingate/gateway/wiki/SSH-Quick-Start-Guide)
- Web App Overview (https://github.com/Twingate/gateway/wiki/Web-App-Overview)
- Web App Quick Start Guide (https://github.com/Twingate/gateway/wiki/Web-App-Quick-Start-Guide)
- Developer Guide (https://github.com/Twingate/gateway/wiki/Developers)
- Twingate PAM (https://www.twingate.com/docs/privileged-access-management)
- Demo (https://youtu.be/kLE9txLo8Kg?si=iUrjzFuILMwnWCVI&t=1038)
- Twingate forum (https://forum.twingate.com/)
- Support tickets (https://help.twingate.com/)