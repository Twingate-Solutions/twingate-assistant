---
source: https://www.twingate.com/docs/exporting-network-traffic
type: docs
fetched: 2026-12-20
source_version: bccc2b1da117271290656c1443dfe3d8eecb9767b1cd0f2ced67587401b813b4
trust: official
---

# Network Traffic

## Summary
Twingate lets customers view and export network activity that flows through Connectors they have deployed. Traffic that goes directly from users to the Internet is not visible, because Twingate is not a traditional VPN. Events can be viewed in the Admin Console, exported as CSV, synced to cloud storage, or streamed as real-time Connector logs.

## Key Information
- Only traffic passing through deployed Connectors is captured.
- Four ways to view or export traffic:
  - **Admin Console view**: on an individual User or Resource page.
  - **Manual CSV export**: via the Admin Console. See Network events AC export (https://www.twingate.com/docs/network-events-ac-export).
  - **Cloud events sync**: JSON to an AWS S3 or Google Cloud Storage bucket (Business and Enterprise plans only). See Syncing network events (https://www.twingate.com/docs/cloud-events-sync).
  - **Real-time connection logging**: output directly by the Connector process. See Connector real-time logs (https://www.twingate.com/docs/connector-real-time-logs).
- Event details shown when clicking an event: Resource IP address, protocol, connection type, and duration.
- Filters are available by Resource, user, date, and other activity criteria.
- Event schemas are documented on the network events schema page (https://www.twingate.com/docs/detailed-network-event-schema).

## Prerequisites
- At least one deployed Connector (https://www.twingate.com/docs/connectors) carrying traffic.
- Business or Enterprise plan for S3/GCS sync.

## Step-by-Step (Admin Console viewing)
1. Open the User or Resource page in the Admin Console.
2. Review the recent network traffic listed.
3. Apply filters (Resource, user, date, etc.) to narrow results.
4. Click an event for detailed information.

## Configuration Values
None on this page. Configuration details are on the linked sync, export, and real-time logging pages.

## Gotchas
- **Client IP is not shown** currently; planned for a future update.
- **Access denied events do not appear.** Under zero trust, clients only know about Resources they can access, so a denial is indistinguishable from a nonexistent Resource.
- **Retention varies by plan (minimum):**
  - Starter: 24 hours
  - Teams: 7 days
  - Business: 30 days
  - Enterprise: 12 months
- Traffic not routed through Connectors will not appear in any export.

## Related Docs
- Connectors (https://www.twingate.com/docs/connectors)
- Network events AC export (https://www.twingate.com/docs/network-events-ac-export)
- Cloud events sync (https://www.twingate.com/docs/cloud-events-sync)
- Connector real-time logs (https://www.twingate.com/docs/connector-real-time-logs)
- Detailed network event schema (https://www.twingate.com/docs/detailed-network-event-schema)
- Pricing (https://www.twingate.com/pricing)