---
source: https://www.twingate.com/docs/e2b-with-twingate
type: docs
fetched: 2026-12-20
source_version: 2de616737cff3806152f3e6587aa4b73a3bffd22a4440b7ddc984bd00c15ce3e
trust: official
---

# Access Private Resources from E2B Sandboxes

## Summary
Connects E2B sandboxes (isolated cloud Linux VMs) to Twingate so each sandbox acts as a Twingate Service and reaches only the Resources assigned to that Service. Your code creates the sandbox, installs the Twingate Client, runs headless setup with the Service Key via stdin, starts the Client, and waits for `online` status.

## Key Information
- Each sandbox connects as a Service. Non-Twingate traffic goes to the internet as usual.
- Flow per sandbox: create it with the E2B SDK, install the Client, run `twingate setup --headless -` with the key on stdin, run `sudo twingate start`, then poll `twingate status` until it prints `online`.
- The helper function `connect_to_twingate` (Python) or `connectToTwingate` (TypeScript) polls every 5 seconds, up to 24 times. On failure it dumps `sudo journalctl -u twingate -n 50 --no-pager`.
- The key is passed only as an environment variable of the setup command, via `envs`.
- Call the helper after sandbox creation and before sending any agent commands.
- The install runs from `https://binaries.twingate.com/client/linux/install.sh`. The install command uses a 300-second timeout.

## Prerequisites
- `E2B_API_KEY` set in the environment
- The `e2b` SDK (Python or TypeScript)
- E2B default internet access (outbound connections allowed)
- A Twingate Service with assigned Resources and a Service Key

## Steps
1. **Create a Service** in Twingate, assign it Resources, and generate a Service Key with a reasonable expiration.
2. **Provide the key** to your code as the `TWINGATE_SERVICE_KEY` env var from your secrets store. Do not use E2B secrets: inside the sandbox they are only references, and E2B injects the value only into outbound HTTPS requests.
3. **Connect each sandbox** with the helper function (see above).
4. **Verify** by running `twingate resources` in the sandbox, then `curl -sS -o /dev/null -w '%{http_code}' <web Resource URL>`. Expect a code like `200`. For non-web Resources such as databases, use a client for that protocol.

## Optional: Install the Client in an E2B template
- Skips the install on each sandbox, so they come online faster.
- The template build command runs the installer and then `sudo rm -f /etc/twingate/device_id`, so each sandbox gets its own device ID during setup.
- Build the template once as `twingate`. Then remove the install line from the helper and create sandboxes with `Sandbox.create(template="twingate")` (Python) or `Sandbox.create('twingate')` (TypeScript).
- To update the Client, rebuild with `skip_cache=True` (Python) or `skipCache: true` (TypeScript).

## Configuration Values
- `E2B_API_KEY`: read by the E2B SDK
- `TWINGATE_SERVICE_KEY`: raw JSON from the Service Key file
- `twingate setup --headless -`: reads the key from stdin
- `timeout=300` (Python) / `timeoutMs: 300_000` (TypeScript): install timeout

## Gotchas
- Never run `twingate setup` in a template. The Service Key would be saved in the template and keep working after rotation or deletion.
- Commands during a template build cannot reach private Resources, since the Client is not yet connected.
- Disabling internet access, using allow/deny lists, or routing through a proxy (BYOP) can break the install or the Client's connections. Check the Endpoint Requirements for required ports.
- `Invalid or unreadable service key` in the log means `TWINGATE_SERVICE_KEY` is not the raw JSON from the key file.
- Template-based sandboxes run the Client version the template was built with.
- If commands time out, pass a longer timeout to `commands.run`.
- Logs: `sudo journalctl -u twingate`.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- E2B docs (https://docs.e2b.dev)