---
source: https://www.twingate.com/docs/user-activity
type: docs
fetched: 2026-12-20
source_version: 4482d42e085802453f2ddd13fa6cc96a0a875cdffa10aa77762fcf85aaf7bad1
trust: official
---

# User Activity

## Summary
Twingate's Admin Console provides reporting on authentication events and user activity. Admins can export authentication events (JSON) and Active/Inactive Users reports (CSV, delivered as GZIP), and can sync authentication events to AWS S3 or Google Cloud Storage via Cloud Sync.

## Key Information
- **Authentication events**: track successful and failed sign-ins to the Twingate Client and Resource Policies. They are useful for troubleshooting IdP errors, device posture mismatches, policy blocks, and for auditing MFA setup and reset.
- **Active Users Report**: recent access timestamps, connection types, failed attempts.
- **Inactive Users Report**: accounts with no Resource access in the last 90 days (no time range option).
- Exports run in the background, and an email is sent on completion. Most take minutes, very large ones can take hours.
- Time range selection uses local time zone. Export timestamps are in UTC.
- Cloud Sync: [Cloud Sync](https://www.twingate.com/docs/cloud-events-sync) sends authentication events to S3 or GCS buckets.

## Prerequisites
- Admin Console access with permission to view Settings > Reports.
- For Cloud Sync: an AWS S3 or Google Cloud Storage bucket.

## Step-by-Step: Export a Report
1. Go to **Settings > Reports**.
2. Select **User Activity**.
3. Click **Generate User Activity Report**.
4. Choose **Authentication Events** or **User Activity**.
5. For authentication events, select a time range.
6. For user activity, choose Active (select a time range) or Inactive (no range).
7. Wait for the email notification.
8. Return to the Reports page to download the completed report.
9. Optionally configure Cloud Sync.

## Viewing the Export
- Files are GZIP. Decompress, then rename with a `.csv` extension to open in a spreadsheet.
- Safari showing an empty file: go to Safari > Preferences > General and uncheck "Open 'Safe' files after downloading".

## Report Fields
**Active Users CSV columns**: `user_email`, `last_access_date`, `total_connections`, `success_connections`, `failed_connections`, `failed_connections_dns`, `failed_connections_other`, `total_bytes`, `bytes_transferred`, `bytes_received`, `percent_relay`, `percent_p2p`, `active_devices`, `num_of_client_ip`, `top_10_client_ips`.

**Authentication event JSON fields**:
- `version` (currently "1")
- `time` (UTC)
- `action.type`: `client_login`, `client_logout`, `admin_login`, `admin_logout`, `reauth`, `service_account_auth`
- `action.status`: `Success` or `Fail`
- `action.category` (failures): `General`, `Unknown`, `DeviceVerification`, `SecurityPolicy`, `FailedAuth`, `TierRestriction`
- `action.failureReason`
- `user.id`, `user.email`
- `serviceAccount.id`, `.name`, `.key`, `.keyId`
- `policy.id`, `policy.name`
- `device.id`, `.name`, `.serialNumber`
- `resource.id`, `.name`, `.address` (for `reauth` events)

## Gotchas
- Only events or users within the selected window are included.
- `active_devices` reflects the count at report generation time, not the selected period.
- Inactive report is fixed at 90 days.
- The CSV is delivered without a `.csv` extension, so you must rename it manually.
- `resource.*` fields apply to `reauth` events. `serviceAccount.*` fields apply to `service_account_auth` events.

## Related Docs
- [Cloud Sync](https://www.twingate.com/docs/cloud-events-sync)