---
source: https://help.twingate.com/articles/4186450837-tcp-ip-port-tests-or-scans-produce-inaccurate-results
type: help
fetched: 2026-11-29
source_version: d13a98d39e4fdd05e84adfe0b8437c45d46583c221c07e265c3f18e150a4b2eb
trust: official
---

# TCP/IP port tests or scans produce inaccurate results

## Summary
Port scanners and connectivity tools (Nmap, telnet, netcat, curl) run from a Twingate Client report misleading results, usually showing ports as open when they are not. The Client intercepts traffic, and the Connector terminates the initial TCP handshake. Validate connectivity with real application sessions instead.

## Key Information
- **Applies to:** Twingate Client and Connector, with any port testing/scanning tool (Nmap, telnet, netcat).
- **Restricted ports:** The Client intercepts traffic to the Resource and decides what to forward based on the Resource's rules. Nmap shows many ports as open even though the Client does not forward the disallowed flows.
- **Unrestricted ports:** The Client uses the Connector to proxy the connection. The initial TCP connection completes against the Connector, so the test returns a false positive. This happens even if:
  - A firewall on the Resource blocks the port.
  - The Resource itself is powered off.
- With a single Connector for the Resource, the connection test fails only after the Connector is powered down.

## Prerequisites
- Twingate Client installed and connected.
- A Resource to test against.
- Debug-level Client logs, if you want to confirm the behavior.

## Step-by-Step: Confirming the behavior (restricted-port example)
1. Use a Resource (e.g. `stor`) restricted to TCP/UDP 8001 and ICMP.
2. Enable debug logging on the Twingate Client.
3. Run an Nmap scan against the Resource.
4. Observe that several ports appear open.
5. Check the Client logs. Disallowed flows are not forwarded, with messages such as `no matching rule` and `is_protocol_port_allowed: protocol TCP, port 7 is not allowed`.
6. Optionally confirm with a packet capture.

## Step-by-Step: Unrestricted-port example
1. Use a Resource (e.g. `10.168.0.6`) with no Twingate port restrictions, where a firewall blocks port 5656.
2. From the Client, run `curl -v telnet://10.168.0.6:5656`.
3. A false "Connected to..." result is returned, and it persists even with the Resource powered off.

## Configuration Values
- No env vars or API parameters.
- Debug-level Client logging is the only setting involved.
- Example log rule format: `stor:TCP[[8001]]:UDP[[8001]]:ICMP`.

## Gotchas
- A successful TCP connect from the Client does not prove the Resource or port is reachable.
- Don't use port scans to validate firewall rules or Resource availability through Twingate.
- Log lines like "does not match any policy, use bypass" refer to flows not matching a rule, and are not proof that the traffic reached the Resource.

## Recommended Testing
Test at the application layer:
- Establish an interactive SSH or RDP session.
- Make an HTTPS request and confirm a 200 response.

## Related Docs
No related pages are linked in the source material.