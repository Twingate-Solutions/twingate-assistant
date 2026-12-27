---
source: https://www.twingate.com/docs/gateway
type: docs
fetched: 2026-12-27
source_version: 1795794a14f225af8f2fa2136e64c5ae4945204a944fd4a22927917868c65c8f
trust: official
---

# Gateway

## Summary
The Twingate Gateway is an open-source Layer 7 reverse proxy that runs in your private network between Connectors and PAM Resources. It verifies each user's Gateway Access Token, authenticates to Resources with credentials only it holds, and writes audit logs and session recordings to storage you own. Source code: Gateway on GitHub (https://github.com/Twingate/gateway).

## Key Information
- Each Gateway belongs to exactly one Remote Network.
- Each PAM Resource is bound to exactly one Gateway in its Remote Network.
- One Gateway can serve Resources of every resource type.
- Run multiple Gateways in a Remote Network when Resources need:
  - **Different network reach.** A Gateway must reach the address of every Resource bound to it. Resources in separate clusters or VPCs need a Gateway in each (e.g., one per Kubernetes cluster).
  - **Different certificate authorities.** A Gateway registers one CA with Twingate and uses at most one on-demand issuer. Resources needing certs from different CAs (e.g., private CA for internal web apps vs. publicly trusted certs) go on separate Gateways.
- For multiple instances of one Gateway for availability, see High Availability.
- The Gateway and Connectors do not need to run on the same host or cluster as the Resource.

## Prerequisites
- A Remote Network with Connectors deployed.
- PAM Resources to bind to the Gateway.
- Network paths as listed under Network Requirements.

## Network Requirements
- **Gateway → Resource:** network access to each Resource's address and port.
- **Connectors → Gateway:** every Connector in the Remote Network must reach the Gateway address, since any may carry a connection.
- **Gateway → Twingate:** outbound HTTPS to `<network>.twingate.com`, used to fetch public keys that verify Gateway Access Tokens.
- Restrict inbound traffic to the Gateway to only those Connectors and load balancer health checks, so every connection passes network-layer checks first.

## Kubernetes Layouts
- **Connectors and Gateway both in the cluster:** the Kubernetes Operator deploys both.
- **Gateway in cluster, Connectors outside:** existing Connectors (e.g., on VMs) keep running and reach the Gateway via a load balancer or private endpoint.

## Deployment and Operations
Deploy as code with the Kubernetes Operator or Terraform. Configure these during installation:
- TLS Management: static, cert-manager, and on-demand certificates.
- High Availability: multiple replicas on Kubernetes, or VMs behind a TCP load balancer.
- Audit Logs: event schema, export to SIEM or object storage, session recordings.
- Monitoring: Prometheus metrics, alerting rules, Grafana dashboard (Kubernetes and VMs).

## Configuration Values
No specific env vars, CLI flags, or API parameters on this page. The only named value is the outbound endpoint `<network>.twingate.com`.

## Gotchas
- A Gateway can't span Remote Networks, and a Resource can't bind to more than one Gateway.
- Only one CA is registered per Gateway; mixing private and public CA Resources requires separate Gateways.
- Every Connector in the Remote Network needs a route to the Gateway, not just one.
- Blocking outbound HTTPS to `<network>.twingate.com` prevents token verification.

## Related Docs
- Architecture (https://www.twingate.com/docs/pam-architecture)
- Deployment (https://www.twingate.com/docs/gateway-deployment)
- TLS Management (https://www.twingate.com/docs/gateway-tls)
- High Availability (https://www.twingate.com/docs/gateway-high-availability)
- Audit Logs (https://www.twingate.com/docs/gateway-audit-logs)
- Monitoring (https://www.twingate.com/docs/gateway-monitoring)