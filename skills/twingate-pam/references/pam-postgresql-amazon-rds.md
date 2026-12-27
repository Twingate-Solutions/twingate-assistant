---
source: https://www.twingate.com/docs/pam-postgresql-amazon-rds
type: docs
fetched: 2026-12-27
source_version: 956521293e447f9110257d1e4572b128ec65dd62bab7ba897a57ea6acc1fb09f
trust: official
---

# PostgreSQL on Amazon RDS and Aurora

## Summary
The Twingate Gateway authenticates to RDS for PostgreSQL, Aurora PostgreSQL, or RDS Proxy using a short-lived RDS IAM auth token instead of a stored password. The Gateway signs the token with its own AWS identity, or with an IAM role it assumes. This page covers the AWS-side setup and Resource creation.

## Key Information
- The token is signed for one endpoint and port, AWS region, and database user. The signing credentials need `rds-db:connect` on that user.
- If the Resource specifies an IAM role, the Gateway assumes it first and signs with the role's credentials. Otherwise it signs with its own identity.
- Gateway AWS identity comes from where it runs:
  - EKS: IAM roles for service accounts (annotate the service account with `eks.amazonaws.com/role-arn`) or EKS Pod Identity (association for the Gateway namespace and service account).
  - EC2: instance profile.
- RDS Proxy: the Gateway authenticates to the proxy with an IAM token. The proxy authenticates to the database via a Secrets Manager secret or end-to-end IAM.
- The Gateway downloads the regional RDS CA bundle and verifies the DB certificate against it plus the system CA bundle. RDS Proxy certificates chain to a public Amazon CA, so the system bundle is used.

## Prerequisites
- Client, Connectors, and Gateway meeting the PostgreSQL requirements (https://www.twingate.com/docs/pam-postgresql#requirements)
- DB with IAM database authentication enabled (or an RDS Proxy requiring IAM auth), reachable by the Gateway
- TLS 1.3 support: RDS PostgreSQL 16+; Aurora PostgreSQL 11.20, 12.15, 13.11, 14.8 (or later minors) or 15.3+; PostgreSQL 11+ behind RDS Proxy
- Outbound HTTPS from the Gateway to the regional truststore host:
  - GovCloud (US): `truststore.pki.us-gov-west-1.rds.amazonaws.com`
  - China: `rds-truststore.s3.cn-north-1.amazonaws.com.cn`
  - Others: `truststore.pki.rds.amazonaws.com`
- AWS account permission to create and attach IAM policies

## Step-by-Step
1. Give the Gateway an AWS identity (EKS service account role or EC2 instance profile).
2. Grant permissions:
   - Gateway identity: `rds-db:connect` on the user ARN (no role specified), or `sts:AssumeRole` on the role (role specified).
   - The role (if used): `rds-db:connect` plus a trust policy allowing the Gateway identity.
   - ARN format: `arn:aws:rds-db:<region>:<account>:dbuser:<resource id>/<user>`
3. Create the DB user. For instance, cluster, or end-to-end IAM proxy: `CREATE ROLE db_viewer LOGIN;` then `GRANT rds_iam TO db_viewer;`. For a proxy using a Secrets Manager secret: `CREATE ROLE db_viewer LOGIN PASSWORD '<password>';` and do not grant `rds_iam`.
4. Grant privileges, e.g. `GRANT pg_read_all_data TO db_viewer;` (PostgreSQL 14+). On 11–13, grant `USAGE` on schemas, `SELECT` on tables and sequences, and `ALTER DEFAULT PRIVILEGES`.
5. Create the PostgreSQL Resource with the endpoint address (e.g. `orders.abc123.us-east-1.rds.amazonaws.com`). Add the address and alias to the Gateway TLS certificate (see Gateway TLS Management (https://www.twingate.com/docs/gateway-tls)).

## Configuration Values
- Kubernetes: `TwingateResource` with `type: PostgreSQL`, `gatewayRef.name`, `downstream.port`, `upstream.port`, `postgresql.database`, `auths[].awsIam.{user, region, assumeRoleArn (optional)}`. Grant access with `TwingateResourceAccess` (`resourceRef`, `principalExternalRef`).
- Terraform: `twingate_postgresql_resource` with `name`, `address`, `remote_network_id`, `gateway_id`, `database`, `auths = [{ aws_iam = { user, region, assume_role_arn } }]`, `access_group { group_id }`.

## Gotchas
- `<resource id>` is the resource ID (`db-`, `cluster-`, or `prx-` prefix), not the instance name.
- `rds_iam` takes precedence over password auth, so don't grant it for Secrets Manager-backed proxies.
- RDS Proxy doesn't support query cancellation.
- Troubleshooting from the Gateway operational log:
  - `failed to get the database credential`: no AWS credentials, or the role can't be assumed. Check `sts:AssumeRole` and the trust policy.
  - `PAM authentication failed`: RDS rejected the token. Check that IAM auth is enabled, `rds_iam` is granted, `rds-db:connect` is on the correct ARN.

## Related Docs
- Privileged Access for PostgreSQL (https://www.twingate.com/docs/pam-postgresql)
- Gateway TLS Management (https://www.twingate.com/docs/gateway-tls)
- AWS RDS IAM database authentication (https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html)