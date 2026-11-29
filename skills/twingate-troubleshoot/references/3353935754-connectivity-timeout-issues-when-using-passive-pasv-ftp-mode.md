---
source: https://help.twingate.com/articles/3353935754-connectivity-timeout-issues-when-using-passive-pasv-ftp-mode
type: help
fetched: 2026-11-29
source_version: 9bce9a5a1c75f30affb449a1f4d97d98d5a9887f6aff93686a1ab12df3e78d77
trust: official
---

# Connectivity/Timeout Issues when using PASSIVE/PASV FTP Mode

## Summary
FTP servers defined in Twingate by FQDN only will authenticate but time out on data transfers in passive (PASV) mode. The server hands back its real IP in the PASV response, and the client connects to that IP directly, bypassing Twingate. The fix is to add the server's IP as a Twingate Resource or disable passive mode.

## Key Information
- **Component:** Resource (connection via Client). **Platform:** Any. **Protocol:** FTP.
- **Symptoms:**
  - The FTP server is a Twingate Resource defined by FQDN only (no IP).
  - Initial authentication succeeds, but any further transfer times out.
  - Error messages seen:
    - `TLS/SSL connection refused, turning off session resuming and retrying.`
    - `425: Failed to establish connection.`
- **Root cause:**
  - Twingate answers DNS lookups for the Resource FQDN (e.g. `ftp.hostname.com`) with a CGNAT IP and relays traffic through the Connector to the real host.
  - In PASV mode, the server replies with its real IP and port, e.g. `227: Entering Passive Mode (1,2,3,4,24,123)`, which maps to IP 1.2.3.4.
  - The client opens the data connection straight to that real IP. Twingate only handles the hostname, not that IP, so the traffic bypasses it.
  - The real IP is likely unreachable from the client device, so the connection fails.

## Prerequisites
- An FTP server already configured as a Twingate Resource by FQDN.
- Knowledge of the FTP server's real IP address (as shown in the PASV response).
- Admin access to add Resources in the Twingate network.

## Step-by-Step (Resolution)
Choose one:
1. **Add the IP as a Resource:** Create a Twingate Resource for the FTP server's IP address. When the PASV data connection is attempted, Twingate intercepts it and routes it through the Connector.
2. **Disable passive mode:** Configure the FTP client or server to use active mode instead.

To find the IP, decode the PASV response: `(h1,h2,h3,h4,p1,p2)` gives IP `h1.h2.h3.h4`. The data port is `p1*256 + p2`.

## Configuration Values
- No env vars or CLI flags are given.
- PASV response format: `227: Entering Passive Mode (h1,h2,h3,h4,p1,p2)`.
- Port decoding (standard FTP arithmetic): for `24,123`, the port is 24*256 + 123 = 6267.

## Gotchas
- Authentication succeeding does not mean the setup works. The failure appears only when the data channel opens (directory listings, transfers).
- A Resource defined only by FQDN is not enough for PASV mode.
- The PASV data port may differ from the control port, so make sure the IP Resource's port restrictions allow the passive port range used by the server.
- The real IP must be reachable from the Connector's network.

## Related Docs
- No related page URLs appear in the source material.