---
source: https://help.twingate.com/articles/5745151855-dns-using-dnsfilter-alongside-twingate
type: help
fetched: 2026-12-06
source_version: df47ab3af425eb60c07a4d12997ca5ae4a39583d854d4bc6553d2553c6757373
trust: official
---

# DNS: Using DNSFilter alongside Twingate

## Summary
DNSFilter is a DNS-based threat protection and content filtering tool. It works with Twingate with no extra configuration for Network Deployment and Relay setups. The DNSFilter Roaming Client needs a change to use DNS-over-TLS, because Twingate blocks the client's default TCP/UDP test DNS requests.

## Key Information
- **Network Deployment / DNSFilter Relay:** devices use DNSFilter's public IPs, or your Relay servers' private IPs, as their DNS servers. Twingate forwards anything not defined as a Twingate Resource to those servers, where DNSFilter policy rules apply. No extra configuration is needed on either side.
- **Roaming Client:** this is a device-level agent that acts as a DNS forwarder. At startup it sends test DNS requests over TCP and UDP. Twingate prevents these requests so that no DNS is handled outside Twingate. The client reads the failures as "no internet", which can leave the device with limited or no connectivity.
- **Fix:** configure the Roaming Client to use DNS-over-TLS (`tcp-tls`). Twingate does not block it by default.
- Last updated date on the page: 2 days ago.

## Prerequisites
- DNSFilter Roaming Client installed (Windows or macOS) alongside the Twingate Client.
- Admin rights: registry write access on Windows, `sudo` on macOS.

## Step-by-Step (Roaming Client)

**Windows**
- Retail client:
  ```
  reg add "HKLM\Software\DNSFilter\Agent" /v UpstreamOrder /d "tcp-tls" /f
  ```
- MSP/whitelabel client:
  ```
  reg add "HKLM\Software\DNSAgent\Agent" /v UpstreamOrder /d "tcp-tls" /f
  ```

**macOS**
1. Open `daemon.conf` for editing:
   ```
   sudo nano /Library/Application\ Support/DNSFilter\ Agent/daemon.conf
   ```
   (The page lists the same path for the retail and MSP/whitelabel editions.)
2. Put this line at the **top** of the file:
   ```
   upstream_order = [ "tcp-tls"]
   ```
3. Restart the clients if the change doesn't take effect.

## Configuration Values
| Platform | Location | Key | Value |
|---|---|---|---|
| Windows (retail) | `HKLM\Software\DNSFilter\Agent` | `UpstreamOrder` | `tcp-tls` |
| Windows (MSP) | `HKLM\Software\DNSAgent\Agent` | `UpstreamOrder` | `tcp-tls` |
| macOS | `daemon.conf` | `upstream_order` | `[ "tcp-tls"]` |

## Gotchas
- Without the DNS-over-TLS change, the Roaming Client plus Twingate can cause lost or limited internet connectivity.
- On macOS, `upstream_order` must be at the top of `daemon.conf`.
- A client restart may be required for the change to apply.
- The macOS path for the MSP/whitelabel edition is identical to the retail path in the source. Verify it against DNSFilter's documentation if the file isn't found.

## Related Docs
- DNSFilter Network Deployment Guide (https://help.dnsfilter.com/hc/en-us/articles/1500008110461-Network-Deployment-Guide)
- DNSFilter Relay Deployment Guide (https://help.dnsfilter.com/hc/en-us/articles/1500008110501-DNS-Relay-Deployment-Guide)
- DNSFilter Roaming Client deployment options (https://help.dnsfilter.com/hc/en-us/articles/4516775372051-DNSFilter-Deployment-Options#heading-2)
- DNSFilter DNS-over-TLS (https://help.dnsfilter.com/hc/en-us/articles/1500008110762-dns-over-tls)
- DNSFilter (https://www.dnsfilter.com/)