---
source: https://help.twingate.com/articles/5974826840-unable-to-access-a-resource
type: help
fetched: 2026-12-14
source_version: dbd457c39afdb5f7205aa6492b4d578f07718542ea68c81fa3d6100ee41b804e
trust: official
---

# Page Title
Unable to access a Resource (Twingate Help Center)

## Summary
Troubleshooting checklist for when a user cannot reach a Twingate Resource, ordered from most to least common cause. It covers authorization, client DNS interception, incompatible software, network egress, Connector-side resolution, geo blocking, and DNS rebind protection.

## Key Information
- Applies to: Twingate Client and Resources.
- Check in this order:
  1. **Authorization**: If the Remote Network is green but the Resource is missing from the Client's Resource list (tray menu on Windows/macOS), it is likely a permissions problem. Confirm the user is in a Group that contains the Resource.
  2. **Client DNS**: Run `nslookup` or `dig` against the DNS Resource. It should return a CGNAT IP, not the real IP. If it returns the real IP, something is resolving the lookup before Twingate intercepts it.
  3. **Hosts file override**: Remove any entries for the Resource from the local hosts file.
  4. **Incompatible third-party software**: Endpoint security, DNS, VPN, or VPN-like software can block access.
  5. **Outbound access blocked**: The device must reach `*.twingate.com` and the full Google Cloud Platform external IP ranges.
  6. **Network Traffic view in the Admin Console**: Shows flows that reach the Connector. No flow means the issue is at the Client. A flow means you should use its details to investigate Connector-to-Resource access.
  7. **Destination availability**: Confirm the service is running and the host is up, and that Connectors can reach it.
  8. **DNS Resource resolution from the Connector**: The Client first matches the lookup against the user's ACL, then the Connector performs the real lookup. Run `dig` or `nslookup` from the Connector to confirm the correct real IP.
  9. **Geo blocking**: Google Cloud Platform blocks some regions. Access to the `*.twingate.com` site in a browser may work while Controller or Relay services are blocked.
  10. **DNS rebind protection**: Consumer routers or ISPs may block public DNS answers that return private IPs or CIDRs, producing an empty `dig`/`nslookup` response.

## Prerequisites
- Admin Console access (for Network Traffic and group membership).
- Shell access to the Connector (systemd or AWS AMI deployments) for connectivity tests.

## Step-by-Step (quick diagnostics)
1. Confirm the Resource appears in the Client's Resource list.
2. On the device, run `nslookup <resource-address>` or `dig <resource-address>` and check for a CGNAT IP.
3. Check the hosts file for overrides.
4. Review the Network Traffic view in the Admin Console.
5. SSH to the Connector, test the port with `curl -v telnet://<host>:<port>`, and run `dig`/`nslookup` for DNS Resources.

## Configuration Values
- Hosts file: `c:\windows\system32\drivers\etc\hosts` (Windows), `/etc/hosts` (macOS/Linux).
- Required egress: `*.twingate.com` plus the GCP IP ranges at https://www.gstatic.com/ipranges/cloud.json (Google updates this list periodically).

## Gotchas
- Port tests or scans run from the Client side against a Twingate Resource return false positives. Run port tests from the Connector.
- The Google IP list changes, so egress allowlists can go stale.
- An empty DNS response for a private-IP Resource often points to rebind protection, not Twingate.

## Related Docs
- How DNS Works with Twingate (https://www.twingate.com/docs/how-dns-works-with-twingate)
- Known Incompatibilities (https://help.twingate.com/hc/en-us/articles/6783892531997)
- Viewing Network Traffic in the Admin Console (https://www.twingate.com/docs/exporting-network-traffic/#viewing-network-traffic-in-the-admin-console)
- TCP/IP port tests or scans produce inaccurate results (https://help.twingate.com/hc/en-us/articles/4418888854417)
- Unsupported Regions (https://help.twingate.com/hc/en-us/articles/11158906409245)
- Address Resolution of Resources (https://www.twingate.com/docs/resources/#address-resolution-of-resources)
- Technical Support Entitlement (https://help.twingate.com/hc/en-us/articles/22661857661341)
- Detailed client logs (https://help.twingate.com/hc/en-us/articles/4417960077073)
- Open a support request (https://help.twingate.com/hc/en-us/articles/5696151174045)