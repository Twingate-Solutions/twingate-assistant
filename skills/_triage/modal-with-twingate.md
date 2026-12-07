---
source: https://www.twingate.com/docs/modal-with-twingate
type: docs
fetched: 2026-12-06
source_version: 9898a8c531037c31e0e10956403f0b671438c88d3d7b402cd6a46afefae00e6a
trust: official
---

<!-- triage: unassigned -->

# Access Private Resources from Modal Sandboxes

## Summary
Connects Modal Sandboxes to Twingate so an agent running in each sandbox can reach only the private Resources assigned to a Twingate Service. The Twingate Client is installed in the sandbox image, and each sandbox is connected with headless setup using a Service Key before the agent starts.

## Key Information
- Modal Sandboxes run outside your private network, so they can't reach internal services (staging API, internal package registry) by default.
- Each sandbox authenticates as a Twingate **Service** and sees only that Service's Resources.
- Flow per sandbox:
  1. Create the sandbox on Modal's VM runtime (`runtime="vm"`).
  2. Run `twingate setup --headless -` with the key on stdin.
  3. Run `twingate service-start`.
  4. Poll `twingate status` until it prints `online` (example: every 5s, up to 24 tries).
  5. Start the agent.
- Once online, traffic to the Service's Resources goes through Twingate; other traffic goes to the internet as before.
- The Client is installed in the image build via the installer script from binaries.twingate.com (download to a file, then run it; the example then removes `/etc/twingate/device_id`).
- The key is passed only to the setup command, as a Modal secret (`modal.Secret.from_dict`) exposed as an environment variable during that command.

## Prerequisites
- Python `modal` package and a Modal token (`modal token new`, or `MODAL_TOKEN_ID` / `MODAL_TOKEN_SECRET`).
- Modal's default outbound networking (sandboxes can reach any public IP).
- A Twingate Service with assigned Resources and a Service Key.

## Step-by-Step
1. **Create a Service** in Twingate, assign the Resources the agent needs, and generate a Service Key with a reasonable expiration.
2. **Provide the key** to your code as the `TWINGATE_SERVICE_KEY` environment variable (from your secrets store).
3. **Connect each sandbox**: build an image with `modal.Image.debian_slim()`, `apt_install("curl", "ca-certificates")`, and the Client install. Create the sandbox with `runtime="vm"`, then call a `connect_to_twingate(sandbox)` helper that does setup, service-start, and the status poll. On failure it tails `/var/log/twingated.log`. Call it before starting the agent.
4. **Verify** in the sandbox: `twingate resources` lists Resources; `curl` a web Resource URL and expect a status such as `200`. For non-web Resources (e.g., databases), use a protocol-appropriate client.

## Configuration Values
- `TWINGATE_SERVICE_KEY`: raw JSON from the key file.
- `MODAL_TOKEN_ID`, `MODAL_TOKEN_SECRET`
- `runtime="vm"`
- Commands: `twingate setup --headless -`, `twingate service-start`, `twingate status`, `twingate resources`
- Log: `/var/log/twingated.log`
- `run` helper default `timeout=60`; the sandbox in the example uses `timeout=3600`.

## Gotchas
- gVisor runtime: the Client's TUN mode can't start (`Failed to initialize Network Manager(TUN device)`). Use `runtime="vm"`.
- Don't run `twingate setup` during image build, and don't snapshot a connected sandbox. Otherwise the key is stored in the image or snapshot, and sandboxes keep starting with it after rotation or deletion.
- Image-build commands can't reach private Resources, because the Client isn't connected yet.
- `block_network`, `outbound_policy`, or `proxy_traffic_via_sidecar` can break the install or Client connections. Allow the ports and hosts listed in Endpoint Requirements.
- `Invalid or unreadable service key` means `TWINGATE_SERVICE_KEY` isn't the raw JSON.
- Command timeouts: pass a longer `timeout` to `run`.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Modal Sandbox networking (https://modal.com/docs/guide/sandbox-networking)