---
source: https://www.twingate.com/docs/user-activity
type: docs
fetched: 2026-12-06
source_version: cf7920dd74b5d438c2cdf94652d7ced36c4be0385681aef318b7dc4fd6dfc19a
trust: official
---

# User Activity

## Summary
Twingate's Admin Console provides reporting on authentication events and user activity. Admins can export authentication events as JSON (or sync them to an S3 bucket) and export Active/Inactive Users reports as CSV. These help troubleshoot connection failures (IdP errors, device posture mismatches, policy blocks), audit MFA setup/reset, and track adoption.

## Key Information
- **Authentication Events**: log successful and failed sign-ins to the Twingate Client and Resource Policies, plus MFA setup/reset actions. Exported as JSON.
- **Active Users Report**: recent access timestamps, connection types, failed attempts. Requires a time range.
- **Inactive Users Report**: accounts with no Resource access in the last 90 days. Takes no time range.
- Time range selection uses your local time zone; exported timestamps are in UTC.
- Exports run in the background, and you get an email when ready. Most take minutes; very large ones can take hours.
- Exports are GZIP-compressed.

## Prerequisites
- Access to the Admin Console (Settings > Reports).
- For automatic delivery of authentication events: an Amazon S3 bucket for the sync.

## Step-by-Step: Export a Report
1. Go to **Settings > Reports**.
2. Select **User Activity**.
3. Click **Generate User Activity Report**.
4. Choose **Authentication Events** or **User Activity**.
5. For Authentication Events, select a time range.
6. For User Activity, choose Active (select a time range) or Inactive (no range).
7. Wait for the email notification.
8. Return to the Reports page and download the completed report.
9. Optionally set up the Amazon S3 sync for authentication events.

## Report Reference
**Active Users columns**: `user_email`, `last_access_date`, `total_connections`, `success_connections`, `failed_connections`, `failed_connections_dns`, `failed_connections_other`, `total_bytes`, `bytes_transferred`, `bytes_received`, `percent_relay`, `percent_p2p`, `active_devices` (as of report generation time), `num_of_client_ip`, `top_10_client_ips`.

**Authentication event JSON** (top-level `version`, `time`, `action`):
- Admin Console sign-in: `action.type` (e.g. `admin_login`), `action.user.id/email`, `action.policy.id/name`.
- Resource authentication: the same fields plus `action.device.id/name` and `action.resource.id/name` (example type: `reauth`).

## Gotchas
- Decompress the GZIP file, then rename it with a `.csv` extension to open it in a spreadsheet editor.
- Safari may show an empty file: go to Safari > Preferences > General and uncheck "Open 'Safe' files after downloading".
- The local-time range selection vs. UTC export timestamps can cause apparent offsets.
- Inactive Users is fixed at a 90-day window.
- Only authentication events within the chosen window are included.

## Related Docs
- Amazon S3 sync for authentication events (no URL in source)
- Reports page in Admin Console Settings