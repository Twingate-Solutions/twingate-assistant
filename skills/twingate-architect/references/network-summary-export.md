---
source: https://www.twingate.com/docs/network-summary-export
type: docs
fetched: 2026-12-06
source_version: 48986fb064b5437f62bc8e75643f871c43e3dbf05953cbfdadf2a165fd0482eb
trust: official
---

# Network Summary Export

## Summary
Twingate's Admin Console can export a summary of Remote Network activity as a gzip-compressed CSV. The report is generated in the background, and you download it from the Reports page once it is ready. Rows are aggregated per Resource, with connection counts, byte totals, and relay vs. P2P percentages.

## Key Information
- Export location: Admin Console > Settings > Reports > Network Events tab > Generate Network Events Report.
- Report Type must be set to **Summary**.
- You choose a date/time range and one or more Remote Networks. Remote Networks default to "all".
- The time range selector uses your local timezone, but timestamps in the export are in UTC.
- Filtering uses the connection's **end time**, regardless of when the connection began.
- Generation runs in the background. You can refresh the page or wait for an email notification.
- Output is gzip-compressed CSV.

## Prerequisites
- Access to the Twingate Admin Console (Settings > Reports).

## Step-by-Step
1. Go to **Settings > Reports**.
2. Open the **Network Events** tab.
3. Click **Generate Network Events Report**.
4. Set **Report Type** to **Summary**.
5. Select the date/time range and Remote Network(s).
6. Wait for the email notification, or refresh the page.
7. Return to the Reports page and download the file.
8. Decompress the gzip file, then rename it with a `.csv` extension.

## Configuration Values (Export Columns)
- `resource_id`, `resource_address`: ID and address of the Resource
- `remote_network`, `remote_network_id`: Associated Remote Network
- `total_connections`, `success_connections`, `failed_connections`
- `failed_connections_dns`: failures due to DNS issues
- `failed_connections_other`: failures from other causes
- `total_bytes`, `bytes_transferred`, `bytes_received`
- `protocol`: protocols used to connect to the Resource
- `percent_relay`: share of connections via a Twingate Relay
- `percent_p2p`: share of connections via peer-to-peer
- `top_10_address_accessed`: top 10 addresses accessed within the Resource

## Gotchas
- Timezone mismatch: the selector uses local time, but exported timestamps are UTC.
- Filtering uses connection end time, so long-running connections that started before the range may be included.
- Large exports may contain millions of lines, which can cause problems in spreadsheet editors.
- The file is not delivered with a `.csv` extension. You must rename it after decompression.
- Safari may show an empty file. Go to Safari > Preferences > General and uncheck "Open 'Safe' files after downloading".

## Related Docs
- Reports page (Admin Console, Settings)
- Network Events report (other report types are available in the same dialog)