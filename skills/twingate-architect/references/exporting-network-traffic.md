---
source: https://www.twingate.com/docs/exporting-network-traffic
type: docs
fetched: 2026-12-06
source_version: df147b0291629bf39950bd88fa4e33dd970c9f4dbc9fc4f4dd6c596f9aa76dec
trust: official
---

# Network Traffic

## Summary
Twingate lets you view and export network activity for traffic that flows through Connectors you have deployed. It is useful for troubleshooting and investigations. Traffic that goes directly to the Internet is not visible, because Twingate is not a traditional VPN.

## Key Information
- Only Connector-routed traffic is captured.
- Four ways to view or export traffic:
  - **Admin Console view**: on an individual User or Resource page, showing recent traffic.
  - **Manual CSV export** via the Admin Console: see Exporting network events (https://www.twingate.com/docs/network-events-ac-export).
  - **Sync to AWS S3** in JSON format (Business and Enterprise plans only): see Syncing network events (https://www.twingate.com/docs/syncing-data-to-s3).
  - **Real-time connection logging**, output directly by the Connector process: see Connector real-time logs (https://www.twingate.com/docs/connector-real-time-logs).
- Event details (click into an event): Resource IP address, protocol, connection type, duration.
- Filters: Resource, user, date, and other activity criteria.
- Event schemas: see network events schema (https://www.twingate.com/docs/detailed-network-event-schema).

## Prerequisites
- Deployed Connectors (https://www.twingate.com/docs/connectors) on your network.
- Business or Enterprise plan for S3 sync.

## Step-by-Step (viewing in the Admin Console)
1. Open the User page or Resource page in the Admin Console.
2. Review the recent network traffic shown.
3. Apply filters (Resource, user, date, etc.) to narrow results.
4. Click an event for full details.

## Configuration Values
None are specified on this page. Setup details for S3 sync, CSV export, and real-time logs are on their respective pages.

## Gotchas
- The client IP is not currently shown (planned for a future update).
- Access-denied events do not appear. Under Twingate's zero trust model, a denied Resource can't be distinguished from a nonexistent one, because clients only know about Resources they are permitted to access.
- Traffic not passing through Connectors is not logged.
- Minimum retention depends on plan:
  - Starter: 24 hours
  - Teams: 7 days
  - Business: 30 days
  - Enterprise: 12 months
- For long-term retention, export the data (CSV or S3 sync) before it ages out.

## Related Docs
- Connectors (https://www.twingate.com/docs/connectors)
- Exporting network events (https://www.twingate.com/docs/network-events-ac-export)
- Syncing network events to S3 (https://www.twingate.com/docs/syncing-data-to-s3)
- Connector real-time logs (https://www.twingate.com/docs/connector-real-time-logs)
- Network event schema (https://www.twingate.com/docs/detailed-network-event-schema)
- Pricing (https://www.twingate.com/pricing)