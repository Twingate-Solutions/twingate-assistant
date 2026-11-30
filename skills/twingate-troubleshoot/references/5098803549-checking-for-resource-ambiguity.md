---
source: https://help.twingate.com/articles/5098803549-checking-for-resource-ambiguity
type: help
fetched: 2026-11-29
source_version: b9e6ab39c3ce6dd86fdbd5391786bf2b7b4f895d8267694b12b03b7f6cc27743
trust: official
---

# Checking For Resource Ambiguity

## Summary
Twingate lets you declare identical Resources, each attached to a different Remote Network. This is useful when IP addresses or CIDR ranges overlap across subnets. It can also create ambiguity, where Twingate cannot determine the correct network path to a given IP, hostname, or FQDN, and this may cause connectivity issues.

## Key Information
- A Resource belongs to exactly one Remote Network.
- Identical Resources (same address or range) can be defined across multiple Remote Networks.
- Ambiguity can cause connectivity problems when Twingate cannot resolve which Remote Network to route to.
- Ambiguity may be present if either of these is true:
  - Identical Resources are mapped to different Remote Networks, and at least one Group grants access to those identical Resources.
  - Users belong to Groups that contain identical Resources.

## Prerequisites
- Admin access to review Resources, Remote Networks, and Group assignments in the Twingate Admin Console (implied; not stated in the source).

## Step-by-Step
1. Identify Resources with identical addresses (IP, CIDR, hostname, FQDN) across different Remote Networks.
2. Check whether any Group grants access to more than one of those identical Resources.
3. Check whether any user belongs to Groups that together contain identical Resources.
4. If either condition applies, follow the Best Practices guide on overlapping IP addresses (https://www.twingate.com/docs/ip-overlap/).

## Configuration Values
None specified on this page.

## Gotchas
- Overlap is a supported configuration, but it becomes a problem when a single user can reach more than one of the identical Resources through their Group memberships.
- Ambiguity affects resolution of IPs, hostnames, and FQDNs alike.
- The page gives no remediation steps itself. Resolution is in the linked best practices guide.

## Related Docs
- Best Practices guide on overlapping IP addresses (https://www.twingate.com/docs/ip-overlap/)
- Back to troubleshooting guide (https://help.twingate.com/hc/en-us/articles/9370365449757)