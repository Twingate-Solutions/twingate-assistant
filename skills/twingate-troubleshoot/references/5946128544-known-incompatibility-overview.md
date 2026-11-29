---
source: https://help.twingate.com/articles/5946128544-known-incompatibility-overview
type: help
fetched: 2026-11-29
source_version: decd69d374d6526c5d1ba10d8c2f50a114e8e320611e064a294e70b9470ebf09
trust: official
---

# Known Incompatibility Overview

## Summary
Twingate works alongside most networking and security apps, but VPN, DNS filtering, and security software can conflict because they modify network settings. This page lists known conflicts, a general troubleshooting flow, and per-product workaround articles.

## Key Information
- Conflicts typically arise when multiple apps modify routing tables, enforce custom DNS settings, or establish overlapping encrypted tunnels.
- Twingate uses IPs in the **100.96.0.0/12 CGNAT range** for communication between Client, Connector, and Resources. Local network or DNS server IPs in this range cause conflicts.
- Some security software keeps intercepting traffic even when "disabled."
- Cisco Umbrella: the old AnyConnect Umbrella module worked when Resource domains were added to Umbrella's Internal Domains list. AnyConnect is end of life; Cisco Secure Client changed DNS handling and this configuration **no longer works**.

## Prerequisites
- Ability to uninstall or reconfigure the conflicting VPN, DNS filtering, or security software on the affected device.

## Troubleshooting Steps
1. If connectivity fails and VPN, DNS filtering, or security software is installed (even if not running), temporarily uninstall it to test.
2. If that resolves the issue, use a workaround instead of leaving it uninstalled:
   - Enable bypass/compatibility mode for VPN, ZTNA, or traffic-filtering security software.
   - Add DNS exclusions for your Twingate Resources and `*.twingate.com`.
   - For AV/EDR, create exceptions for `*.twingate.com`.
3. If exclusions don't help, fully uninstall the software.

## Configuration Values
- Exclusion domain: `*.twingate.com` (plus your Resource domains)
- Conflicting range: `100.96.0.0/12`

## Gotchas
- Installed-but-disabled software can still interfere.
- Cisco Umbrella with Secure Client has no working Internal Domains workaround.
- Check for local DNS/network IPs overlapping 100.96.0.0/12.

## Related Docs
- CGNAT range DNS IP conflict knowledge base article (https://help.twingate.com/hc/en-us/articles/20441266389661)
- Zscaler (https://help.twingate.com/hc/en-us/articles/7231412343581)
- DNSFilter (https://help.twingate.com/hc/en-us/articles/11047912912157)
- AdGuard for Mac (https://help.twingate.com/hc/en-us/articles/11411473683485)
- Avast Real Site Protection (https://help.twingate.com/hc/en-us/articles/19342269006621)
- Cisco Umbrella: no linked article in source