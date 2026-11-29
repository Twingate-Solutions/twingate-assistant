---
source: https://www.twingate.com/docs/coding-agents-with-twingate
type: docs
fetched: 2026-11-29
source_version: 1ffaea3b20e92d583ecb9b88a09dcd24da38d0c075bf0ef08286dc5715d7386d
trust: official
---

<!-- triage: unassigned -->

# Access Private Resources from Coding Agent Sandboxes

## Summary
Explains how to connect a coding agent's sandbox (Linux VM or container outside the private network) to Twingate as a Service, so the agent reaches only the private Resources assigned to that Service. It works on any platform that can store a secret and run a command at sandbox start. Agents running on a developer's device should use the regular Twingate Client instead.

## Key Information
- Sandbox lifecycle: an optional build stage (installs tools, saves image/snapshot) and a start stage (runs on each boot). With no build stage, everything happens at start.
- Order: install Client → run connect commands with the Service Key → start the agent.
- Only Resource traffic goes through Twingate; other traffic goes to the internet as before.
- If your platform has its own guide, use that. Guides are listed on the Coding Agents use case page (https://www.twingate.com/docs/coding-agents-use-case#guides-for-using-twingate-with-coding-agents). Daytona's guide has Python/TypeScript SDK examples (https://www.twingate.com/docs/daytona-with-twingate#step-3-connect-each-sandbox).
- Sandboxes may connect via Relays rather than peer-to-peer.

## Prerequisites
- Supported Linux distribution (https://www.twingate.com/docs/linux-headless#supported-distributions), with root or passwordless `sudo`.
- Outbound access to hosts/ports in Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements).
- Secret store that exposes secrets to sandbox commands as environment variables.
- A place to run a command at each sandbox start, before the agent runs.

## Step-by-Step
1. **Create a Service** (https://www.twingate.com/docs/services#create-a-new-service): assign needed Resources, generate a Service Key with a reasonable expiration. Use a separate key per agent platform so keys can be revoked independently.
2. **Store the key** as `TWINGATE_SERVICE_KEY` (raw JSON from the key file) with the narrowest scope possible (e.g., one repo or environment).
3. **Install the Client** (build stage if available, otherwise before connecting) using Twingate's official install script from binaries.twingate.com. The exact command is on the source page (https://www.twingate.com/docs/coding-agents-with-twingate).
4. **Connect at each start**, before the agent runs:
   ```
   printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless -
   sudo twingate start
   ```
   With an SDK, use its command API.
5. **Verify** in a new sandbox:
   ```
   twingate status
   twingate resources
   curl -sS -o /dev/null -w '%{http_code}\n' https://staging.internal.example.com
   ```
   Expect `online`, the Resource list, and an HTTP status like `200`. Replace the URL with a web Resource. For non-web Resources (e.g., databases), use a protocol-specific client.

## Configuration Values
- Env var: `TWINGATE_SERVICE_KEY`
- Commands: `twingate setup --headless -`, `twingate start`, `twingate service-start` (no systemd), `twingate status`, `twingate resources`
- Logs: `sudo journalctl -u twingate` (systemd) or `/var/log/twingated.log`

## Gotchas
- Never run `twingate setup` in the build stage: the key would be baked into the image and persist after rotation or deletion of the secret.
- The Client is not connected during build, so build steps can't reach private Resources (e.g., internal package registries).
- Some platforms pass a placeholder instead of the real secret value (works only for outbound requests); verify the real value reaches the command.
- Allow lists, block-all settings, or mandatory proxies can break install or connections.
- Some platforms reuse the last successful build after a failed build, so `twingate` may be missing.
- `twingate status` showing `not-running` after sleep/stop/restart: rerun the connect commands.
- Empty key error: check secret scope and variable name.
- `Invalid or unreadable service key`: value must be raw JSON, not a placeholder.
- No systemd (`/run/systemd/system` missing): use `sudo twingate service-start` instead of `start`.
- No `/dev/net/tun` or `NET_ADMIN`: use userspace networking mode (https://www.twingate.com/docs/linux-userspace-networking). It runs as an HTTP proxy, so only HTTP/HTTPS requests sent to the proxy reach Resources.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Understanding Relays (https://www.twingate.com/docs/understanding-relays)