---
source: https://www.twingate.com/docs/pam-authentication-authorization
type: docs
fetched: 2026-12-27
source_version: 67b2afbf97d66cc46a85ff9020f821c663779429df5b7f4fa44d68f0f4569f52
trust: official
---

# Authentication and Authorization (Twingate PAM)

## Summary
Twingate decides who can reach a PAM Resource, and the Gateway enforces that decision on every connection. The Gateway authenticates to the Resource with a credential only it holds, then either passes the Twingate identity to the Resource or uses a single configured account. The Resource's own model (RBAC, DB roles, OS permissions) does the authorization.

## Key Information
- **User access controls** (same as Network Resources):
  - Group membership for users; direct assignment for Service Accounts (authenticate with a Service Key)
  - Security Policies requiring MFA, device trust, or location
  - JIT Access Requests and Ephemeral Access (time-limited access)
- **Gateway Access Token**: a Twingate-signed JWT issued by the Controller only if all Resource controls are met. It names the user, the user's Groups that grant access to the Resource, and the Resource.
- The Client presents the token in its TLS connection to the Gateway, plus a signature over the TLS session made with the Client's private key. A token copied to another device is rejected.
- The Gateway verifies signature and expiry on every connection using Twingate public keys held in memory, with no call to Twingate.
- Removing access also closes open sessions.
- **Resource authentication**: the Gateway uses its own credential, such as a Kubernetes service account token, a short-lived cloud IAM token for a database, or a short-lived SSH certificate signed by the Gateway's SSH CA. No user device, CI runner, or agent sandbox holds Resource credentials.
- **Web apps** have no Gateway credential. They trust the Gateway Access Token or identity headers sent by the Gateway.
- **Identity propagation** (when supported): the Gateway passes the Twingate username and Groups, e.g. as Kubernetes impersonation headers, or as the token or identity headers for web apps. The service authorizes using its own model (e.g. Kubernetes RBAC bindings on `Group` subjects).
- Only Groups that grant access to the Resource are sent, so a binding applies only while that Group has access in Twingate.
- **Without propagation**: all users map to one account (e.g. a database user or an OS account on an SSH server), and that account's permissions apply to everyone with access.
- The Gateway audit log records the Twingate identity for each session.
- The Gateway has no authorization policy of its own.

## Gotchas
- Anyone who controls the Gateway can use its Resource credentials.
- Web apps must accept requests only from the Gateway, since they rely on the token or headers it sends.
- An approved Access Request applies to the whole Resource, so it also activates every other Group that grants the user access to the Resource through an Access Request.
- Example: a Group bound to `edit` and assigned to the Resource with Access Requests enabled grants `edit` only during the approved period.
- With shared-account resource types, per-user permissions can't be differentiated in the Resource. Use the audit log for attribution.

## Related Docs
- Service Accounts (https://www.twingate.com/docs/services)
- Security Policies (https://www.twingate.com/docs/security-policies)
- JIT Access Requests (https://www.twingate.com/docs/jit-access-requests)
- Ephemeral Access (https://www.twingate.com/docs/ephemeral-access-to-resources)
- Two enforcement layers (https://www.twingate.com/docs/pam-concepts#two-enforcement-layers)
- Trust boundaries (https://www.twingate.com/docs/pam-architecture#trust-boundaries)
- Resource types (https://www.twingate.com/docs/pam-resource-types), which describes each type's Gateway credential and identity propagation