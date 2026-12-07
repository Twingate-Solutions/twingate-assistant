---
source: https://www.twingate.com/docs/dns-failures
type: docs
fetched: 2026-12-06
source_version: f646b4be5061bd2d92379471860bb8b15cc2015d87817b133b749708a38d8842
trust: official
---

# DNS Failures

## Summary
Troubleshooting guide for user DNS issues with Twingate. The Client intercepts DNS queries for protected Resources and forwards them to a Connector, which resolves names via internal DNS servers. Failures at either step prevent users from getting a usable IP address.

## Key Information
- **Symptoms:**
  - Browser errors such as `DNS_PROBE_FINISHED_NXDOMAIN` or "This site can't be reached."
  - Desktop or mobile apps log "host not found" or "cannot resolve hostname."
  - The Admin Console **Activity** report shows "DNS lookup error" events for the Resource.
- **Correct behavior:** `nslookup <resource_fqdn>` on the client returns an IP in `100.96.0.0/12` (CGNAT range), a virtual IP showing the Client recognized a protected Resource.
- **Incorrect behavior:** A timeout, public IP, or error means the Client is not intercepting the request. Causes include a misdefined Resource, the user not belonging to a Group with access, or a Client issue.
- **"DNS lookup error" in Activity:** The Client reached the Connector, but the Connector could not resolve the name. The problem is on the Connector side.
- If the Client resolves to a `100.x.x.x` address but the connection still fails, the issue is further down the path (Connector or the network route to it).

## Prerequisites
- Access to the affected user's device (command line).
- Access to the Connector host.
- Admin Console access to check Resource definitions, Group membership, and Activity reports.

## Step-by-Step Troubleshooting
1. **Test resolution on the client:** run `nslookup <resource_fqdn>` (e.g., `nslookup jira.mycompany.internal`). Check that the result is in `100.96.0.0/12`.
2. **Check for CGNAT conflicts:** Twingate reserves `100.96.0.0/12` (`100.96.0.0`–`100.111.255.255`).
   - Windows: `ipconfig /all`
   - macOS: `scutil --dns`
   - If any local IP or DNS server address (other than the Twingate adapter) is in that range, there is a conflict.
   - Fix: set the device's DNS manually to a public provider outside the range.
3. **Check resolution on the Connector host:** run `nslookup <resource_fqdn>` or `dig <resource_fqdn>`.
   - If it fails, fix the host's DNS: `/etc/resolv.conf` on Linux, VPC DNS settings in the cloud, or the network path to internal DNS servers.
   - If the Remote Network has multiple Connectors, temporarily stop all but one to isolate the problem.
4. **Check for multiple active network interfaces:** wired and wireless on the same subnet can cause unpredictable routing and DNS (mainly Windows and Linux).
   - Fix: update NIC drivers (especially Realtek).
   - Workaround: disconnect one interface.

## Configuration Values
- Twingate CGNAT range: `100.96.0.0/12`
- Example public DNS fallbacks: Google `8.8.8.8`, `8.8.4.4`; Quad9 `9.9.9.9`
- Linux resolver config: `/etc/resolv.conf`

## Gotchas
- CGNAT conflicts with the user's local network or ISP are often overlooked.
- A "DNS lookup error" in Activity is not a Client problem; check the Connector host.
- With several Connectors, a single misconfigured host can cause intermittent failures. Isolate by running only one.
- Dual active NICs can cause DNS problems.

## Related Docs
- How DNS Works with Twingate (https://www.twingate.com/docs/how-dns-works-with-twingate)