---
source: https://help.twingate.com/articles/4359531030-cgnat-ip-conflicts-dns-resolution-resource-access-issues-with-twingate
type: help
fetched: 2026-11-29
source_version: 23eb513ffabec1fcf7dc06b99d385896b4f54a6f0a021d458638ac689be9723e
trust: official
---

# CGNAT IP Conflicts: DNS Resolution & Resource Access Issues with Twingate

## Summary
The Twingate Client uses IPs in the 100.96/12 CGNAT range for communication between the Client, Connector, and Resources. Any non-Twingate service using IPs in that range (including DNS servers) may have its traffic dropped or misrouted. The fix is to move DNS servers or resources to IPs outside the range.

## Key Information
- Applies to the Twingate Client on all operating systems.
- Twingate assumes all traffic in 100.96/12 belongs to its own encrypted connections.
- Two common failure scenarios:
  - **DNS resolution failures:** system DNS servers inside 100.96/12 cause DNS routing conflicts and internet connectivity problems.
  - **Non-Twingate CGNAT resources unreachable:** the Client may drop traffic to unrelated resources that use IPs in the range.

## Prerequisites
- Access to the affected machine's network/DNS settings.
- Ability to change the IP of the affected resource (if you manage it).

## Step-by-Step

**Diagnose DNS conflicts**
1. List DNS servers assigned to your network interface:
   - Windows (Command Prompt): `ipconfig`
   - Linux: `ifconfig`
   - macOS: `scutil --dns`
2. If any DNS server falls in 100.96/12, it is likely the cause.

**Diagnose resource conflicts**
1. Confirm whether the non-Twingate resource uses an IP in 100.96/12.
2. Disable the Twingate Client and test access.
3. Re-enable Twingate and test again.
4. If the resource is reachable only when Twingate is off, Twingate is dropping the CGNAT traffic.

**Resolve**
- DNS failure: set primary DNS servers to addresses outside the CGNAT range.
- Resource conflict: if you manage the resource, assign it an IP outside 100.96/12.
- If the IP can't be changed and you must use this range, contact Twingate Support.

## Configuration Values
- Reserved range: `100.96/12` (CGNAT)
- Suggested public DNS:
  - Google: `8.8.8.8`, `8.8.4.4`
  - Quad9: `9.9.9.9`, `149.112.112.112`

## Gotchas
- The conflict applies to any service in the range, not only DNS. Symptoms look like general internet outages or a single unreachable internal resource.
- The test for resource conflicts depends on toggling Twingate. Access that works only with the Client disabled points to this issue.
- There is no documented client-side exclusion. The only options are changing IPs or contacting Support.

## Related Docs
- No related links were provided in the source. Contact Twingate Support for cases where the CGNAT range cannot be avoided.