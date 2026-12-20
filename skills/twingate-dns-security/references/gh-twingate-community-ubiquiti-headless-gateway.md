---
source: https://github.com/Twingate-Community/ubiquiti-headless-gateway
type: github
fetched: 2026-12-20
source_version: 48505939ccbf648040335963761379ffb437f725
trust: community
---

# Twingate Headless Client for Ubiquiti Gateways

## Summary
Deploys a Twingate headless client inside a systemd-nspawn Debian Bookworm container on UniFi OS gateways (UDM Pro, UDM SE, UCG-Max, UXG-Pro, UXG-Max). Devices on a local VLAN reach Twingate-published resources through DNS, with no per-device client. It is the inverse of the Ubiquiti Gateway Connector (Twingate-Community/ubiquiti-gateway-connector on GitHub), which gives remote users access to LAN resources.

## Key Information
- DNS flow: VLAN device (:53) → iptables REDIRECT → bind9 (:5353, in container) → Twingate resolvers (100.95.0.251-254).
- bind9 uses port 5353 to avoid a conflict with UniFi's dnsmasq on port 53.
- The container uses host networking, `Capability=all`, `PrivateUsers=off`, and binds `/dev/net/tun`.
- MASQUERADE on `sdwan0` NATs outbound traffic. A route for 100.95.0.0/24 goes via `sdwan0`.
- A `twingate-routing.service` host service restores iptables rules on boot.
- bind9 only accepts queries from 127.0.0.0/8 and the VLAN subnet.
- Repo contents: `setup.sh`, `uninstall.sh`, LICENSE (MIT).

## Prerequisites
- Ubiquiti gateway running UniFi OS 3.x or later
- SSH root access and internet connectivity on the gateway
- Twingate admin access to create a service account
- A service key JSON file, copied to the gateway (e.g. with `scp` to `/root/`)
- Resources assigned to the service account in the Admin Console (only those are reachable)

## Usage / Step-by-Step
1. In the Admin Console, go to Team > Services, create a service account, generate a key, and download the JSON.
2. Copy the key to the gateway.
3. SSH to the gateway and run `setup.sh` from the repo's `main` branch as root, either interactively or with environment variables set. The README shows this as a curl-piped-to-bash command from raw.githubusercontent.com; see the repo README for the exact command. For non-interactive use, run it through `sudo -E` so variables are preserved.
4. In UniFi Network, create a VLAN (Settings > Networks) using the same subnet given to the script.
5. Assign a WiFi network or switch port to that VLAN.
6. Verify the device gets a VLAN IP and uses the gateway as DNS. Then run `nslookup` on a Twingate resource name and try accessing it.
7. Uninstall with `uninstall.sh` (non-interactive: pass `--force` with `CONTAINER_NAME` set). Afterward, manually remove the VLAN and any firewall rules referencing it.

## Configuration Values
| Variable | Required | Default |
|---|---|---|
| `CONTAINER_NAME` | No | `twingate-headless` |
| `TWINGATE_SERVICE_KEY_FILE` | Yes (prompted if unset) | none |
| `TWINGATE_VLAN_SUBNET` | No | `192.168.4.0/24` |

Key paths: `/data/custom/machines/<name>` (container root), `/etc/systemd/nspawn/<name>.nspawn`, `/data/custom/machines/<name>.env` (VLAN subnet, used for cleanup).

## Gotchas
- The container root password is `twingate`. Change it if the console or SSH is exposed.
- User namespacing is disabled for the Twingate service (`PrivateUsers=no`, `DynamicUser=no`), so it runs as real root in the container.
- debootstrap can take 10+ minutes (~400MB download) on slow eMMC. This happens once.
- Without `sudo -E`, environment variables are not passed to the script.
- If DNS resolves but connections fail, check firewall rules and the service account's resource assignments.
- If `sdwan0` never appears, check the service key (invalid, expired, or revoked), outbound HTTPS (443) and UDP, and that `/dev/net/tun` exists.
- Useful commands: `machinectl status|shell|start|stop twingate-headless`, and `journalctl -u twingate` or `-u named` run inside the container.

## Related Docs
- Ubiquiti Gateway Connector (Twingate-Community/ubiquiti-gateway-connector)
- Twingate Documentation (https://docs.twingate.com)
- Twingate Subreddit (https://www.reddit.com/r/Twingate/)
- GitHub Issues (https://github.com/Twingate-Community/ubiquiti-headless-gateway/issues)