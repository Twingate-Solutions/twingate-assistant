---
source: https://help.twingate.com/articles/8310367817-linux-nixos-twingate-not-detecting-firewall-on-nixos
type: help
fetched: 2026-11-29
source_version: 30869eb14b1ab402d4f22abc714c932576d41524d961eb59ab53cb69e66f67de
trust: official
---

# [Linux - NixOS] Twingate not detecting firewall on NixOS

## Summary
On NixOS, the Twingate Client does not detect a firewall when rules are configured through `networking.firewall`. Although that module uses `iptables` underneath, the Client can't detect it. The fix is to disable `networking.firewall` and manage `iptables` directly so that the device posture firewall requirements are met.

## Key Information
- **Applies to:** Twingate Client on Linux (NixOS)
- **Cause:** The NixOS `networking.firewall` module uses `iptables` as its backend (a firewall the Client supports), but the Client can't detect the rules it creates.
- **Solution:** Meet the Client's `iptables` firewall requirements for device posture checks.

## Prerequisites
- NixOS with the Twingate Client installed
- `iptables` installed
- Ability to change the firewall configuration on the device
- A controlled test environment, so that changes don't lock you out

## Step-by-Step
The page lists requirements rather than detailed commands:
1. Disable `networking.firewall`.
2. Install `iptables`.
3. Set the `INPUT` chain's default policy to `DROP`.
4. Allow essential traffic (e.g., SSH, DNS) explicitly before applying the restrictive default policy.

## Configuration Values
| Setting | Required value |
|---|---|
| `networking.firewall` | Disabled |
| `iptables` | Installed |
| `INPUT` chain default policy | `DROP` |

## Gotchas
- **Warning from the page:** Review your organization's security policies and test in a controlled environment before changing firewall rules.
- A restrictive default policy can block legitimate traffic, including SSH and DNS. Explicitly allow essential traffic first.
- Because `networking.firewall` must be disabled, any rules you currently manage through it need to be recreated directly in `iptables`. The page doesn't cover how to do this on NixOS.

## Related Docs
- iptables documentation: https://linux.die.net/man/8/iptables
- `man iptables` (local manual page)