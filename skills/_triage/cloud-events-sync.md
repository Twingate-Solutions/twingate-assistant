---
source: https://www.twingate.com/docs/cloud-events-sync
type: docs
fetched: 2026-12-20
source_version: 7c6b434229f2e27e2f3c078bcb5a6c2fd0a8d9018a2686559e19180d9a4a67e2
trust: official
---

<!-- triage: unassigned -->

# Cloud Sync

## Summary
Cloud Sync sends Twingate audit logs, authentication events, DNS filtering logs, and network events to an AWS S3 or Google Cloud Storage bucket you own. From there you can process files with your own tools or forward them to a SIEM. Available on Business and Enterprise plans only.

## Key Information
- Destinations: AWS S3 (OIDC role recommended, or IAM user credentials) and GCS (Workload Identity Federation).
- One sync per Twingate network. To switch destination, disconnect the current sync and create a new one.
- First sync runs within 10 minutes of the next event of a selected type. After that, events can take up to 10 minutes to appear. No new events means no file is written.
- File format: `.json` extension, NDJSON (one event per line). Each line is an object with `event_type` and `event` fields.
- Event types (`event_type` values):
  - `audit_log`: admin actions
  - `authentication`: Client and Admin Console sign-ins
  - `dns_filtering`: DNS filtering events
  - `network_access`: ZTNA tunneling events
- Each event includes `version` and `time` (ISO 8601). Other fields vary by type (e.g., `actor`/`targets` for audit logs; `user`/`device`/`policy`/`location` for authentication; `connection`/`connector`/`remote_network`/`resource`/`relays` for network access).

## Prerequisites
- Business or Enterprise plan.
- An AWS S3 or GCS bucket you control, with access configured per the destination-specific guide.

## Setup Steps
1. In the Admin Console, go to **Settings > Reports**.
2. Click **New Sync**.
3. Under **Choose a destination**, select **AWS S3 Bucket** or **GCS Bucket**.
4. For AWS S3, select an access method, then click **Continue**.
5. Follow the destination guide: Syncing Data to AWS S3 (https://www.twingate.com/docs/syncing-data-to-s3) or Syncing Data to GCS (https://www.twingate.com/docs/syncing-data-to-gcs).
6. Click **Start Syncing**. Status shows **Waiting to sync**.

## Sync Status
- **Waiting to sync**: no file written since setup or last edit.
- **Last synced**: last sync succeeded, with timestamp.
- **Failed to sync**: open **Edit Sync** to see the error.

## Managing a Sync
- **Edit**: Settings > Reports > row menu > **Edit Sync**. You can change bucket name, credentials, and event types, then click **Confirm Changes**. Errors from a failed sync appear in a callout at the top of Sync Settings.
- **Disconnect**: row menu > **Disconnect Sync** > **Disconnect**. Twingate stops writing and removes the sync.

## Gotchas
- You cannot change the destination or access method of an existing sync; disconnect and recreate instead.
- Editing a sync resets status to **Waiting to sync** until the next file is written.
- Disconnecting does not delete files already in the bucket.
- Empty periods produce no files, so don't treat a missing file as a failure.

## Related Docs
- Syncing Data to AWS S3 (https://www.twingate.com/docs/syncing-data-to-s3)
- Syncing Data to GCS (https://www.twingate.com/docs/syncing-data-to-gcs)
- Audit Logs Schema (https://www.twingate.com/docs/audit-logs-schema)
- User Activity Report (https://www.twingate.com/docs/user-activity)
- DNS Filtering Logs Schema (https://www.twingate.com/docs/dns-filtering#syncing-dns-filtering-logs-to-cloud-storage)
- Network Events Schema (https://www.twingate.com/docs/detailed-network-event-schema)
- Pricing (https://www.twingate.com/pricing)