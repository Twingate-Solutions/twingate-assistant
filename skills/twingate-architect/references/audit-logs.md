---
source: https://www.twingate.com/docs/audit-logs
type: docs
fetched: 2026-12-20
source_version: 057280150f05a8d17a6237257f946275366422c010ebef47606c049701f12154
trust: official
---

# Audit Logs

## Summary
Twingate lets customers view and export audit log activity for their account, useful for troubleshooting and investigations. Logs capture create, delete, edit, and connect events across many account categories. Reports are in JSON and can be exported manually or synced automatically to cloud storage.

## Key Information
- Event types captured: create, delete, edit, connect.
- Categories covered:
  - Access
  - API Keys
  - Devices
  - Device Integrations
  - Device Security
  - Secure DNS (includes DNS-over-HTTPS and DNS filtering)
  - Network (Remote Networks, Connectors, Resources)
  - Policies
  - Service Accounts
  - Users & Groups
  - Machine Keys
  - Data Exports
  - MFA Configurations
- Output format: JSON.
- Export options:
  - Manual export via the Admin Console (https://www.twingate.com/docs/admin-console-export)
  - Automatic sync to an AWS S3 or Google Cloud Storage bucket via Cloud Sync (https://www.twingate.com/docs/cloud-events-sync)
- Cloud Sync requires a Business or Enterprise plan.
- JSON schema details are on the audit logs schema page (https://www.twingate.com/docs/audit-logs-schema).

## Prerequisites
- Twingate account with Admin Console access.
- For Cloud Sync: Business or Enterprise plan, plus an AWS S3 or Google Cloud Storage bucket.

## Step-by-Step
The page does not give detailed steps. In outline:
1. Manual: follow the Admin Console export doc.
2. Automated: configure Cloud Sync to an S3 or GCS bucket per the Cloud Sync doc.
3. Consult the schema page to parse the JSON.

## Configuration Values
None specified on this page (no env vars, CLI flags, or API parameters).

## Gotchas
- Cloud Sync is limited to Business and Enterprise plans.
- Cloud Sync supports only AWS S3 and Google Cloud Storage as destinations, per this page.
- The page doesn't cover retention periods or setup details; check the linked pages.

## Related Docs
- Admin Console export (https://www.twingate.com/docs/admin-console-export)
- Cloud Sync / cloud events sync (https://www.twingate.com/docs/cloud-events-sync)
- Audit logs schema (https://www.twingate.com/docs/audit-logs-schema)