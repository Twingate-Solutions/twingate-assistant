---
source: https://www.twingate.com/docs/daytona-with-twingate
type: docs
fetched: 2026-12-20
source_version: 8778edf8c888a1f71e8930a789826cb72cff3a044497b1c260b3800ddfc2eb0c
trust: official
---

# Access Private Resources from Daytona Sandboxes

## Summary
Each Daytona sandbox connects to Twingate as a Service and can reach only the Resources assigned to that Service (e.g., a staging API or internal package registry). Your code creates the sandbox with the Daytona SDK, installs the Twingate Client, performs headless setup with a Service Key, then waits for `twingate status` to print `online`. Only connections to those Resources go through Twingate; other traffic goes to the internet as before.

## Key Information
- One Service per agent/sandbox set; Resources assigned to the Service define reachability.
- Setup must finish before the agent runs commands in the sandbox.
- Examples are provided in Python (`daytona`) and TypeScript (`@daytona/sdk`).
- Sandboxes may use Relays instead of peer-to-peer connections, which can add latency.
- Client log: `/var/log/twingated.log` in the sandbox.

## Prerequisites
- Daytona organization on Tier 3 or higher, with the default network policy (full internet on Tier 3/4).
- Daytona API key in `DAYTONA_API_KEY`.
- Daytona SDK for Python or TypeScript.
- A Twingate Service with assigned Resources and a Service Key.

## Step-by-Step
1. **Create a Service** in Twingate, assign Resources, and generate a Service Key with a reasonable expiration.
2. **Store the key** in your secrets store and expose it as `TWINGATE_SERVICE_KEY`.
3. **Connect each sandbox** (`connect_to_twingate` / `connectToTwingate`), called after creating the sandbox:
   - Download the installer from `binaries.twingate.com` (`/client/linux/install.sh`) to `/tmp/twingate-install.sh` and run it with sudo. The page's example does this in two steps (download, then run), with a 300s timeout.
   - Upload the key to `/tmp/service_key.json`.
   - Run `sudo twingate setup --headless /tmp/service_key.json`.
   - Always delete the key file afterward (`rm -f`, in a finally block).
   - Run `sudo twingate service-start`.
   - Poll `twingate status` every 5 seconds, up to 24 times, until it prints `online`; on failure, tail the last 50 lines of `/var/log/twingated.log`.
4. **Verify**: run `twingate resources`, then curl a web Resource URL and expect an HTTP status such as `200`. For non-web Resources (e.g., a database), use a protocol-specific client.

## Configuration Values
- `DAYTONA_API_KEY`: read by the Daytona SDK.
- `TWINGATE_SERVICE_KEY`: the Service Key contents.
- Commands: `twingate setup --headless`, `twingate service-start`, `twingate status`, `twingate resources`.
- Daytona settings that can block traffic: `networkAllowList`, `domainAllowList`, `networkBlockAll`.
- Default exec timeout in the helper is 60s; the install uses 300s.

## Gotchas
- Tier 1/2 orgs lack the internet access needed for install and Client connections; move to Tier 3+.
- On Tier 3/4, an allow list or `networkBlockAll` can block the install or Client. Required ports are listed in Endpoint Requirements.
- A Daytona secret won't work for the key: inside the sandbox it is a placeholder, which causes `Invalid service key` in the log.
- If `twingate status` shows `not-running` after a sandbox stops and restarts, run `sudo twingate service-start`; no repeat setup needed.
- For command timeouts, pass a longer timeout to `run`.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless), including its Troubleshooting section (https://www.twingate.com/docs/linux-headless#troubleshooting)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Understanding Relays (https://www.twingate.com/docs/understanding-relays)
- Peer-to-peer communication (https://www.twingate.com/docs/peer-to-peer-communication-in-twingate)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Daytona's Twingate guide (https://www.daytona.io/docs/en/vpn-connections#twingate)