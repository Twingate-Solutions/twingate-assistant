---
source: https://www.twingate.com/docs/network-events-ac-export
type: docs
fetched: 2026-12-06
source_version: 32a30bd8fc958652e76fa04358cd9c85eaf9901bbd0da06c144ad1eca3041987
trust: official
---

# Network Events Admin Console Export

## Summary
Twingate lets admins export Network Events as a GZIP-compressed CSV from the Admin Console's Reports page. The export runs in the background, and you download it once it's ready. Each event is a single line in the file.

## Key Information
- Export is done in the Admin Console under Settings > Reports > Network Events tab.
- Output is CSV (one event per line), compressed as GZIP.
- The time range filter uses your local timezone, but timestamps inside the export are in UTC.
- Time filtering is based on the **end time** of the connection, not when it began.
- Remote Networks default to all if none are selected.
- Most exports finish in seconds to minutes. Very large ones can take a few hours.
- An email notification is sent when the report is ready.

## Prerequisites
- Access to the Twingate Admin Console (Settings > Reports).

## Step-by-Step
1. Go to **Settings > Reports**.
2. Open the **Network Events** tab.
3. Click **Generate Network Events Report**.
4. Set **Report Type** to **Events**.
5. Select the date/time range and the Remote Network(s).
6. Wait for the background job. Refresh the page or wait for the email.
7. Return to the **Reports** page and download the report.

## Viewing the Export
1. Decompress the GZIP file with a common compression tool.
2. Rename the result by adding `.csv` to the filename so spreadsheet editors open it.

## Configuration Values
- Report Type: `Events`
- Date/time range (local timezone input, UTC output)
- Remote Network(s): defaults to all

## Gotchas
- Large time ranges or busy environments can produce millions of rows, which may cause problems in spreadsheet editors.
- Safari may show the file as empty. Fix: Safari > Preferences > General, then uncheck "Open 'safe' files after downloading" so the automatic unpack doesn't interfere.
- Because filtering uses connection end time, long-lived connections that began before your range may still appear.
- Local-timezone input vs. UTC output can cause confusion when matching events.

## Related Docs
- Detailed Network Event Schema (https://www.twingate.com/docs/detailed-network-event-schema): full schema for the exported fields.