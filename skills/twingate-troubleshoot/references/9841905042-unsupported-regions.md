---
source: https://help.twingate.com/articles/9841905042-unsupported-regions
type: help
fetched: 2026-11-29
source_version: 2c7f3fd193d9acb87ed81d190d45d8b8011cfc6d7be6672e539a165a89b2e1e2
trust: official
---

# Unsupported Regions

## Summary
Twingate does not explicitly block any country or region, but some countries filter traffic Twingate depends on, and Google Cloud Platform (Twingate's upstream provider) blocks certain regions. Connectivity to the Controller or Relays may fail even when `*.twingate.com` loads in a browser. Applies to Client, Connector, Controller, and Relays.

## Key Information
- Blocking can occur at the DNS, IP, or port level.
- Browser access to `.twingate.com` working does not guarantee Controller or Relay services are reachable.
- GCP's region/country restrictions are documented by Google: [block some regions or countries](https://support.google.com/a/answer/2891389).
- The list below is not exhaustive. Other areas may also restrict traffic.

### Regions known to block Twingate connectivity or be blocked via GCP
- **China**: The Great Firewall has been observed to interfere with Connector and Relay connectivity, causing instability or a complete loss of connection. The most common symptom is the Connector losing connectivity to Relays.
- **Crimea, Donetsk & Luhansk** (regions of Ukraine)
- **Cuba**
- **Iran**
- **North Korea**
- **Syria**

## Prerequisites
None. This is a reference page.

## Configuration Values
None.

## Gotchas
- A successful browser load of the Twingate domain can be misleading when diagnosing connectivity.
- Security, legal, and geopolitical restrictions are outside Twingate's control.
- Twingate offers no workarounds for these cases.

## Recommendation
- Deploy Connectors outside regions affected by regional filtering whenever possible.

## Related Docs
No related pages are linked in the source.