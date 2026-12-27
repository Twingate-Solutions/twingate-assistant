---
source: https://www.twingate.com/docs/pam-concepts
type: docs
fetched: 2026-12-27
source_version: a0e0ea7d3d5857c9aca3470c855d911798a263f3bb5f329428272a0ad7e1f972
trust: official
---

# Page Title
Privileged Access Management Concepts

## Summary
Privileged Access Management (PAM) extends Twingate ZTNA with the Gateway and PAM Resources. A PAM Resource uses the same access model as a Network Resource (Groups, Security Policies, JIT Access Requests, Ephemeral Access) but is accessed at Layer 7 through the Gateway, which authenticates to the Resource with its own credential and records audit logs and sessions.

## Key Information
- **Gateway**: an open-source Layer 7 reverse proxy deployed in your private network (source: https://github.com/Twingate/gateway). Connectors forward PAM Resource connections to it.
- **Gateway behavior**: validates the user's Gateway Access Token, authenticates to the Resource with its own credential, and logs each request and session under the user's identity.
- **Network Resource**: Layer 4 (TCP, UDP, ICMP) to a host, IP range, or domain. Flow: Client → Connector → Resource.
- **PAM Resource**: Layer 7 application using the resource type's own protocol (Kubernetes API, HTTP, PostgreSQL). Flow: Client → Connector → Gateway → Resource.
- **Authentication differences**:
  - Network Resource: the user signs in with their own credentials stored on the device.
  - PAM Resource: the Gateway uses its own credential and passes the Twingate user or Service Account, plus the Groups granting access, where the resource type supports it. No Resource credential on the device.
- **Audit**: Network Resources produce network events in Twingate. PAM Resources add Gateway audit logs and session recordings stored in your infrastructure.
- **Access controls**: Groups grant access. Security Policies can require MFA, device posture, and location. JIT Access Requests and Ephemeral Access limit access in time.

## Two Enforcement Layers
1. **Network layer (Client and Connector)**: checks each new connection against current access, periodically re-checks open connections, and closes those that no longer pass.
2. **Application layer (Gateway)**: checks the Gateway Access Token on each new connection and closes open connections when the token expires.

When the Gateway accepts connections only from Connectors, every connection passes the network layer first. After an admin removes access, open `kubectl`, `psql`, SSH, and browser sessions close within seconds to minutes (depending on the change) without waiting for token expiry.

## Prerequisites
- A Twingate network with Connectors (implied).
- A Gateway deployed in your private network (see Gateway docs).

## Configuration Values
None given on this page.

## Gotchas
- Restrict the Gateway to accept connections only from Connectors (recommended). Otherwise, traffic can bypass the network-layer enforcement.
- Credential passing of the user or Service Account identity and Groups depends on the resource type supporting it.
- Gateway audit logs and session recordings live in your infrastructure, so you must manage their storage.

## Related Docs
- How Twingate works (https://www.twingate.com/docs/how-twingate-works)
- Security Policies (https://www.twingate.com/docs/security-policies)
- JIT Access Requests (https://www.twingate.com/docs/jit-access-requests)
- Ephemeral Access (https://www.twingate.com/docs/ephemeral-access-to-resources)
- PAM Architecture (https://www.twingate.com/docs/pam-architecture)
- PAM resource types (https://www.twingate.com/docs/pam-resource-types)
- Gateway, Location and network access (https://www.twingate.com/docs/gateway#location-and-network-access)
- Authentication and Authorization (https://www.twingate.com/docs/pam-authentication-authorization)