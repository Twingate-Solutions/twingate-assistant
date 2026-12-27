---
source: https://www.twingate.com/docs/pam-postgresql-self-hosted
type: docs
fetched: 2026-12-27
source_version: b238dfcde14ddb8f0043f0a6ce12a92fcd6d62bcc053e1ca9ef5e45c57d1a769
trust: official
---

# Self-hosted PostgreSQL (Twingate PAM)

**Source:** https://www.twingate.com/docs/pam-postgresql-self-hosted

## Summary
Covers database and Gateway setup for password authentication to a self-hosted PostgreSQL database through a Twingate Gateway. The Gateway holds the database password in its configuration, so users never store database credentials on their devices. For how PostgreSQL Resources work in general, see Privileged Access for PostgreSQL (https://www.twingate.com/docs/pam-postgresql).

## Key Information
- Twingate controls who can reach the database. PostgreSQL controls what they can do.
- Every Twingate user and Service Account with access to a Resource connects as the same database user, so that user's privileges apply to all of them.
- A PostgreSQL Resource is bound to a Gateway with PostgreSQL enabled, in the same Remote Network as the database. Its address is a hostname or IP the Gateway can reach.
- Add the Resource address and alias to the Gateway's TLS certificate (see Gateway TLS Management, https://www.twingate.com/docs/gateway-tls).

## Prerequisites
- Client, Connectors, and Gateway meeting the PostgreSQL requirements (https://www.twingate.com/docs/pam-postgresql#requirements)
- Self-hosted PostgreSQL 11+ reachable by the Gateway
- Permission to create database users and edit `pg_hba.conf`

## Step-by-Step
1. **Create the user.** On PostgreSQL 11–13, first run `SET password_encryption = 'scram-sha-256';`, then `CREATE ROLE db_viewer LOGIN PASSWORD '<password>';`.
2. **Edit `pg_hba.conf`.** Add `host orders db_viewer 10.0.12.0/24 scram-sha-256` (replace with the Gateway IP/subnet) above any other matching line. Reload with `SELECT pg_reload_conf();`.
3. **Grant privileges.** On PG 14+, use `GRANT pg_read_all_data TO db_viewer;`. On PG 11–13, grant `USAGE` on the schema, `SELECT` on tables and sequences, and `ALTER DEFAULT PRIVILEGES FOR ROLE <table owner> ...` for future tables.
4. **Enable TLS** on the database (`ssl = on`, server certificate) unless using `NONE`.
5. **Add the credential to the Gateway.** Set a unique `name` and `passwordFile`. On Kubernetes, create a Secret with key `password` and set `passwordSecretName`.
6. **Create the Resource** via the Kubernetes Operator (`TwingateResource` with `type: PostgreSQL`, `gatewayRef`, plus `TwingateResourceAccess`) or Terraform (`twingate_postgresql_resource`).

## Configuration Values
- TLS modes: `VERIFY_FULL` (chain + hostname), `VERIFY_CA` (chain only), `INSECURE` (encrypted, unverified), `NONE` (plain text).
- Operator: `upstream.tlsMode` defaults to `NONE`. Terraform: `upstream.tls_mode` defaults to `VERIFY_FULL`.
- Gateway credential fields: `name`, `passwordFile`, `passwordSecretName`, `clientCertificateFile`, `clientPrivateKeyFile`, `clientCertificate.secretName` (TLS Secret).
- Gateway setting `upstreamTrustedCABundles` adds trusted CAs.
- Resource fields: `database`, `auths[].password.user`, `auths[].password.credential`, `downstream.port`, `upstream.port` (5432).
- Kubernetes Helm values go under `gateway:` with `postgresql.enabled: true`.

## Optional Client Certificate
- Requires a TLS mode other than `NONE`.
- Set `ssl_ca_file` on the database. Use a `hostssl` line with `clientcert=verify-full` (PG 12+; the common name must equal the DB user). On PG 11, use `clientcert=1`, which checks the chain only.
- The Gateway still authenticates with the password.

## Gotchas
- All non-`NONE` TLS modes require database TLS 1.3 support (PostgreSQL built with OpenSSL 1.1.1+).
- `VERIFY_FULL` checks the subject alternative names, not the common name.
- A `host` line matching before the `hostssl` line skips the client certificate check. Order matters.
- MD5-stored passwords are rejected by `scram-sha-256` rules. Re-set the password with `ALTER ROLE` after changing `password_encryption`.
- `pg_read_all_data` is unavailable before PG 14.
- Always set the TLS mode explicitly because the defaults differ between the Operator and Terraform.

## Troubleshooting
- If TLS fails but `NONE` works, check the Gateway logs for a certificate chain, SAN, or protocol version error.

## Related Docs
- Privileged Access for PostgreSQL (https://www.twingate.com/docs/pam-postgresql)
- Gateway TLS Management (https://www.twingate.com/docs/gateway-tls)
- PostgreSQL privileges (https://www.postgresql.org/docs/current/ddl-priv.html)
- PostgreSQL TLS (https://www.postgresql.org/docs/current/ssl-tcp.html)