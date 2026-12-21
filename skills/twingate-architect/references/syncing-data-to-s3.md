---
source: https://www.twingate.com/docs/syncing-data-to-s3
type: docs
fetched: 2026-12-20
source_version: cc692f946ac4b920a028e7a4a1318dceeeb8147b7e9870d1f86e5fd949a85f68
trust: official
---

# Syncing Data to AWS S3

## Summary
Cloud Sync writes Twingate event data (audit logs, authentication events, DNS filtering logs, network events) to an S3 bucket in your AWS account. Twingate authenticates to AWS using either an OIDC role (recommended, short-lived credentials) or static IAM user credentials. Available on Business and Enterprise plans only.

## Key Information
- Start in Admin Console: **Settings > Reports > New Sync > AWS S3 Bucket**, choose access method, **Continue**.
- **OIDC Role (recommended):** Twingate assumes an IAM role via OpenID Connect. No keys to store or rotate.
- **IAM User Credentials:** Static access key; you rotate it yourself. Use only if OIDC provider setup isn't possible.
- Required permission: `s3:PutObject` on `arn:aws:s3:::<BUCKET_NAME>/*`.
- SSE-KMS buckets need a second statement granting `kms:GenerateDataKey*` and `kms:Decrypt` on the KMS key ARN. If the key policy doesn't let account IAM policies grant access, add the Twingate role or user to the key policy.
- New syncs show "Waiting to sync" until the first file arrives.
- Switching between OIDC and IAM user requires disconnecting the sync and creating a new one.

## Prerequisites
- Business or Enterprise plan
- S3 bucket (existing or new)
- AWS admin with IAM permissions (create roles, policies, OIDC providers, users, access keys)
- At least one event type selected

## Step-by-Step (OIDC)
1. Enter bucket name (no `arn:aws:s3:::` prefix or `.s3.amazonaws.com` suffix) and select event types.
2. Create an IAM policy (JSON from Admin Console; use SSE-KMS variant if applicable).
3. Create IAM identity provider: type OpenID Connect, paste Provider URL and Audience from Admin Console.
4. Create IAM role: Web identity trusted entity, select the provider and audience, add condition `StringEquals` with the key from Admin Console and value `events_sync`, attach the policy, name it (e.g. `TwingateS3SyncRole`).
5. Paste the Role ARN into the Admin Console and click **Start Syncing**.

## Step-by-Step (IAM User)
1. Create IAM user, attach the `s3:PutObject` policy.
2. Create access key (secret shown only once).
3. Enter bucket name, Access Key ID, Secret Access Key, event types; click **Start Syncing**.

## Configuration Values
- OIDC Audience: your network slug (e.g. `acme` for `acme.twingate.com`)
- Condition value: `events_sync`
- Role ARN format: `arn:aws:iam::123456789012:role/TwingateS3SyncRole`
- Terraform: tested with v1.12.2 and AWS provider `~> 6.0.0`. OIDC example outputs `twingate_s3_sync_role_arn`; IAM user example outputs `access_key_id` and sensitive `secret_access_key` (retrieve with `terraform output -raw secret_access_key`). Variables: `tenant_slug`, `oidc_provider_url`, `bucket_name`.

## Gotchas
- **Opt-in regions** (e.g. `ap-southeast-3`, `ap-east-1`, `me-south-1`) need V2 session tokens. Set IAM **Account settings > STS Global endpoint** to "Valid in all AWS Regions" or OIDC sync fails.
- Including the ARN prefix in the bucket name causes failure.
- Editing an IAM user sync: leave Secret Access Key blank to keep the saved key.
- On failure, check the error callout in **Edit Sync > Sync Settings**, then verify bucket name, OIDC URL/audience/condition, Role ARN, active access key, and policy.

## Related Docs
- Cloud Sync (https://www.twingate.com/docs/cloud-events-sync)
- Audit logs (https://www.twingate.com/docs/audit-logs)
- Authentication events (https://www.twingate.com/docs/user-activity)
- DNS filtering (https://www.twingate.com/docs/dns-filtering)
- Exporting network traffic (https://www.twingate.com/docs/exporting-network-traffic)
- Terraform scripts repository (https://github.com/Twingate-Solutions/terraform-scripts)
- AWS S3 User Guide (https://docs.aws.amazon.com/AmazonS3/latest/userguide/create-bucket-overview.html)