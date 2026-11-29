---
source: https://help.twingate.com/articles/5745151855-dns-using-dnsfilter-alongside-twingate
type: help
fetched: 2026-11-29
source_version: c5395ee3150565f927fb683a68a69faf79ad7d751c9e83d5e89bdc3ae90e609f
trust: official
---

# DNS: Using DNSFilter alongside Twingate

## Summary
Twingate and DNSFilter can run together. Network Deployment and DNSFilter Relay setups need no extra configuration. The DNSFilter Roaming Client needs a change to use DNS-over-TLS, because Twingate blocks the client's startup test DNS requests over TCP and UDP.

## Key Information
- **Network Deployment / Relay:** Devices use DNSFilter's public IPs or your Relay servers' private IPs as their DNS servers. Anything that is not a Twingate Resource is forwarded to DNSFilter for resolution and filtered per your DNSFilter policy. No configuration is needed on either side.
- **Roaming Client:** This device-level agent forwards DNS requests to DNSFilter. At startup it sends test DNS requests over TCP and UDP. Twingate prevents these so that no DNS requests are handled without Twingate's involvement.
- **Symptom:** The Roaming Client reads the failed tests as "no internet", so the device can end up with limited or no connectivity.
- **Fix:** Configure the Roaming Client to use DNS-over-TLS (`tcp-tls`). Twingate does not block it by default.

## Prerequisites
- DNSFilter Roaming Client installed (Windows or macOS)
- Admin rights (registry edit on Windows, `sudo` on macOS)

## Step-by-Step

**Windows** (after installing the roaming client)
- Retail version:
  `reg add "HKLM\Software\DNSFilter\Agent" /v UpstreamOrder /d "tcp-tls" /f`
- MSP/whitelabel edition:
  `reg add "HKLM\Software\DNSAgent\Agent" /v UpstreamOrder /d "tcp-tls" /f`

**macOS**
1. Open the config file for editing:
   `sudo nano /Library/Application\ Support/DNSFilter\ Agent/daemon.conf`
2. Put this line at the **top** of the file:
   `upstream_order = [ "tcp-tls"]`
3. Restart the client if needed.

## Configuration Values
| Platform | Setting | Value |
|---|---|---|
| Windows (retail) | `HKLM\Software\DNSFilter\Agent` → `UpstreamOrder` | `tcp-tls` |
| Windows (MSP/whitelabel) | `HKLM\Software\DNSAgent\Agent` → `UpstreamOrder` | `tcp-tls` |
| macOS | `daemon.conf` → `upstream_order` | `[ "tcp-tls"]` |

## Gotchas
- Restart the Roaming Client after the change, or it may not take effect.
- On macOS, `upstream_order` must be at the top of `daemon.conf`.
- The page gives the same macOS path for the retail and MSP/whitelabel editions. Check that path on your install if it doesn't work.
- Without the DoT change, the Roaming Client plus Twingate can leave the device with little or no connectivity.

## Related Docs
- DNSFilter Network Deployment Guide (https://help.dnsfilter.com/hc/en-us/articles/1500008110461-Network-Deployment-Guide)
- DNSFilter DNS Relay Deployment Guide (https://help.dnsfilter.com/hc/en-us/articles/1500008110501-DNS-Relay-Deployment-Guide)
- DNSFilter Deployment Options, Roaming Client (https://help.dnsfilter.com/hc/en-us/articles/4516775372051-DNSFilter-Deployment-Options#heading-2)
- DNSFilter DNS-over-TLS (https://help.dnsfilter.com/hc/en-us/articles/1500008110762-dns-over-tls)
- DNSFilter (https://www.dnsfilter.com/)