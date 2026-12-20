---
source: https://www.twingate.com/docs/modal-with-twingate
type: docs
fetched: 2026-12-20
source_version: ff77062f925ba8b63f30891e99f8b1b6e8b5eaf712ea28257fc7cdf07a02a062
trust: official
---

# Access Private Resources from Modal Sandboxes

## Summary
Connects Modal Sandboxes (containers created via the Modal SDK, often to run AI-agent code) to Twingate as a Service. Each sandbox can reach only the Resources assigned to that Service. Modal installs the Twingate Client at image build, and your code runs headless setup, starts the Client, and waits for `online` before running agent commands.

## Key Information
- Sandboxes must use Modal's **VM runtime** (`runtime="vm"`). On gVisor, the Client's TUN mode can't start.
- Flow per sandbox: create sandbox, run `twingate setup --headless -` with the key on stdin, run `twingate service-start`, poll `twingate status` until it prints `online`.
- The example polls every 5 seconds, up to 24 times. On failure it prints the last 50 lines of `/var/log/twingated.log`.
- The key is passed only to the setup command, as a Modal secret exposed as an environment variable during that command.
- Non-Resource traffic goes to the internet as before.

## Prerequisites
- Python `modal` package and a Modal token (`modal token new`, or `MODAL_TOKEN_ID` / `MODAL_TOKEN_SECRET`).
- Modal's default outbound networking (sandboxes can reach any public IP).
- A Twingate Service with assigned Resources and a Service Key.

## Step-by-Step
1. **Create a Service** in Twingate, assign the needed Resources, and generate a Service Key with a reasonable expiration.
2. **Provide the key** to your code as the `TWINGATE_SERVICE_KEY` environment variable (from your secrets store).
3. **Connect each sandbox:**
   - Build an image (`modal.Image.debian_slim()`) with `apt_install("curl", "ca-certificates")`, then `run_commands` that download the installer from `binaries.twingate.com/client/linux/install.sh` to `/tmp`, run it with bash, and remove `/etc/twingate/device_id`.
   - Create `modal.Secret.from_dict({"TWINGATE_SERVICE_KEY": ...})`.
   - Create the sandbox with `modal.Sandbox.create(app=app, image=image, runtime="vm", timeout=3600)`.
   - Call a `connect_to_twingate(sandbox)` helper that runs `printf '%s' "$TWINGATE_SERVICE_KEY" | twingate setup --headless -` (with the secret), then `twingate service-start`, then polls `twingate status`.
4. **Verify:** run `twingate resources`, and `curl -sS -o /dev/null -w '%{http_code}' <web Resource URL>` (expect e.g. `200`). For non-web Resources, use a protocol-appropriate client.

## Configuration Values
- `TWINGATE_SERVICE_KEY`: raw JSON from the key file.
- `runtime="vm"`
- Log file: `/var/log/twingated.log`
- Modal options that may break connectivity: `block_network`, `outbound_policy`, `proxy_traffic_via_sidecar`.

## Gotchas
- Do **not** run `twingate setup` during image build, and do **not** snapshot a connected sandbox. The key would be baked in and persist after rotation or deletion.
- Image-build commands can't reach private Resources because the Client isn't connected yet.
- Restricted networking can break the install or Client connections. Allow the ports in Endpoint Requirements.
- `Failed to initialize Network Manager(TUN device)` means gVisor runtime. Switch to `runtime="vm"`.
- `Invalid or unreadable service key` means `TWINGATE_SERVICE_KEY` isn't the raw JSON.
- Command timeouts: pass a longer `timeout` to `run`.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Modal Sandbox networking (https://modal.com/docs/guide/sandbox-networking)