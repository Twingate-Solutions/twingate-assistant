---
source: https://help.twingate.com/articles/8616217757-troubleshooting-access-issues-to-twingate-ip-resources-on-macos
type: help
fetched: 2026-11-29
source_version: 8e2371f7d31c6d53af6710dff45f1beff16c1ec6bf6c0f69715da47366b904f0
trust: official
---

# Troubleshooting Access Issues to Twingate IP Resources on macOS

## Summary
On macOS, IP-only Twingate resources can fail to load when the local network uses the same subnet as the remote resource. macOS may prioritize the local route over the Twingate tunnel, so traffic bypasses Twingate. This is a macOS route-priority limitation.

## Key Information
- **Applies to:** Twingate Client on macOS.
- **Affects:** IP-only resources (not DNS-based resources) when subnets overlap with the local network.
- **Cause:** macOS creates conflicting routes and may send traffic over the local network instead of the Twingate tunnel.
- **Other OSes:** Handle route priorities correctly and are not described as affected.
- **Root cause is in macOS**, not in Twingate.

## Prerequisites
- Twingate Client installed on macOS.
- Admin access to define or edit Resources in Twingate (for the recommended fix).
- Terminal access (for the advanced option).

## Step-by-Step

**Recommended: use more specific IP resources**
1. Identify the IP resource whose subnet overlaps with your local network.
2. Replace the broad subnet resource with narrower entries, such as individual IP addresses, for the hosts you actually need.
3. Retest access. macOS should then route the more specific addresses through Twingate.

**Advanced: remove the conflicting local route**
1. Inspect the macOS routing table to find the local route that overlaps with the resource's subnet.
2. Remove that conflicting route via Terminal.
3. Verify access to the resource.

The source does not give the exact commands.

## Configuration Values
None specified in the source. No env vars, CLI flags, or API parameters are listed.

## Gotchas
- Removing the local route can break communication with other devices on your local network.
- Use the advanced option cautiously.
- Broad subnet-based IP resources are the main trigger. Prefer specific IPs.
- Because the issue is a macOS limitation, there is no Twingate-side setting to fix it.

## Related Docs
No related pages or URLs are listed in the source material.