---
source: https://www.twingate.com/docs/syncing-data-to-gcs
type: docs
fetched: 2026-12-20
source_version: 99f5d761a36abe58e546895a29b4dc2bd74089faaf8ed8ebf9e98fd6416dca91
trust: official
---

<!-- triage: unassigned -->

# Syncing Data to GCS

## Summary
Cloud Sync can write Twingate event data (audit logs, authentication events, DNS filtering logs, network events) to a Google Cloud Storage bucket in your project. Twingate authenticates to Google Cloud using Workload Identity Federation (WIF), so no service account keys are created or stored. Available on Business and Enterprise plans only.

## Key Information
- Start in Admin Console: **Settings > Reports > New Sync > GCS Bucket > Continue**.
- Each Admin Console step displays the values to enter in Google Cloud, so keep both consoles open.
- The IAM role **Storage Object Creator** lets Twingate create objects but not read, overwrite, or delete them.
- The sync shows **Waiting to sync** until the first file arrives.

## Prerequisites
- Business or Enterprise Twingate plan.
- A GCS bucket with **Uniform** access control (check existing buckets too).
- Access to the Google Cloud console (IAM & Admin, bucket permissions).

## Step-by-Step
1. **Set up bucket:** Enter the bucket name only (the `.storage.googleapis.com` suffix is prefilled). Select at least one event type. Continue.
2. **Create Workload Identity Pool and Provider** (Google Cloud: IAM & Admin > Workload Identity Federation):
   - 2a: Create pool using the Admin Console's Name and Pool ID (or your own).
   - 2b: Add an **OpenID Connect (OIDC)** provider. Use the Admin Console's Provider Name/ID (or your own), set Issuer (URL) to the Admin Console value, choose Allowed audiences, and set Audience 1 to the Admin Console value.
   - 2c: Attribute mapping: `google.subject` = `assertion.sub`. Attribute condition (CEL): `assertion.sub == 'events_sync'`. Save.
3. **Grant pool access to the bucket:**
   - 3a: Copy the pool's IAM principal (starts with `principal://iam.googleapis.com/projects/`) into **Pool IAM Principal** in the Admin Console.
   - 3b: In bucket details > Permissions > Grant access, paste the Admin Console's **Bucket Principal** into New principals, assign **Storage Object Creator**, Save.
4. **Review and start:** Verify Bucket Name, Project Number, Pool ID. Enter Provider ID if you chose a custom one. Verify event types. Click **Start Syncing**.

## Configuration Values
- Bucket Name, Event Types to Sync
- Pool Name / Pool ID, Provider Name / Provider ID
- Issuer URL, Allowed audience (from Admin Console)
- Attribute mapping: `google.subject` → `assertion.sub`
- Attribute condition: `assertion.sub == 'events_sync'`
- Role: Storage Object Creator
- Pool IAM Principal, Bucket Principal

## Editing a Sync
Settings > Reports > row menu > **Edit Sync**. You can change Bucket Name, Pool IAM Principal, Provider ID, and Event Types. Click **Confirm Changes**. If moving to a new bucket, grant the Bucket Principal Storage Object Creator on the new bucket.

## Gotchas
- If you choose a custom provider ID, you must enter it in Step 4.
- Bucket must use Uniform access control.
- Enter only the bucket name, not the full domain.

## Troubleshooting (sync fails after setup)
Check the error callout in Edit Sync > Sync Settings, then verify:
- Bucket name is correct and uses Uniform access.
- Issuer URL and audience match the Admin Console.
- Attribute mapping and condition are exactly as above.
- Provider ID matches Google Cloud.
- Bucket Principal ends in `/subject/events_sync` and has Storage Object Creator on the bucket.

## Related Docs
- Cloud Sync (https://www.twingate.com/docs/cloud-events-sync), including "When data arrives" (https://www.twingate.com/docs/cloud-events-sync#when-data-arrives)
- Audit logs (https://www.twingate.com/docs/audit-logs)
- Authentication events (https://www.twingate.com/docs/user-activity)
- DNS filtering (https://www.twingate.com/docs/dns-filtering)
- Network events (https://www.twingate.com/docs/exporting-network-traffic)
- GCS guide to creating buckets (https://cloud.google.com/storage/docs/creating-buckets)
- Twingate pricing (https://www.twingate.com/pricing)