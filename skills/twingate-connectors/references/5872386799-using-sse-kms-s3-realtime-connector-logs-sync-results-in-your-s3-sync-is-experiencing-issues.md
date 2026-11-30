---
source: https://help.twingate.com/articles/5872386799-using-sse-kms-s3-realtime-connector-logs-sync-results-in-your-s3-sync-is-experiencing-issues
type: help
fetched: 2026-11-29
source_version: bbfa2fd990d215caa12749da9d730f4a18242a7d0e411217a95a4ee50c6aa4d3
trust: official
---

# Using SSE-KMS with S3 Realtime Connector Logs: "Your S3 sync is experiencing issues"

## Summary
When Twingate real-time connection logs are sent to an S3 bucket encrypted with SSE-KMS, the sync can produce empty files and repeated "Your S3 sync is experiencing issues" alerts. The cause is missing KMS permissions on the IAM role or policy used for the sync. Granting `kms:GenerateDataKey` and `kms:Decrypt` on the key, or switching to SSE-S3, resolves it.

## Key Information
- **Applies to:** the AWS S3 real-time connection logs connector, and Terraform-based configurations.
- **Symptoms:** empty log files in the bucket and repeated "Your S3 sync is experiencing issues" notifications.
- **Cause:** per AWS documentation, SSE-KMS requires specific KMS permissions:
  - `PutObject` with a KMS-encrypted object needs `kms:GenerateDataKey`.
  - Downloading a KMS-encrypted object needs `kms:Decrypt`.
  - Multipart uploads need both `kms:GenerateDataKey` and `kms:Decrypt`.
- Multipart upload is why both permissions are needed for the sync.

## Prerequisites
- An S3 bucket configured with SSE-KMS.
- Access to modify the IAM policy or role used by the Twingate S3 connector.
- The ARN of the KMS key used by the bucket.

## Step-by-Step (Workaround)
Choose one:
1. **Switch to SSE-S3** for the bucket's default encryption, or
2. **Keep SSE-KMS** and grant the permissions on the key in the IAM policy used by the connector.

Terraform example from the source:
```hcl
# apply kms:GenerateDataKey and kms:Decrypt
statement {
  actions = [
    "kms:GenerateDataKey",
    "kms:Decrypt"
  ]
  resources = [
    aws_kms_key_this.arn
  ]
}
```
Replace the `resources` value with the ARN of your KMS key (the source example uses `aws_kms_key_this.arn` as a placeholder reference).

## Configuration Values
- IAM actions: `kms:GenerateDataKey`, `kms:Decrypt`
- Resource: the KMS key ARN
- Encryption modes: SSE-KMS (needs the permissions above) or SSE-S3 (no extra KMS permissions)

## Gotchas
- The failure is not obvious: files are created but empty, and the only signal is the repeated sync-issue notification.
- Granting only `kms:GenerateDataKey` is insufficient because multipart uploads also require `kms:Decrypt`.
- The permissions must be on the KMS key resource, not only on the S3 bucket.

## Related Docs
- AWS: Using server-side encryption with AWS KMS keys (SSE-KMS) (https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html#:~:text=To%20perform%20a%20multipart%20upload%20to%20encrypt%20an%20object%20with%20an%20AWS%20KMS%20key%2C%20you%20must%20have%20the%20kms%3AGenerateDataKey%20and%20kms%3ADecrypt%20permissions%20for%20the%20key)
- AWS: Multipart upload permissions (https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html#mpuAndPermissions)