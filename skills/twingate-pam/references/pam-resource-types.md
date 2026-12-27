---
source: https://www.twingate.com/docs/pam-resource-types
type: docs
fetched: 2026-12-27
source_version: 12bfa9e532ea7589bf6104a0149eeef9a43341964600e4965c49255cb3a71178
trust: official
---

# Privileged Access Management Resource Types

## Summary
A PAM Resource's type determines the protocol the Gateway proxies, how the Gateway authenticates to the service, how the user's Twingate identity reaches that service, and what the Gateway audit log records. Supported types are Kubernetes, Web Apps and HTTP APIs, PostgreSQL, and SSH. Each type has its own page covering setup, connection, and logging.

## Key Information

- **Kubernetes**
  - The Gateway forwards each request to the cluster's API server with the user's Twingate identity in Kubernetes impersonation headers.
  - Kubernetes RBAC authorizes Twingate users and Groups.
  - The Client syncs a kubeconfig context for each Kubernetes Resource the user can access.
- **Web Apps and HTTP APIs**
  - The Gateway forwards each HTTP request with the user's identity in a signed JWT or identity headers, so the app needs no separate login.
  - The Gateway can serve HTTPS on the app's internal address using a certificate from a private or public CA, even if the app serves plain HTTP.
  - Users open the app in a browser or call REST, GraphQL, or gRPC APIs with existing clients.
- **PostgreSQL**
  - The Gateway authenticates as the Resource's database user, using either a password stored on the Gateway or, for managed cloud databases, a short-lived cloud IAM token it generates.
  - Users connect with any PostgreSQL client and need no database password or cloud CLI.
- **SSH**
  - The Gateway authenticates with a short-lived certificate from its SSH certificate authority, so no keys are distributed to devices or added to `authorized_keys`.
  - Every user's session runs as one OS account configured for the Resource.
  - The Client syncs the Gateway's host CA to `known_hosts`, so `ssh` trusts the Gateway without a host key prompt.

## Prerequisites
The page does not list any. Per-type prerequisites are on the individual pages.

## Step-by-Step
Not applicable. This is an overview page. See the per-type pages for setup.

## Configuration Values
None on this page. Type-specific settings include:
- Kubernetes: cluster API server
- Web: certificate source (private or public CA)
- PostgreSQL: database user, with a stored password or cloud IAM
- SSH: the single OS account

## Gotchas
- SSH sessions all run as one configured OS account, so per-user attribution comes from the Gateway audit log rather than from OS accounts.
- Kubernetes authorization depends on RBAC rules that reference Twingate users and Groups.
- Web apps receive identity through a signed JWT or identity headers, so the app must be set up to trust and consume them.

## Related Docs
- Privileged Access for Kubernetes (https://www.twingate.com/docs/pam-kubernetes)
- Privileged Access for Web Apps and HTTP APIs (https://www.twingate.com/docs/pam-web-apps)
- APIs and gRPC (https://www.twingate.com/docs/pam-web-apps-grpc)
- App Integrations (https://www.twingate.com/docs/pam-web-apps-integrations)
- Developer Guides (https://www.twingate.com/docs/pam-web-apps-developer-guides)
- Privileged Access for PostgreSQL (https://www.twingate.com/docs/pam-postgresql)
- Privileged Access for SSH (https://www.twingate.com/docs/pam-ssh)