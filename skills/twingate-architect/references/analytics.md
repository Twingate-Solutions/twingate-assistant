---
source: https://www.twingate.com/docs/analytics
type: docs
fetched: 2026-12-06
source_version: 8fea4fc1c0e891ac40e3b5ca9534ed230207708a885206c68090329189a45346
trust: official
---

# Analytics

## Summary
Twingate provides reports covering network-level and user activity in your account. Three areas are covered: network traffic logs, admin audit logs, and user activity (usage) reports. Each can be viewed or exported from the Admin Console, and traffic logs can also be streamed in real time from Connectors.

## Key Information
- **Network traffic logs**: Twingate logs all network connections made between Clients and Connectors.
  - Displayed in the Admin Console on individual User and Resource detail pages.
  - Output in real time via an advanced Connector configuration option.
  - Exportable as CSV from the Admin Console.
- **Audit logs**: Most actions taken by Admins in the Admin Console are logged. They are exportable for the lifetime of the account.
- **Usage reporting**: A user activity report shows the time of last access for every user. It is exportable from the Admin Console.

## Prerequisites
- Admin Console access (the source implies this for viewing and exporting reports; no specific role is stated).
- For real-time logs: ability to modify Connector configuration.

## Step-by-Step
Not applicable. This page is an overview. Detailed procedures are on the linked pages.

## Configuration Values
None listed on this page. Real-time log settings are on the Connector real-time logs page.

## Gotchas
- Real-time traffic logging is an advanced Connector configuration and is not enabled by default (per the "advanced" description).
- Traffic log export is CSV format.
- The page does not specify the retention period for network traffic logs. Check the linked pages for limits.

## Related Docs
- Connector real-time logs (https://www.twingate.com/docs/connector-real-time-logs)
- Exporting network traffic (https://www.twingate.com/docs/exporting-network-traffic)
- Admins (https://www.twingate.com/docs/admins)
- Audit Logs (https://www.twingate.com/docs/audit-logs)
- User activity reports (https://www.twingate.com/docs/user-activity)