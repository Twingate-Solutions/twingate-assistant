---
source: https://www.twingate.com/docs/pam-architecture
type: docs
fetched: 2026-12-27
source_version: 653ac6c4d18f99c6d67c32a9ca6c922a0c5c3a04de1d8146da01b9859f4d88d2
trust: official
---

# PAM Architecture

## Summary
Twingate Privileged Access Management (PAM) builds on the Client, Connector, and Controller of Twingate ZTNA and adds the Twingate Gateway, an open-source Layer 7 reverse proxy deployed in your private network. The Gateway sits between Connectors and the services that PAM Resources represent, terminates TLS, authenticates to services with its own credentials, and logs sessions under the user's identity.

## Key Information
- Gateway source: open source (https://github.com/Twingate/gateway). Each Gateway belongs to one Remote Network and serves the PAM Resources bound to it. A Remote Network can have multiple Gateways.
- Each PAM Resource is bound to exactly one Gateway.
- **Address**: where the Gateway reaches the service (e.g. `10.0.0.1`).
- **Alias**: unique name users connect to (e.g. `prod-cluster.int`). It distinguishes Resources that share an address. The Gateway connects to the address.
- **Gateway address**: where Connectors reach the Gateway (e.g. `gateway.int`). It is shared by all Resources on that Gateway.
- **Downstream**: user tool (kubectl, psql, browser) to Gateway. The Client intercepts only on this port.
- **Upstream**: Gateway to service, on the port the service listens on.
- Both ports default to the service's standard port (443 Kubernetes, 5432 PostgreSQL). Web App Resources must set the port explicitly.
- Resource types may also configure TLS per connection (verify service certificate, serve HTTPS to the browser).

## Connection Flow
1. The user's tool connects to the Resource address or alias, and the Client intercepts it.
2. The Client gets a Gateway Access Token from the Controller, issued only if all Security Policies on the Resource are met.
3. The Client sends the connection through the encrypted tunnel to a Connector, which forwards it to the Gateway address.
4. Inside the tunnel, the Client opens TLS to the Gateway and sends the token in an HTTP `CONNECT` request, plus a signature over the TLS session made with the Client's private key (a copied token fails elsewhere).
5. The Gateway verifies the token and signature, and checks that the requested address and port match the token's Resource.
6. The Gateway authenticates to the service with its own credential and passes user identity where supported (see Identity propagation).
7. The Gateway relays traffic and logs requests and sessions under the user's identity.

## Encryption Layers
- Encrypted tunnel: Client to Connector (ZTNA).
- Client to Gateway TLS: carries the token. The Connector cannot decrypt it, and the Gateway terminates it. The Client validates the Gateway certificate against the X.509 CA registered with the Gateway and against the dialed hostname, so **the certificate must cover every Resource address and alias the Gateway serves**.
- Application protocol: decrypted only on the Gateway. Relays and other Twingate infrastructure cannot decrypt it.
- Downstream: the tool verifies the Gateway certificate against a CA synced by the Client or the device trust store.

## Gotchas
- Anyone who can change Gateway configuration or read its secrets can reach its Resources, so restrict access accordingly.
- The Controller is not in the data plane. The Gateway's only outbound connection to Twingate fetches the public keys used to verify tokens.
- Audit logs and session recordings stay in your environment and are never uploaded to Twingate.
- If Twingate is unreachable, Clients with valid tokens keep connecting until expiry. Clients without a token cannot start new sessions. A Gateway that starts or restarts while offline has no keys and rejects all connections.
- Break-glass: the Gateway is added as an extra trusted identity (e.g. Kubernetes impersonation binding, SSH CA), so existing kubeconfigs and `authorized_keys` keep working. A web app that signs users in only via Gateway identity headers has no fallback, so keep a local admin account.

## Related Docs
- How Twingate works (https://www.twingate.com/docs/how-twingate-works)
- Gateways and Remote Networks (https://www.twingate.com/docs/gateway#gateways-and-remote-networks)
- PAM resource types (https://www.twingate.com/docs/pam-resource-types)
- Identity propagation (https://www.twingate.com/docs/pam-authentication-authorization#identity-propagation)
- Gateway TLS Management (https://www.twingate.com/docs/gateway-tls)
- Gateway audit logs (https://www.twingate.com/docs/gateway-audit-logs)
- Gateway session recordings (https://www.twingate.com/docs/gateway-session-recordings)