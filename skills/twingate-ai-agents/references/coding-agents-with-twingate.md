---
source: https://www.twingate.com/docs/coding-agents-with-twingate
type: docs
fetched: 2026-12-20
source_version: b78cf21b1cda0993d1aaca1c210aab02d47eedfd637e6ff9cffb081d2659eb9c
trust: official
---

# Access Private Resources from Coding Agent Sandboxes

## Summary
Connects coding agent sandboxes (Linux VMs or containers outside your private network) to Twingate as a Service, so each sandbox reaches only the private Resources assigned to that Service. It works on any platform that can store a secret and run a command each time a sandbox starts. Agents running on a developer's device can use the normal Twingate Client instead.

## Key Information
- Platforms usually have a build stage (install tools, save image/snapshot) and a start stage (runs on each boot). Without a build stage, everything happens at start.
- Flow: install the Client (build or start), run connect commands at start, then start the agent.
- Once the Client is online, only Service Resource traffic goes through Twingate; other traffic goes to the internet as before.
- If your platform has its own guide, use it. Guides are listed on the Coding Agents use case page (https://www.twingate.com/docs/coding-agents-use-case#guides-for-using-twingate-with-coding-agents). A Daytona example is at https://www.twingate.com/docs/daytona-with-twingate#step-3-connect-each-sandbox.

## Prerequisites
- Supported Linux distribution (https://www.twingate.com/docs/linux-headless#supported-distributions), with root or passwordless `sudo`.
- Outbound access to the hosts and ports in Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements).
- A secret store that exposes secrets as environment variables.
- A hook to run commands at each sandbox start, before the agent runs.

## Step-by-Step
1. **Create a Service** (https://www.twingate.com/docs/services#create-a-new-service): assign the needed Resources and generate a Service Key with a reasonable expiration. Use a separate key per agent platform so keys can be revoked independently.
2. **Store the key** as `TWINGATE_SERVICE_KEY` (raw JSON from the key file) with the narrowest scope possible.
3. **Install the Client** (build stage if available, otherwise before connecting). Use the official installer from binaries.twingate.com, as documented on the Linux Headless Mode page (https://www.twingate.com/docs/linux-headless#installing-the-linux-client-as-a-systemd-service).
4. **Connect at each start:**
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
   Expect `online`, the Service's Resource list, and an HTTP status such as `200`. Replace the URL with a web Resource. For non-web Resources, use a protocol-appropriate client.

## Configuration Values
- `TWINGATE_SERVICE_KEY`: raw Service Key JSON.
- `twingate setup --headless -`: reads the key from stdin.
- Logs: `sudo journalctl -u twingate` (systemd) or `/var/log/twingated.log`.

## Gotchas
- Never run `twingate setup` in the build stage: the key would be baked into the image and persist after rotation or deletion.
- The Client isn't connected during build, so build steps can't reach private Resources (e.g. an internal registry).
- Some platforms pass a placeholder instead of the real secret, which only works for outbound requests.
- Allow lists, block-all settings, or mandatory proxies can break install or connection.
- Failed builds may leave platforms starting from the last successful build.
- `not-running` after sleep/stop/restart: rerun the connect commands.
- No systemd (no `/run/systemd/system`): use `sudo twingate service-start` instead of `sudo twingate start`.
- No `/dev/net/tun` or `NET_ADMIN`: use userspace networking mode (https://www.twingate.com/docs/linux-userspace-networking), which acts as an HTTP proxy (HTTP/HTTPS only).
- `Invalid or unreadable service key`: the value isn't raw JSON or is a placeholder.
- Containers may inherit the host's Twingate DNS servers if the host Client is online; stop the host Client or use a different host.
- Sandboxes may use Relays (https://www.twingate.com/docs/understanding-relays) rather than peer-to-peer (https://www.twingate.com/docs/peer-to-peer-communication-in-twingate).

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless), including its troubleshooting section (https://www.twingate.com/docs/linux-headless#troubleshooting)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)