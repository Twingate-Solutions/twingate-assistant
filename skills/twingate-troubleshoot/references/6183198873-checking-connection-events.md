---
source: https://help.twingate.com/articles/6183198873-checking-connection-events
type: help
fetched: 2026-11-29
source_version: f273f6875950ae666463e140479b53e4eca9b15792a1839cac269c152e52dc10
trust: official
---

# Checking Connection Events

## Summary
Twingate logs every connection attempt that reaches a Connector, and the Admin Console shows these as per-Resource activity reports. This page explains how to use those events to troubleshoot an end user who cannot reach a Resource they should have access to. The approach is to isolate a single Connector, reproduce the failure, and interpret the logged events.

## Key Information
- All end-user connections transit a Connector, and every attempt that reaches a Connector is logged.
- Traffic activity reports are covered in the Twingate docs on exporting network traffic (https://www.twingate.com/docs/exporting-network-traffic/).
- DNS resolution of hostnames/FQDNs is performed by the Connector, not the Client.
- Each event record shows a **Show details** button on hover.

## Prerequisites
- Admin Console access.
- Ability to stop Connectors in the affected Remote Network.
- Access (e.g., SSH) to the Connector host for DNS checks.
- Access to the end user's device to reproduce the failure.

## Step-by-Step
1. Identify the Remote Network the problematic Resource belongs to.
2. Shut down all Connectors in that Remote Network except one.
3. Attempt to connect to the Resource from the end user's device.
4. In the Admin Console, go to **Network**, select the Resource, and open **Activity**.
5. Hover over records and click **Show details** to inspect them.
6. Interpret results using the table below.

| Observation | Likely cause | Action |
|---|---|---|
| No events for the Resource | Client can't intercept traffic, or traffic can't leave the Twingate network interface on the device | Check connectivity from the Client side |
| Events with DNS lookup errors | Connector can't resolve the hostname/FQDN | SSH to the Connector host and test with `dig` or `nslookup`; fix the Connector's DNS resolution |
| Successful events, no errors | Problem between Connector and the target Resource | Check firewalls between Connector and the app/service; check FQDN resolution and DNS misconfigurations |

## Configuration Values
None. Diagnostic tools: `dig`, `nslookup` (choose based on the Connector's OS).

## Gotchas
- Only attempts that reach a Connector are logged. A lack of events points to a Client-side or device network issue.
- Keep only one Connector running while troubleshooting. Connectors in the same Remote Network may be configured differently, which can mask or confuse DNS issues.
- Every Connector in a Remote Network must be able to resolve all Resources attached to that network.
- Remember to restart the other Connectors after troubleshooting (implied by the shutdown step).

## Related Docs
- Exporting network traffic (https://www.twingate.com/docs/exporting-network-traffic/)
- Troubleshooting guide (https://help.twingate.com/hc/en-us/articles/9370365449757)