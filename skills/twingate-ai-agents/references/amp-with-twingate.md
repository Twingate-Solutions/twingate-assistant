---
source: https://www.twingate.com/docs/amp-with-twingate
type: docs
fetched: 2026-12-20
source_version: c0246ed8e99a490970119d52b637f6baf2d7a8db8a7a9fed3e87be9966d948fe
trust: official
---

# Access Private Resources from Amp Orbs

## Summary
Connects Amp-hosted orbs (cloud sandboxes where the Amp agent runs) to Twingate as a Service, so each orb can reach only the private Resources assigned to that Service. The Client is installed during orb setup, while the Service Key is applied at resume time via a project secret.

## Key Information
- Covers Amp-hosted orbs only. It does not cover self-hosted orbs or the Amp CLI on a personal device (that traffic goes through the device's Twingate Client).
- Flow: Amp creates the orb from a matching snapshot. If none exists, it runs the setup script (installs the Client) and saves a snapshot. Amp then runs `.agents/resume` (headless setup + start), then starts the agent.
- Only commands run in the orb reach Service Resources via Twingate. Other traffic goes to the internet as before.
- Amp waits up to 10 seconds for `.agents/resume`, then starts the agent regardless.

## Prerequisites
- Amp project with Amp-hosted orbs.
- Write access to the repo to commit `.agents/resume` (not needed if the Pre-setup Script writes the file).

## Step-by-Step
1. **Create a Service** in Twingate, assign the needed Resources, and generate a Service Key with a reasonable expiration.
2. **Store the key** in project settings under Secrets & Env Vars: name `TWINGATE_SERVICE_KEY`, value is the key file contents, marked as secret. Use a project secret, not a workspace secret (workspace secrets reach every orb in the workspace).
3. **Install the Client** in `.agents/setup` (repo root) or in the project's Pre-setup Script setting under Orb:
   ```
   curl -fsSL https://binaries.twingate.com/client/linux/install.sh | sudo bash
   sudo rm -f /etc/twingate/device_id
   ```
   The second command removes the device ID so orbs from the same snapshot don't share one.
4. **Add an executable `.agents/resume`** at the repo root and commit it:
   ```
   #!/usr/bin/env bash
   set -euo pipefail
   printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless -
   sudo twingate start
   ```
5. **Verify**: in a new thread, have the agent run `twingate status` (expect `online`), `twingate resources`, and a `curl -sS -o /dev/null -w '%{http_code}\n'` against a web Resource URL. Use a protocol-appropriate client for non-web Resources.

## Configuration Values
- Secret: `TWINGATE_SERVICE_KEY`
- Files: `.agents/setup`, `.agents/resume`, `/etc/twingate/device_id`, `/etc/twingate/service_key.json`
- Logs: `/home/user/.cache/amp/logs/resume.log`, `/home/user/.cache/amp/logs/setup.log`; Client log via `sudo journalctl -u twingate`

## Gotchas
- Never run `twingate setup` or `twingate start` in setup or Pre-setup. The key would be written to `/etc/twingate/service_key.json` and could be saved in the snapshot, persisting after rotation or deletion. Consequently, the setup script cannot reach private Resources (e.g., an internal package registry).
- Pre-setup Script changes apply to the next new orb. `.agents/setup` changes apply only once on the project's base branch. To force setup, delete the cached snapshot under Orb settings.
- `twingate: not found` in resume.log: the snapshot predates the install command. Delete the snapshot and start a new thread.
- `TWINGATE_SERVICE_KEY: unbound variable`: check the secret name and that it is set on the project. Start a new thread after changing it.
- `Invalid or unreadable service key`: confirm the value is the full key file contents and that no personal secret with the same name overrides it.
- The agent may start before resume finishes. If status isn't `online`, wait a few seconds and recheck.
- If outbound traffic from orbs is restricted, allow Client installation and Twingate connectivity (see Endpoint Requirements).

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Customizing orbs (https://ampcode.com/docs/orbs/customizing)
- Amp: Handling secrets (https://ampcode.com/docs/orbs/handling-secrets)