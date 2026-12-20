---
source: https://www.twingate.com/docs/boxlite-with-twingate
type: docs
fetched: 2026-12-20
source_version: a1d990eb54069155cb0a87377d10fafa76517aeb8eaa30ecfd077041000815c3
trust: official
---

# Access Private Resources from BoxLite Cloud Boxes

## Summary
BoxLite Cloud boxes (microVMs running AI agent code) run outside your private network. Installing the Twingate Linux Client in each box as a headless Service lets the box reach only the Resources assigned to that Service, while other traffic goes to the internet as usual.

## Key Information
- Each box connects as a Twingate Service using a Service Key.
- Boxes must be created as **privileged**, or the Client can't create its network interface (even after `mknod`).
- Boxes start without `/dev/net/tun`, so it must be created manually.
- Boxes don't run systemd, so use `twingate service-start` instead of `twingate start`.
- Do the setup before the agent runs any commands in the box.
- Client log: `/var/log/twingated.log` in the box.

## Prerequisites
- BoxLite Cloud API key in `BOXLITE_API_KEY`. The CLI also needs `BOXLITE_REST_URL=https://api.boxlite.ai`.
- BoxLite Python SDK (`boxlite`) or a CLI with the `boxlite api` command (older versions lack it).
- Privileged boxes enabled for your BoxLite org (ask BoxLite if unsure).
- Default BoxLite outbound network access.

## Step-by-Step
1. **Create a Service** in Twingate, assign Resources, and generate a Service Key with a reasonable expiration.
2. **Expose the key** as the `TWINGATE_SERVICE_KEY` environment variable (raw JSON from the key file). Do not store it as a BoxLite Secret, because inside the box that is only a placeholder.
3. **Connect each box** (the example image is `ghcr.io/boxlite-ai/boxlite-agent-base:v0.1.0`, created with `privileged: true`):
   - `sudo mkdir -p /dev/net && sudo mknod /dev/net/tun c 10 200`
   - Download the installer from `https://binaries.twingate.com/client/linux/install.sh` to `/tmp/twingate-install.sh`, then run it with `sudo bash`.
   - Pipe the key on stdin: `printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless -` (with the CLI, use `boxlite exec -i`).
   - `sudo twingate service-start`
   - Poll `twingate status` every 5 seconds, up to 24 times, until it prints `online`.
4. **Verify**: `twingate resources`, then `curl -sS -o /dev/null -w '%{http_code}' <web Resource URL>`. For non-web Resources such as databases, use a protocol-specific client.

The Python flow uses `Boxlite.rest(BoxliteRestOptions(...))`, `BoxOptions(advanced=AdvancedBoxOptions(privileged=True))`, and a `connect_to_twingate(box)` helper. The CLI flow creates the box with `boxlite api POST /boxes -i -`.

## Configuration Values
- `BOXLITE_API_KEY`, `BOXLITE_REST_URL`, `TWINGATE_SERVICE_KEY`
- `privileged` box option; `auto_stop` option to prevent idle stops
- `twingate setup --headless -`, `twingate service-start`, `twingate status`, `twingate resources`

## Gotchas
- BoxLite stops boxes after 15 idle minutes. A restarted box keeps the Client and key but loses `/dev/net/tun` and the running Client. Reconnect with:
  `sudo twingate stop; sudo mkdir -p /dev/net; [ -e /dev/net/tun ] || sudo mknod /dev/net/tun c 10 200; sudo twingate service-start`
  (`twingate stop` may print `Error stopping Twingate` if the Client isn't running; this is harmless.)
- Don't run `twingate setup` before creating checkpoints or custom images, or the key gets baked in and persists after rotation or deletion.
- Disabling outbound access or using an allow list can break install or connectivity. Hosts outside an allow list resolve to `0.0.0.0`.
- `Invalid or unreadable service key` in the log means `TWINGATE_SERVICE_KEY` is not the raw JSON.
- `not-running` after a restart means you must recreate the TUN device and restart the Client.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- BoxLite Network access (https://docs.boxlite.ai/manage-sandbox/network-access)