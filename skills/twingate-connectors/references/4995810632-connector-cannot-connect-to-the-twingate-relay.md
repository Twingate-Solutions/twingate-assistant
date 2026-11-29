---
source: https://help.twingate.com/articles/4995810632-connector-cannot-connect-to-the-twingate-relay
type: help
fetched: 2026-11-29
source_version: 720e27c58c244a2b808c98399747f749e01c9e8f2ba605565857e273722ec37e
trust: official
---

# Connector cannot connect to the Twingate Relay

## Summary
The Twingate Client works, but connections to Resources fail because the Connector cannot reach the Twingate Relay infrastructure. The cause documented is a Connector VM that has only a public IPv6 address. The fix is to assign a public IPv4 address to the Connector instance.

## Key Information
- Applies to the Twingate component: **Connector**.
- Last updated 8 months before the page was scraped.
- Symptoms:
  - Outbound internet traffic from the Connector works, and the Network Requirements are met.
  - No connections to Resources are possible.
  - Connection details in the Twingate Admin console show the Connector unable to connect to the Resource.
- Log errors seen in the Connector logs:
  - `[ERROR] [libsdwan] listen::channel_event: Failed to preconnect a relay listener "ice://any": 110 (Connection timed out)`
  - `[ERROR] [libsdwan] listen::maintain_relay_connectivity: relay [IP address and port] is not available, disconnect`
  - Possibly also: `resource temporarily unavailable`
- **Cause:** the Connector VM instance has only a public IPv6 address.
- **Resolution:** ensure a public IPv4 address is assigned to the Connector instance.

## Prerequisites
- Access to the Connector host or VM and its network or cloud configuration, so you can assign or verify an IPv4 address.
- Access to the Connector logs.
- Connector network requirements already satisfied (see Related Docs).

## Step-by-Step
1. Confirm the symptoms: the Client connects, but Resource access fails, and the Admin console shows the Connector unable to connect to the Resource.
2. Check the Connector logs for the relay timeout and `relay ... is not available` errors.
3. Check the IP configuration of the Connector VM. If it has only a public IPv6 address, that is the cause.
4. Assign a public IPv4 address to the Connector instance.
5. Check the logs again to confirm the relay errors stop and Resource connections work.

## Configuration Values
- No environment variables, CLI flags, or API parameters are given in the source.
- Relevant log identifiers: `libsdwan`, `ice://any`, error code `110` (Connection timed out).

## Gotchas
- Working outbound internet access and met Network Requirements do not rule out this problem. An IPv6-only public address is still enough to cause it.
- The Client working normally does not mean the Connector-to-Relay path is healthy.
- The source's log samples spell the component as "Connecor". This is a typo in the source and may not match real log output.

## Related Docs
- Connector best practices, Network Requirements section (https://www.twingate.com/docs/connector-best-practices#network-requirements)