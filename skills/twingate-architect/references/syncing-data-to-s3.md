---
source: https://www.twingate.com/docs/syncing-data-to-s3
type: docs
fetched: 2026-12-06
source_version: 00a7d7859b1d666d19254060148cd5a15e9306bb3a5265ab26ac664771de39bb
trust: official
---

# Syncing Data to AWS S3

## Summary
Twingate can push audit logs, network events, and DNS filtering logs (plus data loss prevention events) to an AWS S3 bucket as JSON every ~5 minutes. Authentication is either an OIDC IAM role (recommended) or static IAM user credentials. Setup is done in the Admin Console or via Terraform. Available on Business and Enterprise plans only.

## Key Information
- Event types written as separate objects in one JSON file per interval (filename like `2025-07-25T18:20:00+00:00.json`): `network_access`, `dns_filtering`, `audit_log`, `data_loss_prevention`.
- Sync occurs about every 5 minutes. Events can take up to 10 minutes to appear. If there are no events, no file is written.
- OIDC role: short-lived credentials, no long-lived keys, and recommended for production. IAM user: static keys, manual rotation, not recommended for production or regulated environments.
- Schemas are documented on the Network Events Schema, DNS Filtering Logs Schema, and Audit Logs Schema pages.

## Prerequisites
- Business or Enterprise plan.
- An S3 bucket (see the AWS S3 User Guide: https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-bucket.html).
- AWS admin permissions to create IAM roles, OIDC providers, policies, users, and access keys.
- For OIDC: a trusted OIDC identity provider set up in AWS.

## Step-by-Step
1. **Create or identify the S3 bucket.**
2. **Grant permissions.** Policy needs `s3:PutObject` on `arn:aws:s3:::<S3BucketName>/*`. With SSE-KMS, add `kms:GenerateDataKey*` and `kms:Decrypt`.
3. **OIDC option:**
   - In the Admin Console, go to Settings → Reports → Sync to S3 Bucket → OIDC Role, and copy the IAM Identity Provider URL.
   - In AWS, go to IAM → Identity Providers → Add provider → OpenID Connect. Use the copied URL as the Provider URL and your network slug as the Audience.
   - Create the IAM policy.
   - Create a role with trusted entity "Web identity", using that provider and audience. Add the condition `<your-network>.twingate.com/oidc:sub` StringEquals `events_sync`. Attach the policy and name the role (e.g., `TwingateS3SyncRole`).
4. **IAM user option:** Create a user, attach a policy allowing `s3:PutObject`, generate an access key and secret, and optionally add a bucket policy restricting writes to that user's ARN.
5. **Configure in Twingate:** Settings → Reports → Sync to S3 Bucket. Choose the auth method and enter the details. Syncing should begin within 10 minutes.

## Configuration Values
- OIDC: bucket name and IAM Role ARN.
- IAM user: bucket name, Access Key, and Secret Access Key.
- OIDC Provider URL: `https://<network-slug>.twingate.com/oidc`
- OIDC audience (`aud`): network slug. Subject (`sub`): `events_sync`.
- Terraform example tested with Terraform v1.12.2 and AWS provider `~> 6.0.0`. Variables: `tenant_slug`, `bucket_name`. The OIDC example outputs `twingate_s3_sync_role_arn`. The IAM user example outputs `access_key_id`, `secret_access_key` (sensitive), and `bucket_name`.

## Gotchas
- Do **not** include the `arn:aws:s3:::` prefix when entering the bucket name in Twingate.
- AWS opt-in regions (e.g., ap-southeast-3, ap-east-1, me-south-1) require V2 STS session tokens. The default is V1, which makes OIDC sync fail. Fix: IAM console → Account Settings → STS Global endpoint → set Session Tokens to V2 (all regions), then retry.
- An immediate failure usually means a wrong bucket name, wrong keys, or a missing `s3:PutObject` policy.
- The AWS admin performing setup needs IAM permissions such as `iam:CreateRole`, `iam:CreateOpenIDConnectProvider`, `iam:CreatePolicy`, `iam:CreateUser`, `iam:CreateAccessKey`, and related attach, delete, and update actions.
- Check sync status in Settings → Reports (upper right).

## Related Docs
- Audit Logs (https://www.twingate.com/docs/audit-logs)
- Exporting Network Traffic (https://www.twingate.com/docs/exporting-network-traffic)
- DNS Filtering (https://www.twingate.com/docs/dns-filtering)
- Network Events Schema (https://www.twingate.com/docs/detailed-network-event-schema)
- Audit Logs Schema (https://www.twingate.com/docs/audit-logs-schema)
- Terraform Examples (https://github.com/Twingate-Solutions/terraform-scripts)