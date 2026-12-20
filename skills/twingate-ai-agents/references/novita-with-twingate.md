---
source: https://www.twingate.com/docs/novita-with-twingate
type: docs
fetched: 2026-12-20
source_version: 3279fcbc60562e7c4b5b4c2f29d0ec0237d37136c28a160766041974d940d990
trust: official
---

# Access Private Resources from Novita Sandboxes

## Summary
Connects Novita sandboxes (isolated cloud environments for AI agent code) to Twingate. Each sandbox runs the Twingate Linux Client headless as a Service, so it can reach only the private Resources assigned to that Service. Other sandbox traffic goes to the internet as usual.

## Key Information
- Per-sandbox flow: create the sandbox (SDK or CLI), install the Client, run headless setup with the Service Key on stdin, start the Client, and wait for `twingate status` to print `online`.
- Do this before the agent runs any commands in the sandbox.
- The Python and TypeScript helpers (`connect_to_twingate` / `connectToTwingate`) poll every 5 seconds, up to 24 times. On failure they print the last 50 lines of the `twingate` journal.
- The key is passed only as an env var to the setup command, via `printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless -`.
- The Client installer is downloaded from `https://binaries.twingate.com/client/linux/install.sh` to `/tmp/twingate-install.sh`, then run with `sudo bash`.
- Install timeout: 300 seconds (`timeout=300` in Python, `timeoutMs: 300_000` in TypeScript).

## Prerequisites
- Novita API key in `NOVITA_API_KEY`.
- `novita-sandbox` SDK (Python or TypeScript) or `novita-sandbox-cli`.
- Novita default internet access enabled.
- A Twingate Service with assigned Resources and a Service Key with a reasonable expiration.

## Step-by-Step
1. **Create a Service** in Twingate, assign Resources, and generate a Service Key.
2. **Expose the key** as the `TWINGATE_SERVICE_KEY` env var in your code or shell. Do not use a Novita Secret, because inside the sandbox it is only a placeholder that Novita substitutes into outbound HTTPS headers.
3. **Connect each sandbox:**
   - SDK: create the sandbox, then call the connect helper.
   - CLI: run `novita sandbox create base -d` to get the ID. Then run `novita sandbox exec "$SANDBOX_ID" -- ...` for install, setup (key piped via stdin), `sudo twingate start`, and a status-poll loop.
   - Add `</dev/null` to every CLI exec except the setup one. Otherwise they won't return in shells with open stdin.
4. **Verify** with `twingate resources`, then `curl -sS -o /dev/null -w '%{http_code}' <web Resource URL>`. For non-web Resources such as databases, use a protocol-appropriate client.

## Configuration Values
- `NOVITA_API_KEY`
- `TWINGATE_SERVICE_KEY` (raw JSON from the key file)
- `twingate setup --headless -` (reads key from stdin)
- `sudo twingate start`, `twingate status`, `twingate resources`
- `sudo journalctl -u twingate -n 50 --no-pager`

## Gotchas
- Never run `twingate setup` in Novita templates or snapshots. The key would be baked in and persist after rotation or deletion. The Client also isn't connected during template builds, so builds can't reach private Resources.
- Restricting internet access or setting allow/deny lists can break the install or Client connections. Allow the ports and hosts listed in Endpoint Requirements.
- `Invalid or unreadable service key` in the log means `TWINGATE_SERVICE_KEY` is not the raw JSON key file contents.
- Command timeouts: pass a longer timeout to `commands.run`.
- `novita sandbox exec` hanging means `</dev/null` is missing.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Novita Sandbox overview (https://docs.novita.ai/guides/sandbox-overview)