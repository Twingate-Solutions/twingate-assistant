---
source: https://help.twingate.com/articles/5745151855-dns-using-dnsfilter-alongside-twingate
type: help
fetched: 2026-12-14
source_version: f3a4e4aeab0c1496ee560096777bc67a61e5fb0534cce011f021a68b7c21b041
trust: official
---

# DNS: Using DNSFilter alongside Twingate

## Summary
Twingate and DNSFilter can run together. Network Deployment and Relay setups need no extra configuration. The DNSFilter Roaming Client needs DNS-over-TLS configured, because Twingate blocks the TCP/UDP test DNS requests the client makes at startup.

## Key Information
- **Network Deployment / DNSFilter Relay:** The devices use DNSFilter's public IPs, or your Relay servers' private IPs, as their DNS servers. Anything not defined as a Twingate Resource is forwarded to DNSFilter for resolution and filtered per your DNSFilter policy. No extra configuration is needed on either side.
- **Roaming Client:** This device-level agent acts as a DNS forwarder. At startup it sends "test" DNS requests over TCP and UDP. Twingate prevents these so that no DNS requests are handled without its involvement. The client reads the failures as a loss of connectivity, so the device can end up with limited or no internet access.
- **Fix:** Configure the Roaming Client to use DNS-over-TLS (`tcp-tls`). It is encrypted and not blocked by default when the Twingate Client is installed.

## Prerequisites
- A DNSFilter Roaming Client installed on Windows or macOS (only needed for the Roaming Client scenario).
- Admin rights to edit the registry (Windows) or use `sudo` (macOS).

## Step-by-Step

**Windows** (run after installing the roaming client):
- Retail version:
  `reg add "HKLM\Software\DNSFilter\Agent" /v UpstreamOrder /d "tcp-tls" /f`
- MSP/whitelabel edition:
  `reg add "HKLM\Software\DNSAgent\Agent" /v UpstreamOrder /d "tcp-tls" /f`

**macOS:**
1. Open `daemon.conf` for editing:
   `sudo nano /Library/Application\ Support/DNSFilter\ Agent/daemon.conf`
   (The page gives the same path for the retail and MSP/whitelabel editions.)
2. Add this line at the **top** of the file:
   `upstream_order = [ "tcp-tls"]`
3. Restart the client if the change doesn't take effect.

## Configuration Values
| Platform | Setting | Value |
|---|---|---|
| Windows (retail) | `HKLM\Software\DNSFilter\Agent` → `UpstreamOrder` | `tcp-tls` |
| Windows (MSP) | `HKLM\Software\DNSAgent\Agent` → `UpstreamOrder` | `tcp-tls` |
| macOS | `daemon.conf` → `upstream_order` | `[ "tcp-tls"]` |

## Gotchas
- Without the DNS-over-TLS change, the Roaming Client can leave the device with limited or no connectivity when Twingate is installed.
- On macOS, `upstream_order` must be at the top of `daemon.conf`.
- You may need to restart the Roaming Client for the change to apply.
- The macOS path shown for the MSP/whitelabel edition is identical to the retail path in the source. Verify it against DNSFilter's documentation if the file isn't found.

## Related Docs
- DNSFilter Network Deployment Guide (https://help.dnsfilter.com/hc/en-us/articles/1500008110461-Network-Deployment-Guide)
- DNSFilter DNS Relay Deployment Guide (https://help.dnsfilter.com/hc/en-us/articles/1500008110501-DNS-Relay-Deployment-Guide)
- DNSFilter Deployment Options, Roaming Client (https://help.dnsfilter.com/hc/en-us/articles/4516775372051-DNSFilter-Deployment-Options#heading-2)
- DNSFilter DNS-over-TLS (https://help.dnsfilter.com/hc/en-us/articles/1500008110762-dns-over-tls)
- DNSFilter (https://www.dnsfilter.com/)