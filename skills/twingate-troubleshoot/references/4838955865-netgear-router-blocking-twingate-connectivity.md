---
source: https://help.twingate.com/articles/4838955865-netgear-router-blocking-twingate-connectivity
type: help
fetched: 2026-11-29
source_version: 52ea054edd49f289f2dae2cba4d15e71c1658f586017107e4d9256177f5b5818
trust: official
---

# Page Title
Netgear Router Blocking Twingate Connectivity

## Summary
NETGEAR routers with NETGEAR Armor active can block connections to the Twingate network URL, so the Client appears to connect but does not. The fix is to disable NETGEAR Armor or add an exception for Twingate. Applies to the Client and the Connector on any platform.

## Key Information
- **Applies to:** Twingate Client and Connector, any platform.
- **Environment:** NETGEAR router with NETGEAR Armor enabled.
- **Cause:** NETGEAR Armor blocks connections to Twingate URLs.
- **Symptoms:**
  - The install succeeds, but after entering the network URL the Client seems to connect and does not actually connect.
  - No other VPN is active.
  - Other connections work normally.

## Prerequisites
- Admin access to the NETGEAR router or its NETGEAR Armor settings.
- The list of Twingate URLs to allow (see Related Docs).

## Step-by-Step
1. Confirm the symptoms above (no other VPN, other traffic works, a router with NETGEAR Armor).
2. Choose a resolution:
   - **Option A:** Disable NETGEAR Armor.
   - **Option B:** If disabling is not possible or desired, configure an exception for Twingate in NETGEAR Armor by following NETGEAR's knowledge base article, "NETGEAR Armor is blocking URLs that I want to access; what do I do?" (https://kb.netgear.com/000061032/NETGEAR-Armor-is-blocking-URLs-that-I-want-to-access-what-do-I-do)
3. Make sure all applicable Twingate URLs are covered by the exception, using the Twingate allowlist reference.
4. Retry the Client connection.

## Configuration Values
None specified. The page doesn't list individual URLs. Use the Twingate outbound allowlist for the full set.

## Gotchas
- The Client can appear to connect while the connection is actually blocked, so this looks like a Twingate fault rather than a network one.
- A successful install and working general internet access don't rule out router-level filtering.
- An exception must cover all applicable Twingate URLs, not only the network URL.

## Related Docs
- Allowlist for outbound connections to Twingate infrastructure (https://help.twingate.com/hc/en-us/articles/14142225907485)
- NETGEAR Armor is blocking URLs that I want to access; what do I do? (https://kb.netgear.com/000061032/NETGEAR-Armor-is-blocking-URLs-that-I-want-to-access-what-do-I-do)