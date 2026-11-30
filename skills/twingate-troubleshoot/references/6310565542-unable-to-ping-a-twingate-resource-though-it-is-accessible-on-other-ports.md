---
source: https://help.twingate.com/articles/6310565542-unable-to-ping-a-twingate-resource-though-it-is-accessible-on-other-ports
type: help
fetched: 2026-11-29
source_version: aaa596a43e495fd685e553ed57d00919ac57ac86891120d2f5e65fe9e4c3a8d3
trust: official
---

# Page Title
Unable to ping a Twingate Resource though it is accessible on other ports

## Summary
Ping (ICMP) to a Twingate Resource fails through the Connector even though TCP/UDP ports work and the Connector host itself can ping the Resource. The cause is a Linux kernel setting, `net.ipv4.ping_group_range`, that blocks ICMP Echo socket creation. Widening the allowed group ID range resolves it.

## Key Information
- Applies to: Twingate Connector.
- Symptoms:
  - Connections to the Resource on expected ports work.
  - ICMP/ping through Twingate fails.
  - Ping works directly from the Connector host's terminal or SSH session.
- Cause: some Linux distributions restrict ICMP Echo socket creation by group ID. The default `"1 0"` means no group is allowed.
- The setting is a kernel attribute managed with `sysctl`.
- Fix: set a min/max (inclusive) range of group IDs allowed to create ICMP Echo sockets.

## Prerequisites
- Shell access with sudo on the Connector host (systemd deployments).
- Ability to redeploy the container with extra flags (Docker deployments).
- For LXC/Proxmox: ability to back up and restore the container.

## Step-by-Step

**Connector deployed via systemd**
1. Check the current value:
   `sysctl net.ipv4.ping_group_range`
2. If it is the default `1 0`, persist the new setting:
   `echo 'net.ipv4.ping_group_range = 0 2147483647' | sudo tee -a /etc/sysctl.conf`
3. Apply it:
   `sudo sysctl -p`

**Connector deployed as Docker container**
- Pass the sysctl at container deployment: `--sysctl net.ipv4.ping_group_range="0 2147483647"`

**Connector in an LXC container (e.g., Proxmox)**
- The container must be **Privileged** for ping to work through the Connector.
- If it is already unprivileged: back it up, then select "Privileged" for the privilege level when restoring.

## Configuration Values
| Setting | Value |
|---|---|
| `net.ipv4.ping_group_range` (default) | `1 0` (no group allowed) |
| `net.ipv4.ping_group_range` (fix) | `0 2147483647` |
| Config file (systemd) | `/etc/sysctl.conf` |
| Docker flag | `--sysctl net.ipv4.ping_group_range="0 2147483647"` |

## Gotchas
- For Docker, the sysctl must be set at container creation. Changing the host's `/etc/sysctl.conf` is not what the page prescribes for containers.
- The `tee -a` command appends to `/etc/sysctl.conf`. Re-running it creates duplicate entries.
- Unprivileged LXC containers will not allow ping through the Connector even with the sysctl change.
- The source text shows the default with mixed quote characters (`"1 0”`). The value is simply `1 0`.

## Related Docs
No related links are given in the source.