---
source: https://help.twingate.com/articles/1198271128-allowlist-for-outbound-connections-to-twingate-infrastructure
type: help
fetched: 2026-12-06
source_version: cfa7dc42a80df31224865ec148ac475751f5d2cffc31dec41c0a174f652a9f75
trust: official
---

# Allowlist for outbound connections to Twingate infrastructure

## Summary
Twingate Clients and Connectors need outbound-only connectivity to Twingate Controller and Relay infrastructure. This page lists the required ports, the Twingate-owned IP block (Enterprise only), and the FQDNs to allowlist when a firewall restricts egress. Applies to: Client and Connector.

## Key Information
- Simplest option: allowlist `*.twingate.com`. This also covers the tenant regional URL.
- If wildcards aren't possible, allowlist explicit FQDNs (the list may change at any time).
- Relay connections go to ephemeral IPs within Google Cloud's IP ranges for Relay Cluster Locations. Google publishes its ranges at https://www.gstatic.com/ipranges/cloud.json.
- Twingate-owned IP block: `167.254.176.0/21`. Static IP ranges are for Enterprise customers only; contact your Twingate representative.
- Allowlisting the IP block alone is not sufficient. Use FQDNs only, or IPs plus FQDNs.

## Prerequisites
- Control over egress firewall rules.
- Your network name (tenant subdomain) and your tenant's region (visible in the admin console URL).

## Configuration Values
**Ports (all outbound-initiated):**
- TCP `*:443`: basic communication with the Controller and Relays.
- TCP `*:[30000-31000]`: Relay connections when peer-to-peer is unavailable.
- UDP `*:*`: peer-to-peer connectivity for best performance.

**Core FQDNs:**
- `<network>.twingate.com` (your network name)
- `[your-network-name].[region].twingate.com` (regional URL, e.g. `us1` or `us2`; more regions planned)
- admin, analytics, api, binaries, dns, docs, get, help, oauth, saml, sst, sst-preview-server, stape, support, url6332 (all under `.twingate.com`), plus `twingate.com`, `relays.twingate.com`, `relays-prm.twingate.com`
- Third-party: `h2.pubnubapi.com`, `pubsub.pubnub.com`, `ps.pndsn.com`

**Relay FQDNs, GCP:**
- `relays443.twingate.com`, `relays443-prm.twingate.com`
- `stun.<gcp-zone>.twingate.com` and `stun-alt.<gcp-zone>.twingate.com` for each zone, including africa-south1-a, asia-east1-a, asia-east2-a, asia-northeast1-a, asia-south1-a, asia-southeast1-a, australia-southeast1-a, europe-north1-a, europe-west2-a, europe-west3-a, europe-west4-a, europe-west6-b, me-west1-a, northamerica-northeast2-a, southamerica-east1-a, us-central1-a, us-east1-d, us-east4-a, us-east4-b, us-east5-a, us-west1-a, us-west2-a.

**Relay FQDNs, Digital Ocean:**
- `relays-do.twingate.com`, `relays-prm-do.twingate.com`
- `stun.<region>.twingate.com` and `stun-alt.<region>.twingate.com` for ams3, atl1, blr1, fra1, lon1, nyc1, nyc2, ric1, sfo2, sgp1, syd1, tor1.

## Gotchas
- IPs alone will not work; FQDNs are required.
- With explicit FQDNs, you must add your tenant's regional URL yourself.
- Relay IPs are ephemeral within Google Cloud ranges, so IP-only rules for relays are impractical.
- The FQDN list can change without notice.
- Blocking UDP degrades performance, since traffic falls back to Relays over TCP 30000-31000.

## Related Docs
- Endpoint Requirements - Firewall Rules (https://www.twingate.com/docs/endpoint-requirements#firewall-rules)
- Understanding Relays, Relay Cluster Locations (https://www.twingate.com/docs/understanding-relays#relay-cluster-locations)
- Google Cloud IP ranges (https://www.gstatic.com/ipranges/cloud.json)