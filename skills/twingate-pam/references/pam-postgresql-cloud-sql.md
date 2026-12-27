---
source: https://www.twingate.com/docs/pam-postgresql-cloud-sql
type: docs
fetched: 2026-12-27
source_version: dc2d1e713aed1b3d82864bdaf8b7e87dcad3b898e55e94c3fce5c4fe51241bed
trust: official
---

# PostgreSQL on Google Cloud SQL

## Summary
Twingate Gateway can authenticate to Cloud SQL for PostgreSQL using GCP IAM instead of a stored password. The Gateway impersonates a Google service account (named on the Resource) to get a short-lived OAuth 2.0 access token, which is used as the database credential. This page covers the Google Cloud setup, database user setup, and Resource creation.

## Key Information
- The Gateway holds no database password. It uses Application Default Credentials and impersonates the service account set on the Resource.
- The database service account is also the database user.
- The Gateway downloads the instance's server CA and DNS names from the Cloud SQL Admin API to verify the instance certificate.
- Gateway Google identity source:
  - GKE: annotate the Gateway's Kubernetes service account with `iam.gke.io/gcp-service-account` (Workload Identity Federation for GKE).
  - Compute Engine VM: attach a service account with the `cloud-platform` access scope.

## Prerequisites
- Client, Connectors, and Gateway meeting the PostgreSQL requirements (see Privileged Access for PostgreSQL).
- Cloud SQL for PostgreSQL 11+ instance reachable by the Gateway, with `cloudsql.iam_authentication` set to `on`.
- Cloud SQL Admin API and IAM Service Account Credentials API enabled.
- A Google identity for the Gateway.
- Google Cloud account able to create and grant IAM roles.

## Step-by-Step
1. **Grant roles**
   - Gateway service account: `roles/iam.serviceAccountTokenCreator` (granted on the database service account) and `roles/cloudsql.viewer` (on the instance's project; a custom role with `cloudsql.instances.get` also works).
   - Database service account: `roles/cloudsql.instanceUser` (on the instance's project).
   ```
   gcloud iam service-accounts add-iam-policy-binding db-viewer@acme-prod.iam.gserviceaccount.com \
     --member=serviceAccount:gateway@acme-prod.iam.gserviceaccount.com \
     --role=roles/iam.serviceAccountTokenCreator
   gcloud projects add-iam-policy-binding acme-prod \
     --member=serviceAccount:gateway@acme-prod.iam.gserviceaccount.com \
     --role=roles/cloudsql.viewer
   gcloud projects add-iam-policy-binding acme-prod \
     --member=serviceAccount:db-viewer@acme-prod.iam.gserviceaccount.com \
     --role=roles/cloudsql.instanceUser
   ```
2. **Create the database user** (username is the email without `.gserviceaccount.com`):
   ```
   gcloud sql users create db-viewer@acme-prod.iam \
     --instance=orders-db \
     --type=cloud_iam_service_account
   ```
3. **Grant privileges** (quote the username):
   - PostgreSQL 14+: `GRANT pg_read_all_data TO "db-viewer@acme-prod.iam";`
   - PostgreSQL 11–13: grant `USAGE` on each schema, `SELECT` on tables and sequences, and `ALTER DEFAULT PRIVILEGES FOR ROLE <table owner> IN SCHEMA public GRANT SELECT ON TABLES TO "db-viewer@acme-prod.iam";`
4. **Add the Resource address and alias to the Gateway TLS certificate** (see Gateway TLS Management).
5. **Create the PostgreSQL Resource** via the Kubernetes Operator or Terraform.

## Configuration Values
- Resource address: instance IP or DNS name (e.g. `10.20.0.5`).
- Kubernetes Operator: `TwingateResource` with `type: PostgreSQL`, `gatewayRef.name`, `downstream.port`/`upstream.port` (5432), `postgresql.database`, and `postgresql.auths[].gcpIam` with `projectId`, `instanceId`, `impersonateServiceAccount`. Grant Group access with `TwingateResourceAccess` (`resourceRef`, `principalExternalRef` of type `group`).
- Terraform: `twingate_postgresql_resource` with `address`, `remote_network_id`, `gateway_id`, `database`, `auths = [{ gcp_iam = { project_id, instance_id, impersonate_service_account } }]`, and `access_group { group_id }`.

## Gotchas
- `pg_read_all_data` requires PostgreSQL 14+.
- The Gateway's gateway_id must refer to a Gateway with PostgreSQL enabled.
- Troubleshooting (check the Gateway's operational log):
  - `failed to get the database credential`: Gateway lacks Google credentials, lacks Token Creator on the database service account, or the IAM Service Account Credentials API is disabled.
  - `Cloud SQL IAM service account authentication failed`: check that the `cloudsql.iam_authentication` flag is on, the service account is a Cloud SQL IAM user, and it has Cloud SQL Instance User.

## Related Docs
- Privileged Access for PostgreSQL (https://www.twingate.com/docs/pam-postgresql)
- PostgreSQL requirements (https://www.twingate.com/docs/pam-postgresql#requirements)
- Gateway TLS Management (https://www.twingate.com/docs/gateway-tls)
- Cloud SQL IAM authentication (https://cloud.google.com/sql/docs/postgres/iam-authentication)
- Application Default Credentials (https://cloud.google.com/docs/authentication/application-default-credentials)
- Workload Identity Federation for GKE (https://cloud.google.com/kubernetes-engine/docs/how-to/workload-identity)
- Cloud SQL IAM users (https://cloud.google.com/sql/docs/postgres/add-manage-iam-users)