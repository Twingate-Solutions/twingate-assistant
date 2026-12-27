---
source: https://www.twingate.com/docs/devin-with-twingate
type: docs
fetched: 2026-12-27
source_version: 7fc4956b0bf2eb01afe057c914c76e60479d32fb778c965dde37cb793a081c6c
trust: official
---

# Access Private Resources from Devin Sessions

## Summary
Cloud Devin sessions run on a Linux VM outside your private network. This setup installs the Twingate Client in the VM snapshot and connects each session as a Twingate Service, so Devin can reach only the Resources assigned to that Service. It does not cover Devin Outposts or the Devin CLI.

## Key Information
- Two stages: the **snapshot build** runs the blueprint's `initialize` steps (installs the Client). Each **session** then follows the blueprint's `twingate` `knowledge` entry, which sets up and starts the Client with the Service Key.
- Devin treats `knowledge` as instructions and does not run it automatically.
- Only Resource traffic goes through Twingate. Other traffic goes to the internet as before.
- Devin binds secrets as environment variables only to the commands that need them. This is why the knowledge entry names the secret.
- Outposts: install the Client per Linux Headless Mode. Devin CLI uses the Twingate Client on your device.

## Prerequisites
- A Devin organization with your repository added to its environment.
- Sessions and snapshot builds with **no network policy** in their security profile (or a policy that allows the Client install and Twingate connections).

## Step-by-Step
1. **Create a Service** in Twingate, assign it the needed Resources, and generate a Service Key with a reasonable expiration.
2. **Store the key** as a repository secret named `TWINGATE_SERVICE_KEY` in the blueprint's Secrets tab. The value is the raw JSON from the key file. An organization secret works for multiple repositories, but don't keep the same name in both scopes.
3. **Edit the blueprint** (add after any existing entries):
   - `initialize` step "Install the Twingate Client": run the official install script from `binaries.twingate.com/client/linux/install.sh` (see the Linux Headless Mode page for the exact install command).
   - `knowledge` entry named `twingate`, instructing Devin at session start, and whenever `twingate status` doesn't print `online`, to run with the secret bound:
     `printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless - && sudo twingate start`
   - Save in the Devin app, or commit as `.devin/blueprint.yaml` and sync. Saving triggers a new build.
4. **Verify** in a session: run `twingate status` (expect `online`), `twingate resources`, and `curl -sS -o /dev/null -w '%{http_code}\n' <web Resource URL>` (expect e.g. `200`). For non-web Resources, use a protocol-appropriate client.

## Configuration Values
- Secret: `TWINGATE_SERVICE_KEY` (raw JSON Service Key)
- Blueprint file: `.devin/blueprint.yaml`
- Blueprint sections: `initialize`, `knowledge` (entry name `twingate`)
- Commands: `twingate setup --headless -`, `twingate start`, `twingate status`, `twingate resources`
- Logs: `sudo journalctl -u twingate`

## Gotchas
- The Client isn't connected during the build, so private Resources (e.g. an internal package registry) can't be used in `initialize` steps.
- Never put `twingate setup` or `twingate start` in `initialize` or `maintenance`; the key would be saved in the snapshot and persist after you rotate or delete the secret.
- Duplicate secret names across repository and organization scopes may cause the wrong key to be used.
- Sessions may use Relays instead of peer-to-peer connections.
- After a session wakes from sleep, `twingate status` may print `not-running`; have Devin rerun the knowledge-entry command.
- If `twingate` isn't installed, check the latest build status. A failed blueprint gives a `Partial` build and its steps didn't run.
- Empty-key failure: confirm the secret is bound to the command and available in that repository.
- `Invalid or unreadable service key`: confirm the value is raw JSON and no same-named org secret exists.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Devin VPN configuration (https://docs.devin.ai/onboard-devin/vpn)