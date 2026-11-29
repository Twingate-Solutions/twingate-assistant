---
source: https://www.twingate.com/docs/e2b-with-twingate
type: docs
fetched: 2026-11-29
source_version: c21bb1654186a9a8ca761abf8f7685401513c926285ebd0f584642d9da1ec771
trust: official
---

<!-- triage: unassigned -->

# Access Private Resources from E2B Sandboxes

## Summary
Connects E2B sandboxes (isolated cloud Linux VMs) to Twingate so each sandbox's agent can reach only the private Resources assigned to a Twingate Service. Your code creates the sandbox, installs the Twingate Client, runs headless setup with the Service Key via stdin, starts the Client, and waits for `online` before launching the agent.

## Key Information
- Each sandbox authenticates as a Twingate **Service**, with access limited to that Service's Resources.
- Only traffic to the Service's Resources goes through Twingate; other traffic goes to the internet as usual.
- The `connect_to_twingate` helper (Python/TypeScript) does the following:
  - Installs the Client.
  - Runs `twingate setup --headless -` with the key on stdin.
  - Runs `sudo twingate start`.
  - Polls `twingate status` every 5 seconds, up to 24 times, for `online`.
  - On failure, prints the last 50 lines of `journalctl`.
- The key is passed only to the setup command as a command-scoped environment variable.
- The install script comes from `binaries.twingate.com/client/linux/install.sh`. The page downloads it to `/tmp` and then runs it with `sudo bash`.

## Prerequisites
- `E2B_API_KEY` set in the environment.
- E2B SDK (`e2b`) for Python or TypeScript.
- E2B default internet access (outbound connections allowed).

## Step-by-Step
1. **Create a Service** in Twingate, assign it the needed Resources, and generate a Service Key with a reasonable expiration.
2. **Expose the key** to your code as the `TWINGATE_SERVICE_KEY` environment variable, kept in your own secrets store.
3. **Connect each sandbox:** after `Sandbox.create()` and before starting the agent, call `connect_to_twingate(sandbox)`.
4. **Verify** in the sandbox:
   - `twingate resources` lists the Service's Resources.
   - `curl -sS -o /dev/null -w '%{http_code}' <resource-url>` returns a status such as `200`.
   - For non-web Resources such as databases, use a client for that protocol.

## Configuration Values
- `E2B_API_KEY`: read by the E2B SDK.
- `TWINGATE_SERVICE_KEY`: raw JSON contents of the Service Key file.
- `twingate setup --headless -`: reads the key from stdin.
- Install command timeout: 300 s (`timeout=300` in Python, `timeoutMs: 300_000` in TypeScript).
- Diagnostics: `sudo journalctl -u twingate -n 50 --no-pager`.

## Gotchas
- **Don't use E2B secrets** for the key. Inside the sandbox they are references, and E2B injects the value only into outbound HTTPS requests.
- **Keep `twingate setup` out of E2B templates.** The key would be baked into the template, and sandboxes would keep using it after rotation or deletion. Template builds also can't reach private Resources because the Client isn't connected yet.
- Disabling internet access, using allow/deny lists, or using a BYOP proxy can break the install or Client connections. Check the ports in Endpoint Requirements.
- `Invalid or unreadable service key` means `TWINGATE_SERVICE_KEY` isn't the raw JSON from the key file.
- Command timeouts: pass a longer timeout to `commands.run`.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Create a New Service (https://www.twingate.com/docs/services#create-a-new-service)
- Service Key lifecycle (https://www.twingate.com/docs/services#service-key-lifecycle)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Linux Headless troubleshooting (https://www.twingate.com/docs/linux-headless#troubleshooting)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- E2B docs (https://docs.e2b.dev)
- E2B internet access (https://docs.e2b.dev/network/internet-access)