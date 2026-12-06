---
source: https://www.twingate.com/docs/admin-console-export
type: docs
fetched: 2026-12-06
source_version: 4007971d7a21b8405f9cb64fa1924c1238ab13dfdcf781ba11e3397ce1d54d86
trust: official
---

# Admin Console Export

## Summary
Twingate lets admins export Audit Logs reports from the Admin Console. Exports run in the background, produce GZIP-compressed JSON, and are downloaded from the Reports page when ready.

## Key Information
- Export is generated from **Settings > Reports**.
- Time range selection is displayed in your local timezone, but timestamps in the export are in **UTC**.
- Exports run in the background. An email is sent when the report is ready.
- Most exports finish in a few minutes. Very large ones can take a few hours.
- Output format: **GZIP**-compressed **JSON**. Each admin action is a single line (JSON Lines style).
- Each line records:
  - When the event happened
  - The actor of the event
  - What action happened
  - The final state (including the before state, if applicable)

## Prerequisites
- Access to the Twingate Admin Console with permission to view Settings > Reports (specific role requirements are not stated in the source).

## Step-by-Step
1. Go to **Settings > Reports**.
2. Click **Generate Audit Logs Report**.
3. Select the time range and category to export.
4. Wait for the email notification that the export is ready.
5. Return to the Reports page and download the completed report.
6. Decompress the GZIP file with a standard compression tool.

## Configuration Values
- No env vars, CLI flags, or API parameters are documented on this page.
- UI inputs: time range, category.

## Gotchas
- Time range in the UI is local time, but exported timestamps are UTC. Account for the offset when correlating events.
- **Safari**: the downloaded file may appear empty because of automatic unpacking. Fix: Safari > Preferences > General, and uncheck **"Open 'Safe' files after downloading"**.
- Large exports can take hours, so don't expect immediate availability.
- Since each event is one line, process the file line by line rather than as a single JSON document.

## Related Docs
- Audit Logs Schema (https://www.twingate.com/docs/audit-logs-schema): detailed JSON schema for exported events.