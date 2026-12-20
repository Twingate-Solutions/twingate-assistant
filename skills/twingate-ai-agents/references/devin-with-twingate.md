---
source: https://www.twingate.com/docs/devin-with-twingate
type: docs
fetched: 2026-12-20
source_version: 92e9f3187864eb51f0f20042be5842b37979a95089cd4a48b4862029e5b3e977
trust: official
---

# Access Private Resources from Devin Sessions

## Summary
Each cloud Devin session runs on a Linux VM outside your private network. By installing the Twingate Linux Client in the blueprint and starting it with a Service Key at session start, the VM connects as a Twingate Service and can reach only the Resources assigned to that Service. Other traffic goes to the internet as usual.

## Key Information
- Applies to cloud Devin sessions only. It does not cover Devin Outposts (use [Linux Headless Mode](https://www.twingate.com/docs/linux-headless)) or the Devin CLI (uses the Client on your device).
- Two stages:
  - **Snapshot build:** the blueprint's `initialize` steps install the Client.
  - **Session start:** Devin follows the blueprint's `twingate` knowledge entry, which sets up and starts the Client with the Service Key.
- Devin treats `knowledge` as instructions and does not run it automatically. The entry must tell Devin to run the command.
- Devin binds secrets as environment variables only to the commands that need them. This is why the knowledge entry names the secret.

## Prerequisites
- A Devin organization with your repository added to its environment.
- Sessions and snapshot builds with **no network policy** in their security profile.
- A Twingate Service with assigned Resources and a Service Key.

## Step-by-Step
1. **Create a Service** in Twingate, assign the needed Resources, and generate a Service Key with a reasonable expiration.
2. **Store the key** as a repository secret in the blueprint's Secrets tab. Name it `TWINGATE_SERVICE_KEY` and use the raw JSON from the key file as the value. An organization secret works for multiple repositories.
3. **Edit the blueprint** (add after any existing steps):
   - `initialize` step "Install the Twingate Client": download and run the installer from `binaries.twingate.com/client/linux/install.sh` (see the Linux Headless Mode page for the exact install command).
   - `knowledge` entry named `twingate`: instruct Devin, at session start and whenever `twingate status` isn't `online`, to run the following with `TWINGATE_SERVICE_KEY` bound:
     `printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless - && sudo twingate start`
   - Save in the Devin app, or commit as `.devin/blueprint.yaml` and sync. Saving starts a new build.
4. **Verify** in a session: run `twingate status` (expect `online`), `twingate resources`, and `curl -sS -o /dev/null -w '%{http_code}\n' <web Resource URL>`. For non-web Resources, use a protocol-specific client.

## Configuration Values
- Secret: `TWINGATE_SERVICE_KEY` (raw JSON key)
- Blueprint file: `.devin/blueprint.yaml`
- Logs: `sudo journalctl -u twingate`
- Other `twingate setup` options (e.g. log level): see Linux Headless Mode.

## Gotchas
- The Client isn't connected during the build, so `initialize` steps can't use private Resources (e.g. an internal package registry).
- Never put `twingate setup` or `twingate start` in `initialize` or `maintenance`. The Service Key would be saved in the snapshot and persist after you rotate or delete the secret.
- Don't keep same-named secrets at both repository and organization scope. Devin may use the wrong one.
- If a network policy is used, it must allow the Client install and its Twingate connections (see Endpoint Requirements).
- Sessions may use Relays rather than peer-to-peer connections.
- After a session wakes from sleep, `twingate status` may print `not-running`. Ask Devin to rerun the knowledge-entry command.
- If `twingate` isn't installed, check the latest build. A failed blueprint gives a `Partial` build status and its steps didn't run.
- Empty key on setup: check that the secret is bound to the command and is available in that repository.
- `Invalid or unreadable service key`: confirm the value is raw JSON and there is no conflicting organization secret.

## Related Docs
- [Services](https://www.twingate.com/docs/services)
- [Linux Headless Mode](https://www.twingate.com/docs/linux-headless)
- [Devin VPN configuration](https://docs.devin.ai/onboard-devin/vpn)
- [Coding Agents use case](https://www.twingate.com/docs/coding-agents-use-case)
- [Endpoint Requirements](https://www.twingate.com/docs/endpoint-requirements)