---
source: https://help.twingate.com/articles/1402124326-windows-client-limitations-with-multiple-network-interfaces-with-differing-dns
type: help
fetched: 2026-11-29
source_version: e931a2492e0c8166ecb0f877db7f0555dfcdeac80943f97bdb22ea9e65572aee
trust: official
---

# Page Title
[Windows Client] Limitations with Multiple Network Interfaces with differing DNS

## Summary
The Twingate Windows Client resolves non-Twingate DNS queries using only the DNS servers of the system's default gateway interface. Systems where different interfaces rely on different, interface-specific DNS servers (e.g., frontend and backend) are not supported, and backend name resolution may fail. Workarounds are DNS forwarding or static hosts file entries.

## Key Information
- Applies to: Windows Client on systems with multiple network interfaces, each with unique DNS servers reachable only via that interface.
- Twingate acts as a transparent proxy for DNS on a single interface only.
- Non-Twingate DNS queries go to the DNS servers assigned to the default gateway interface.
- Multi-DNS setups (frontend DNS on one interface, backend DNS on another) are **not supported**.
- Symptom: failed DNS resolution for backend hostnames/FQDNs whose records exist only on a secondary interface's DNS servers. Twingate will not forward requests to those servers.
- Page last updated roughly 8 months before the scrape.

## Prerequisites
- None specific. Relevant only when the host has multiple interfaces with differing DNS servers.

## Step-by-Step (Workarounds)
1. **Preferred: consolidate DNS.** Configure internal DNS servers to forward queries between frontend and backend zones, so a single DNS server reachable from the default gateway interface resolves both.
2. **Alternative: hosts file.** If backend resources have static IPs, add entries to the Windows hosts file so they resolve locally without the backend DNS servers.

## Configuration Values
- Hosts file path: `C:\Windows\System32\drivers\etc\hosts`
- No environment variables, CLI flags, or API parameters are mentioned.

## Gotchas
- Only the default gateway interface's DNS servers are used for non-Twingate traffic. Backend-only DNS servers are never queried.
- Hosts file entries are static. They are only suitable for resources with fixed IP addresses and must be maintained manually if IPs change.
- Failures appear as name resolution errors for backend FQDNs, not as connectivity errors, so diagnose DNS first.

## Related Docs
- No related page links appear in the source material.