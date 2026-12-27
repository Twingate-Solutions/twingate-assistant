---
source: https://www.twingate.com/docs/privileged-access-management
type: docs
fetched: 2026-12-27
source_version: 0d299d77b25eb91c629be0bda04f9a49532a3010058ec7aeb1ca13fcfa227fbb
trust: official
---

# Page Title
Privileged Access Management Overview (Twingate PAM)

# Summary
Twingate PAM extends Twingate access control from the network layer to the application layer. Users and AI agents connect with their usual tools through the Twingate Gateway, which authenticates to the Resource on their behalf, so no credentials live on user devices, CI runners, or agent sandboxes. Every privileged action is logged under one Twingate identity.

# Key Information
- **Gateway**: the one new component PAM adds on top of Twingate ZTNA. It is an open-source (https://github.com/Twingate/gateway) Layer 7 reverse proxy deployed in your private network.
- **Traffic path**: Client → Connector (over ZTNA) → Gateway → Resource.
- **Gateway behavior**: verifies the user's token on every connection and authenticates to the Resource with its own credential. Depending on the resource type, it either passes the user's Twingate identity or authenticates as a configured account (an OS account on SSH, a database user).
- **Supported resource types**: Kubernetes, Web Apps and HTTP APIs, PostgreSQL, SSH.
- **Audit**: the Gateway logs every request and session under the user's identity and records interactive sessions. Logs and recordings are structured JSON, stay on your infrastructure, and are never uploaded to Twingate. Forward them to a SIEM or object storage with your own pipeline.
- **Encryption**: traffic is decrypted only on the Gateway, so Twingate never sees request, command, or session content.
- **Enforcement**: access is checked on every connection. Device posture failure, expiry of a JIT Access Request or Ephemeral Access grant, or admin revocation closes open sessions, not only new connections.
- **Use cases**:
  - AI agent sandboxing, with agents connecting through a Headless Client.
  - SSO for internal web apps, where apps read a signed JWT with user identity, groups, and device, so no OAuth client or secret is needed.
  - Just-in-time privilege escalation, where approval sends a Group to the Kubernetes API server and cluster RBAC grants write access.
  - Bastion host replacement, using short-lived SSH certificates for servers and Gateway-held credentials for databases.
  - Audit and session recording.
- **Auto-Sync**: the Client adds and removes kubeconfig contexts and trusts the Gateway's SSH certificate authority.
- **Availability**: trial on the Home plan, add-on for Business and Enterprise.

# Prerequisites
- A Twingate account on a plan that includes PAM.
- A private network or cluster where you can deploy the Gateway.
- For the quick start, a Kubernetes cluster.

# Step-by-Step
The overview points to the quick start, which deploys a Gateway in a Kubernetes cluster and connects to its API server with your Twingate identity. Gateway deployment options are the Kubernetes Operator or Terraform. The page gives no detailed steps.

# Configuration Values
None on this page. The detail is in the Gateway and resource-type pages.

# Gotchas
- Network-level access control alone doesn't remove credentials or give a single identity across systems. PAM adds that at the application layer.
- You deploy and operate the Gateway, and you own retention of audit logs and recordings.
- Identity propagation depends on the resource type. Some types use a configured account instead.

# Related Docs
- Quick start (https://www.twingate.com/docs/pam-quick-start)
- Concepts (https://www.twingate.com/docs/pam-concepts)
- Architecture (https://www.twingate.com/docs/pam-architecture)
- Authentication and Authorization (https://www.twingate.com/docs/pam-authentication-authorization)
- Gateway (https://www.twingate.com/docs/gateway)
- Gateway Audit Logs (https://www.twingate.com/docs/gateway-audit-logs)
- Resource types (https://www.twingate.com/docs/pam-resource-types)
- Kubernetes (https://www.twingate.com/docs/pam-kubernetes)
- SSH (https://www.twingate.com/docs/pam-ssh)
- PostgreSQL (https://www.twingate.com/docs/pam-postgresql)
- Web Apps (https://www.twingate.com/docs/pam-web-apps)
- Sandbox AI Agents (https://www.twingate.com/docs/pam-sandbox-ai-agents)
- Guides (https://www.twingate.com/docs/pam-guides)
- JIT Access Requests (https://www.twingate.com/docs/jit-access-requests)
- Ephemeral Access (https://www.twingate.com/docs/ephemeral-access-to-resources)