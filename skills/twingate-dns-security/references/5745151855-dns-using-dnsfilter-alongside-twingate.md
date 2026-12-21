---
source: https://help.twingate.com/articles/5745151855-dns-using-dnsfilter-alongside-twingate
type: help
fetched: 2026-12-20
source_version: a14ea255d3a32e60731e7b9fa4a6b0bf945555e64859ebc892e41c79d01e775c
trust: official
---

# DNS: Using DNSFilter alongside Twingate

## Summary
Explains how to run DNSFilter with Twingate. Network Deployment and DNSFilter Relay setups work with no extra configuration. The DNSFilter Roaming Client needs a change to DNS-over-TLS, because Twingate blocks the client's TCP/UDP startup "test" DNS requests.

## Key Information
- **Network Deployment / DNSFilter Relay:** The device DNS servers are DNSFilter's public IPs or your Relay's private IPs. Anything not defined as a Twingate Resource is forwarded to DNSFilter and filtered per your DNSFilter policy. No configuration is needed on either side.
- **Roaming Client:** This device-level agent acts as a DNS forwarder. At startup it sends test DNS requests over TCP and UDP, and Twingate prevents these so that no DNS is handled without Twingate's involvement. The client reads the failures as no internet connectivity, so the device can end up with limited or no connectivity.
- **Fix:** Configure the Roaming Client to use DNS-over-TLS (`tcp-tls`), which the Twingate client does not block by default.

## Prerequisites
- DNSFilter Roaming Client installed (Windows or macOS)
- Admin rights (registry edit on Windows, `sudo` on macOS)
- Twingate client installed on the device

## Step-by-Step (Roaming Client)

**Windows**, after installing the roaming client:

Retail version:
```
reg add "HKLM\Software\DNSFilter\Agent" /v UpstreamOrder /d "tcp-tls" /f
```
MSP/whitelabel edition:
```
reg add "HKLM\Software\DNSAgent\Agent" /v UpstreamOrder /d "tcp-tls" /f
```

**macOS**
1. Open `daemon.conf` for editing (the page gives the same path for both retail and MSP/whitelabel):
   ```
   sudo nano /Library/Application\ Support/DNSFilter\ Agent/daemon.conf
   ```
2. Put this at the **top** of the file:
   ```
   upstream_order = [ "tcp-tls"]
   ```
3. Restart the client if the change doesn't take effect.

## Configuration Values
| Platform | Key / Setting | Value |
|---|---|---|
| Windows (retail) | `HKLM\Software\DNSFilter\Agent` `UpstreamOrder` | `tcp-tls` |
| Windows (MSP) | `HKLM\Software\DNSAgent\Agent` `UpstreamOrder` | `tcp-tls` |
| macOS | `daemon.conf` `upstream_order` | `[ "tcp-tls"]` |

## Gotchas
- Without the DNS-over-TLS change, the Roaming Client can leave the device with limited or no connectivity when Twingate is installed.
- On macOS, `upstream_order` must be at the top of `daemon.conf`.
- A client restart may be needed for the change to apply.
- The macOS path shown is identical for retail and MSP editions in the source. Verify it against your install if the file isn't found.

## Related Docs
- DNSFilter Network Deployment Guide (https://help.dnsfilter.com/hc/en-us/articles/1500008110461-Network-Deployment-Guide)
- DNSFilter Relay Deployment Guide (https://help.dnsfilter.com/hc/en-us/articles/1500008110501-DNS-Relay-Deployment-Guide)
- DNSFilter Roaming Client / Deployment Options (https://help.dnsfilter.com/hc/en-us/articles/4516775372051-DNSFilter-Deployment-Options#heading-2)
- DNSFilter DNS-over-TLS (https://help.dnsfilter.com/hc/en-us/articles/1500008110762-dns-over-tls)