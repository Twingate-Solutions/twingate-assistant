---
source: https://www.twingate.com/docs/how-to-troubleshoot
type: docs
fetched: 2026-12-06
source_version: 8fb11c43e5a5f2f467ddafe6334b066954d8a0d8bc56f688604b0c110103035b
trust: official
---

# Twingate Troubleshooting Guide

## Summary
This page gives a structured method for diagnosing Twingate user issues. It explains the architecture (control plane vs. data plane), lists diagnostic tools, and defines a four-step methodology. A symptom-to-cause table links to detailed failure pages.

## Key Information
- **Components:** Client (user device), Connector (inside private network, outbound-only connections), Controller (control plane: config, auth, authorization), Relays (assist P2P via NAT traversal; fallback relayed path).
- **Control vs. data plane:** The Controller decides *if* access is allowed. The Client, Connectors, and Relays handle *how* the connection is made. A failure is either a policy issue or a connectivity issue.
- **Connection path:** IdP authentication → Client receives signed ACL (with routing info) → Client intercepts DNS → encrypted tunnel to Connector (ideally P2P) → Connector forwards to Resource.
- **Policy can deny at any stage** (e.g., untrusted device, blocked geography).
- `ping`/`tracert` from outside are often ineffective because there are no open inbound ports.
- **Admin Console locations:**
  - Resource Activity Events: Network > Overview
  - Connector Details (status, P2P vs. relayed, clock drift): Network > Connectors
  - Audit Logs: Settings > Reports > Audit Logs
- **Connector logs:** `docker logs` (container) or `journalctl` (systemd).
- **Other tools:** nslookup/dig, ipconfig/ifconfig, nmap (e.g., `nmap -p 30001 resource.internal`), curl, browser dev tools (Network tab), Wireshark.

## Prerequisites
- Admin Console access
- Ability to collect Client and Connector logs
- IdP access for group/user checks

## Step-by-Step Methodology
1. **Define scope:** One user vs. all? One Resource vs. all? One location vs. all? When did it start?
2. **Check known states/changes:** Check the Twingate status page (https://status.twingate.com/) and recent config changes.
3. **Verify identity and device posture:** Confirm Group membership (and IdP sync). Check whether the Security Policy requires a Trusted Device and whether the device meets it.
4. **Trace the connection:** Go to Network > Resources > [Resource] > Activity.
   - *No events:* traffic never reached the Connector, so check the Client, local network, or local DNS.
   - *"DNS lookup error":* the Connector host can't resolve the hostname.
   - *"Unable to connect":* the Connector can't reach the destination (firewall, security group, or the destination blocking the Connector).
   - *Success events but user still fails:* the data path works, so check destination app permissions.
   - *Success but web/SaaS app partially breaks:* dependent domains (CDNs, auth, APIs) are likely not defined as Resources. Use browser dev tools to find them and add them.

Escalate via Admin Console: Help > Support.

## Configuration Values
None; this page is diagnostic only.

## Gotchas
- Split tunneling means undefined domains bypass the tunnel and may be blocked by the destination.
- Resource definitions (e.g., 192.168.1.0/24) can overlap with a user's local network and break local access such as printers.
- Slow performance may mean a relayed connection or blocked outbound UDP.
- Connector clock drift can cause issues.
- Technical support is ticketed and limited to eligible plans. Gather scope, affected users/Resources, and full log bundles first.

## Related Docs
- Identity Providers (https://www.twingate.com/docs/identity-providers)
- Device or Client Failures (https://www.twingate.com/docs/device-failures)
- DNS Resolution Problems (https://www.twingate.com/docs/dns-failures)
- Connector Issues (https://www.twingate.com/docs/connector-failures)
- Firewall Issues (https://www.twingate.com/docs/firewall-failures)
- Split Tunneling Issues (https://www.twingate.com/docs/split-tunnel-failures)
- How Twingate Works (https://www.twingate.com/docs/how-twingate-works)
- Client logs guide (https://help.twingate.com/articles/8458642629-twingate-client-logs)
- Connector logs guide (https://help.twingate.com/articles/2906603735-twingate-connector-logs)
- Packet capture guide (https://help.twingate.com/articles/9900337970-collecting-and-exporting-a-packet-capture)
- Self-Serve Troubleshooting Guide (https://help.twingate.com/articles/9287595551-self-serve-troubleshooting-guide)
- Engaging Technical Support (https://help.twingate.com/articles/2672568245-engaging-technical-support)