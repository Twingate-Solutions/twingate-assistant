---
source: https://help.twingate.com/articles/3646943674-checking-for-blocked-outbound-ports
type: help
fetched: 2026-11-29
source_version: 096000162810f0c69fe3a45572722f3a602567d3e5121107ba93cfa3ac1ca448
trust: official
---

# Checking for Blocked Outbound Ports

## Summary
Troubleshooting guide for when a Twingate Client works on one network but not another, or signs in but Resources fail to connect or perform poorly. It uses `nc`, PowerShell `Test-NetConnection`, or `nmap` against portquiz.net to check whether the network blocks the outbound ports the Client needs.

## Key Information
- Use when the Client works on one network but not another, or signs in but Resources won't connect or are slow.
- Required outbound ports:
  - TCP 443: basic communication with the Controller and Relay infrastructure.
  - TCP 30000-31000: connections to Relay infrastructure when peer-to-peer is unavailable.
  - UDP and QUIC for HTTP/3, ports 1-65535: peer-to-peer connectivity for best performance.
- The Client normally needs no special firewall rules.
- Relays accept only Twingate traffic and their addresses are assigned dynamically, so there is no fixed Twingate address to test. portquiz.net is a public server that accepts connections on every TCP port, so a successful connection means the network allows that outbound port.
- Test the beginning, middle, and end of the Relay range. Avoid scanning the whole range, which could trigger a security alert.

## Prerequisites
- `nc` (native on Linux/macOS), PowerShell on Windows, or optionally `nmap`.
- `nmap` is native on Linux, available on Mac via brew, and on Windows as a binary download.

## Step-by-Step
1. Test 443:
   - macOS/Linux: `nc -vz -w 5 portquiz.net 443`
   - Windows: `Test-NetConnection portquiz.net -Port 443`
2. If 443 fails, the problem isn't Twingate's port range. Check for a captive portal (hotel or in-flight WiFi) and complete its process.
3. Test the Relay range:
   - macOS/Linux: `for p in 30000 30500 31000; do nc -vz -w 5 portquiz.net $p; done`
   - Windows: `30000,30500,31000 | % { Test-NetConnection portquiz.net -Port $_ } | ft RemotePort,TcpTestSucceeded`
   - Optional nmap: `nmap -Pn -p 443,30000,30500,31000 portquiz.net`
4. Interpret results (below).
5. If ports are blocked, ask the network admin to allow outbound TCP 30000-31000, or temporarily try another network such as a phone hotspot.

## Reading Results
| Result | Meaning |
|---|---|
| nc `succeeded` / PowerShell `True` / nmap `open` | Port allowed |
| nc `Operation timed out` / PowerShell `False` after a long wait / nmap `filtered` | Traffic silently dropped, typically an outbound firewall rule |
| nc `Connection refused` / nmap `closed` | A firewall on the path rejected it; treat as blocked |
| nmap `Host seems down` | Discovery check blocked; rerun with `-Pn` |

## Configuration Values
- `nc -vz -w 5`: verbose, zero-I/O scan, 5-second timeout
- `nmap -Pn`: skip host discovery
- Test ports: 443, 30000, 30500, 31000

## Gotchas
- Typical blocked pattern: 443 open but 30000/30500/31000 time out or show `filtered`, meaning the network allows only web traffic.
- Ignore nmap's `SERVICE` column (e.g., `pago-services1`); it is just nmap's name for the port number.
- portquiz.net accepts every TCP port, so a refusal indicates a firewall.
- These tests cover TCP only; the UDP/QUIC requirement isn't tested here.

## Related Docs
- Client Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Back to troubleshooting guide (https://help.twingate.com/hc/en-us/articles/9370365449757)
- Formulae for nmap on brew (https://formulae.brew.sh/formula/nmap)
- nmap download (https://nmap.org/download.html)