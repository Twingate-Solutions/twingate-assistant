---
source: https://www.twingate.com/docs/novita-with-twingate
type: docs
fetched: 2026-12-16
source_version: 29e38b21bfa2464a79c354c970601377ef525f1b986b8d72f7a560836d537be3
trust: official
---

# Access Private Resources from Novita Sandboxes

## Summary
Connects Novita sandboxes to Twingate as a Service, so each sandbox reaches only the Resources assigned to that Service. Your code creates the sandbox, installs the Client, runs headless setup with the key on stdin, and waits for `online` before the agent sends commands.

## Key Information
- The page has `connect_to_twingate` (Python) and `connectToTwingate` (TypeScript) helpers, plus CLI steps. They poll `twingate status` every 5 seconds, up to 24 times.
- The key is passed only to the setup command, as a command-scoped environment variable.
- Only traffic to the Service's Resources goes through Twingate; other traffic goes to the internet as before.

## Prerequisites
- `NOVITA_API_KEY`, and the `novita-sandbox` SDK or the `novita-sandbox-cli` CLI.
- Novita's default internet access.

## Step-by-Step
1. Create a Service, assign Resources, and generate a Service Key with a reasonable expiration.
2. Give your code the key as `TWINGATE_SERVICE_KEY` from your own secret store.
3. In each new sandbox, before any agent command, install the Client from binaries.twingate.com (300-second timeout), then:
   ```bash
   printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless -
   sudo twingate start
   ```
4. Verify with `twingate resources` and `curl` to a web Resource.

## Gotchas
- **Don't use a Novita Secret for the key.** Inside the sandbox it is a placeholder; the value is added only to outbound HTTPS request headers.
- Keep `twingate setup` out of templates and snapshots, or the key is saved in them. Template builds also can't reach private Resources.
- `novita sandbox exec` waits for stdin to end. Add `</dev/null` to every command except the one that pipes in the key, or it won't return in a coding agent's shell.
- Turning off internet access or using allow/deny lists can break the install or connections.
- `Invalid or unreadable service key`: the value must be the raw JSON from the key file.
- Command timeouts: pass a longer timeout to `commands.run`.
- Log: `sudo journalctl -u twingate`.

## Related Docs
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Novita internet access (https://docs.novita.ai/guides/sandbox-internet-access)
