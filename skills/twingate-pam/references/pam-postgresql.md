---
source: https://www.twingate.com/docs/pam-postgresql
type: docs
fetched: 2026-12-27
source_version: 1685063fd11f55e163ba842326dddc1c53b893d61ea49e121dd94b7c3d1d8e1b
trust: official
---

# Privileged Access for PostgreSQL

## Summary
A PostgreSQL Resource is a database accessed through the Twingate Gateway. Clients (`psql`, GUI tools) send no password. The Gateway authenticates to the database as a single database user set on the Resource, using a stored password, an AWS RDS IAM token, or a GCP access token. It logs each statement under the Twingate identity that sent it.

## Key Information
- Supports PostgreSQL 11+ over wire protocol 3.0+.
- Platforms: self-hosted PostgreSQL, Amazon RDS/Aurora/RDS Proxy, Google Cloud SQL.
- Everyone with access to a Resource connects as the same database user. The username in the client connection string is ignored.
- The Resource's `database` field only sets the database in the connection string given to the Client. It does not restrict which database a client opens. The database user's privileges decide that.
- To give Groups different privileges, create one Resource per database user, each with its own alias, and grant each Group the Resource it needs.
- Revoking access or letting a JIT grant expire closes open sessions, not just new connections.
- Authentication methods:
  - **Password**: stored in the Gateway configuration (self-hosted).
  - **AWS IAM**: Gateway generates an RDS IAM auth token (RDS, Aurora, RDS Proxy).
  - **GCP IAM**: Gateway impersonates the Google service account set on the Resource (Cloud SQL).
- TLS to the database:
  - Password method: set the TLS mode on the Resource. Any mode other than `NONE` requires TLS 1.3 on the database.
  - AWS/GCP IAM: always TLS. The Gateway downloads the CA automatically. RDS verifies the certificate matches the Resource address. Cloud SQL verifies the certificate belongs to the configured instance, so the address can be an IP.

## Prerequisites
- Connector 1.82.0+ on every Connector in the Remote Network
- Client: macOS 2026.357+, Windows 2026.351+, Linux 2026.351+ (iOS and Android unsupported)
- Gateway with PostgreSQL enabled
- Kubernetes Operator 3.2.0+ or Twingate Terraform provider 5.4.0+

## Configuration Values
- Kubernetes Operator chart: `gateway.postgresql.enabled: true`
- Gateway Helm chart: `postgresql.enabled: true`
- Gateway config file: a `postgresql` section
- `downstream.port`: the Resource port (e.g. 5432)

## Connecting
- psql: `psql "postgresql://db.prod.internal/orders"` (no password prompt)
- Verify the user: add `-c "SELECT current_user"`
- GUI clients: Host = Resource address or alias; Port = Resource port; Database = target DB; Username = any value; Password = empty; SSL mode = `prefer` or `disable`. The Client's "Open with" menu launches supported GUI clients.

## Audit Log
Logs connections, disconnections, failures (e.g. `login_rejected`, `unreachable_upstream`), cancel requests, every statement (SQL text and bound parameters), and results (command, row count, or error code). It does not log returned rows or `COPY` data, truncates SQL text and parameters over 64 KiB, and does not record sessions.

## Gotchas
- `sslmode=require` or stricter, and `sslnegotiation=direct`, fail. Use `prefer` or `disable`; the Client-to-Gateway path is already encrypted.
- Replication connections (the `replication` startup parameter, e.g. `pg_basebackup`, `pg_receivewal`) are unsupported.
- Without a database in the connection string, `psql` uses a database named after your local username.
- Managed databases may have stricter version requirements, listed on their setup pages.

## Related Docs
- Self-hosted PostgreSQL (https://www.twingate.com/docs/pam-postgresql-self-hosted)
- Amazon RDS and Aurora (https://www.twingate.com/docs/pam-postgresql-amazon-rds)
- Google Cloud SQL (https://www.twingate.com/docs/pam-postgresql-cloud-sql)
- Gateway (https://www.twingate.com/docs/gateway)
- Gateway audit logs (https://www.twingate.com/docs/gateway-audit-logs)
- Gateway Kubernetes Operator, additional Gateways (https://www.twingate.com/docs/gateway-kubernetes-operator#additional-gateways)
- Deploy the Gateway with Terraform (https://www.twingate.com/docs/gateway-terraform)
- Just-in-time access requests (https://www.twingate.com/docs/jit-access-requests)
- Two enforcement layers (https://www.twingate.com/docs/pam-concepts#two-enforcement-layers)