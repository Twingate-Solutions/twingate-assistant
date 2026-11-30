---
source: https://www.twingate.com/docs/devin-with-twingate
type: docs
fetched: 2026-11-29
source_version: f75ae0ed119e0cfeb2c16256e4148b6d3bc6efe6ba50dd86026f17e8418247aa
trust: official
---

<!-- triage: unassigned -->

# Page Title
Access Private Resources from Devin Sessions

## Summary
Cloud Devin sessions run on a Linux VM outside your private network. This setup has each session's VM connect to Twingate as a Service, so Devin can reach only the Resources assigned to that Service. The Client is installed during the snapshot build and started at session start using a Service Key stored as a Devin secret.

## Key Information
- Does not cover Devin Outposts (use Linux Headless Mode instead) or the Devin CLI (uses the Twingate Client on your device).
- Two stages: the snapshot build runs blueprint `initialize` steps (installs the Client). Each session then follows the blueprint's `twingate` `knowledge` entry (sets up and starts the Client). Devin treats `knowledge` as instructions and does not run it automatically.
- Once online, only traffic to the Service's Resources goes through Twingate. Other traffic goes to the internet as before.
- The Client is not connected during the build, so `initialize` steps can't use private Resources (e.g. an internal package registry).

## Prerequisites
- Devin organization with your repository added to its environment.
- Sessions and snapshot builds with no network policy in the security profile.

## Step-by-Step
1. **Create a Service** in Twingate, assign it the needed Resources, and generate a Service Key with a reasonable expiration.
2. **Store the key** as a repository secret named `TWINGATE_SERVICE_KEY` in the blueprint's Secrets tab. The value is the raw JSON from the key file. An organization secret works for multiple repositories.
3. **Edit the blueprint** (add after any existing steps):
   - `initialize`: step "Install the Twingate Client" that runs the installer from `binaries.twingate.com` (`/client/linux/install.sh`). Use the exact install command from the source page, which uses Twingate's official installer host.
   - `knowledge`: entry named `twingate` instructing Devin, at session start and whenever `twingate status` isn't `online`, to run with the secret bound: `printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless && sudo twingate start`
   - Save in the Devin app or commit as `.devin/blueprint.yaml` and sync. Saving starts a new build.
4. **Verify**: in a session, run `twingate status` (expect `online`), `twingate resources`, and `curl -sS -o /dev/null -w '%{http_code}\n' <web Resource URL>`. For non-web Resources, use a protocol-specific client.

## Configuration Values
- Secret: `TWINGATE_SERVICE_KEY` (raw JSON Service Key)
- Blueprint file: `.devin/blueprint.yaml`
- Commands: `twingate setup --headless`, `twingate start`, `twingate status`, `twingate resources`
- Logs: `sudo journalctl -u twingate`
- Other `twingate setup` options (e.g. log level) are documented in Linux Headless Mode.

## Gotchas
- Never put `twingate setup` or `twingate start` in `initialize` or `maintenance`: the Service Key would be baked into the snapshot and persist after rotation or deletion.
- Don't keep same-named secrets at both repository and organization scope.
- Devin binds secrets only to commands that need them, which is why the knowledge entry names the secret.
- A network policy must allow the Client install and Twingate connections (see Endpoint Requirements).
- If the blueprint build is `Partial`, its steps didn't run and `twingate` won't be installed. Fix and re-save.
- Empty key error: confirm the secret is bound and available in that repository.
- `Invalid or unreadable service key`: confirm the value is raw JSON and there's no conflicting org secret.
- `not-running` after the session wakes from sleep: rerun the knowledge-entry command.
- Sessions may connect via Relays rather than peer-to-peer.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Devin VPN configuration (https://docs.devin.ai/onboard-devin/vpn)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)