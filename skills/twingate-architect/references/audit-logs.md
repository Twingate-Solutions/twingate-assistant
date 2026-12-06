---
source: https://www.twingate.com/docs/audit-logs
type: docs
fetched: 2026-12-06
source_version: 6086586222adfbd09248910c605a59b4f4b1bd0347fc958f0ffc666f5d476016
trust: official
---

# Audit Logs

## Summary
Twingate lets customers view and export audit log activity for their account, useful for troubleshooting and investigations. Logs capture create, delete, edit, and connect events across multiple categories. They can be exported manually as JSON or synced to AWS S3 (Business and Enterprise plans).

## Key Information
- Event types captured: create, delete, edit, connect.
- Categories covered:
  - Access
  - API Keys
  - Devices
  - Device Integrations
  - Device Security
  - Secure DNS (includes DNS-over-HTTPS and DNS filtering)
  - Network (includes Remote Networks, Connectors, and Resources)
  - Policies
  - Service Accounts
  - Users & Groups
  - Machine Keys
  - Data Exports
  - MFA Configurations
- Output format: JSON.
- Export options:
  - Manual export via the Admin Console (https://www.twingate.com/docs/admin-console-export)
  - Automatic sync to an AWS S3 bucket (https://www.twingate.com/docs/syncing-data-to-s3), available on Business and Enterprise plans only.

## Prerequisites
- Twingate account with Admin Console access.
- For S3 sync: Business or Enterprise plan and an AWS S3 bucket.

## Step-by-Step
Not covered on this page. See the linked export and S3 sync pages for procedures.

## Configuration Values
None listed on this page.

## Gotchas
- S3 syncing is plan-restricted (Business and Enterprise).
- Manual export is the option for plans without S3 sync access (the page does not state plan limits for manual export).
- Schema details (field definitions) are on a separate page, not here.

## Related Docs
- Admin Console export (https://www.twingate.com/docs/admin-console-export)
- Syncing data to S3 (https://www.twingate.com/docs/syncing-data-to-s3)
- Audit logs schema (https://www.twingate.com/docs/audit-logs-schema)