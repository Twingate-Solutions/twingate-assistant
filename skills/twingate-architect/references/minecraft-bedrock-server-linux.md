---
source: https://www.twingate.com/docs/minecraft-bedrock-server-linux
type: docs
fetched: 2026-12-20
source_version: 6a9eff16671620e236dc0fad2dbeba01f055e2e497264edd57935dc5e2c528a6
trust: official
---

# Minecraft Bedrock Server with Twingate (Linux)

## Summary
Guide to hosting a private Minecraft Bedrock Dedicated Server on bare-metal x86_64 Linux and exposing it only through Twingate. The Twingate Connector runs on the same host and makes an outbound connection to Twingate Cloud, so no router port forwarding is needed. Players install the Twingate Client and join using the server's private IP.

## Key Information
- Bedrock uses **UDP 19132**. A TCP Resource causes "Unable to connect to world."
- Console players (Xbox, PlayStation, Switch) cannot use Twingate. They can connect only from the same local network, without Twingate.
- Supported clients: Windows, iOS, Android, ChromeOS.
- Tested on Ubuntu 22.04, Ubuntu 24.04, and Debian 12.
- The Twingate Client must stay connected during play.
- Access is managed with Twingate Groups instead of a server allowlist. Removing a user from the Group revokes access immediately.

## Prerequisites
- x86_64 Linux machine with at least 1 GB RAM, 2 CPU cores, and 10 GB disk. The Connector adds under 256 MB RAM.
- A Twingate account with Admin Console access.
- SSH or terminal access to the machine.
- ARM hosts (Raspberry Pi, Apple Silicon) are not supported by this native install. Use the Docker-based Bedrock guide, which bundles box64 emulation.

## Step-by-Step
1. **Admin Console:** Create a Remote Network, add a Connector, select Linux, and generate the Access and Refresh Tokens. Each Connector needs its own token set.
2. **Create the user and directory:**
   - `sudo useradd -r -m -d /opt/minecraft-bedrock -s /bin/bash minecraft`
   - `sudo mkdir -p /opt/minecraft-bedrock/server`
   - `sudo chown -R minecraft:minecraft /opt/minecraft-bedrock`
3. **Install dependencies:** `sudo apt install -y curl unzip libcurl4 openssl`
4. **Download the server:** Get the current "Ubuntu (Linux)" link from the Bedrock server download page on minecraft.net. The URL changes per release. Download it as the `minecraft` user into `/opt/minecraft-bedrock/server`, then unzip it. Downloading implies accepting the Minecraft EULA.
5. **Edit `server.properties`** as needed.
6. **Create `/etc/systemd/system/minecraft-bedrock.service`:**
   - User/Group `minecraft`
   - WorkingDirectory `/opt/minecraft-bedrock/server`
   - ExecStart `/opt/minecraft-bedrock/server/bedrock_server`
   - `Restart=on-failure`
   - `Environment=LD_LIBRARY_PATH=/opt/minecraft-bedrock/server`
7. **Start the service:** `sudo systemctl daemon-reload && sudo systemctl enable --now minecraft-bedrock`. Wait for "Server started." in `journalctl -u minecraft-bedrock -f`.
8. **Install the Connector:** Run the setup script from binaries.twingate.com/connector/setup.sh with the three environment variables below. The official guide pipes it to bash, but you can download it first and review it before running. Verify with `systemctl status twingate-connector`. The Controller and Relay should both show Connected in the Admin Console.
9. **Get the private IP:** `hostname -I | awk '{print $1}'`
10. **Create the Resource:** Name it "Bedrock Server", use the private IP as the address, set the protocol to UDP 19132, and assign a Group.
11. **Players:** Install the Twingate Client, sign in to `yournetwork.twingate.com`, then in Minecraft go to Play > Servers > Add Server and enter the private IP and port 19132.
12. **Restrict access:** Invite users under Team, create a "Minecraft Players" Group, assign it to the Resource, and remove the Everyone Group.

## Configuration Values
- Connector variables: `TWINGATE_ACCESS_TOKEN`, `TWINGATE_REFRESH_TOKEN`, `TWINGATE_NETWORK`
- `server.properties` (`/opt/minecraft-bedrock/server/server.properties`):

| Property | Default |
|---|---|
| `server-name` | Dedicated Server |
| `server-port` | 19132 |
| `gamemode` | survival |
| `difficulty` | easy |
| `max-players` | 10 |
| `allow-cheats` | false |
| `level-seed` | empty |
| `level-name` | Bedrock level |
| `view-distance` | 32 |
| `tick-distance` | 4 (range 4-12) |
| `online-mode` | true |

- Restart after changes: `sudo systemctl restart minecraft-bedrock`

## Gotchas
- A TCP Resource, or a wrong IP or port, produces "Unable to connect to world." Also check that the player is in the right Group.
- "Cannot bind to port": find the conflicting process with `sudo ss -ulpn | grep 19132`.
- Permission errors: re-run `chown -R minecraft:minecraft /opt/minecraft-bedrock`.
- Missing `.so` files: `sudo apt install --reinstall libcurl4 openssl`.
- Connector offline: verify the tokens and network name, confirm outbound internet access, and check `journalctl -u twingate-connector -n 100`.
- Architecture errors in the logs mean the host is ARM.

## Related Docs
- Docker-based Bedrock guide (https://www.twingate.com/docs/minecraft-bedrock-server)
- Minecraft Java Edition guide (https://www.twingate.com/docs/minecraft-server)
- All Minecraft guides (https://www.twingate.com/docs/minecraft-guides)
- Resources (https://www.twingate.com/docs/resources)
- Security Policies (https://www.twingate.com/docs/security-policies)
- Deploy a Second Connector (https://www.twingate.com/docs/deploy-connector-with-docker-compose)
- Protect Your Home Lab (https://www.twingate.com/docs/homelab-step-by-step)