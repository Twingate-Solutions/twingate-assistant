---
source: https://help.twingate.com/articles/4982245028-using-nslookup-with-manually-defined-nameserver-fails-on-windows-with-twingate-client-running
type: help
fetched: 2026-11-29
source_version: 1403c71e7183e486bdb034c4f0fba290ec217cadcfe10319a8b19bdd857d79ad
trust: official
---

# Page Title
Using nslookup with Manually Defined Nameserver Fails on Windows with Twingate Client Running

## Summary
When the Twingate Client is active on Windows, all DNS lookups go through its internal DNS proxy. Specifying a custom resolver (e.g., `nslookup google.com 8.8.8.8`) is blocked and times out. This is expected, by-design behavior, not a bug.

## Key Information
- The Twingate Client routes all DNS queries through an internal transparent DNS proxy to enforce access control and resolve private resources accurately.
- The proxy listens on a virtual network interface, usually with an IP like `100.95.0.x`.
- Manually naming a resolver sends the request outside the Twingate-controlled path, so it is blocked.
- Failing example: `nslookup google.com 8.8.8.8` returns repeated "DNS request timed out" messages, `Server: UnKnown`, and `*** Request to UnKnown timed-out`.
- Working example: `nslookup google.com` (no server specified) succeeds, with `Server: UnKnown` and `Address: 100.95.0.251` (the proxy), and returns answers.
- Reasons for the block:
  - The request would leave the Twingate-controlled path.
  - The domain may not resolve via public DNS.
  - It prevents information leakage and maintains secure resource resolution.

## Prerequisites
- Windows device running the Twingate Client in an active (connected) state.

## Step-by-Step
Not a procedural article. Practical guidance derived from it:
1. Run `nslookup <domain>` without specifying a server so the query uses the Twingate proxy.
2. If you must test a specific public resolver, expect failure while the Client is running.

## Configuration Values
- No env vars, CLI flags, or API parameters are documented.
- Observable value: the proxy address pattern `100.95.0.x` (example `100.95.0.251`).

## Gotchas
- Timeouts with `nslookup <domain> <server>` do not indicate a broken network or Twingate fault.
- `Server: UnKnown` in output is shown even for successful proxy-handled lookups.
- A domain resolving without a specified server but failing with one does not mean the domain is unresolvable. It means the manual path is blocked.
- Diagnostic scripts or tools that hard-code a resolver (e.g., 8.8.8.8) will fail while the Client is connected.

## Related Docs
No related pages or URLs are listed in the source material.