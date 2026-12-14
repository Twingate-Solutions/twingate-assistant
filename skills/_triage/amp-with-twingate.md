---
source: https://www.twingate.com/docs/amp-with-twingate
type: docs
fetched: 2026-12-14
source_version: 85c61f22bd9230c16ccd1fb70115fa85aab56be689e507d69e8692232f95fa94
trust: official
---

<!-- triage: unassigned -->

# Access Private Resources from Amp Orbs

## Summary
Connects Amp-hosted orbs to Twingate as a Service, so the agent in each orb can reach only the private Resources assigned to that Service. The Client is installed during orb setup, and the Service Key is supplied at resume time through a project secret. This doesn't cover self-hosted orbs or the Amp CLI on your own device.

## Key Information
- Amp-hosted orbs run in a cloud sandbox outside your private network.
- Setup runs when Amp prepares a new orb, and the result is saved as a snapshot. Resume runs after each orb starts and each time it wakes.
- Flow: Amp creates the orb from a matching snapshot. If none matches, it runs setup (installs the Client) and saves a new snapshot. Then `.agents/resume` runs headless setup and starts the Client, and finally the agent starts.
- Only traffic to the Service's Resources goes through Twingate. Other traffic goes to the internet as before.
- Amp waits up to 10 seconds for `.agents/resume`. The agent may start before it finishes.

## Prerequisites
- An Amp project with Amp-hosted orbs.
- Write access to the repo to commit `.agents/resume`. This isn't needed if the Pre-setup Script writes the file.

## Step-by-Step
1. **Create a Service** in Twingate, assign the needed Resources, and generate a Service Key with a reasonable expiration.
2. **Store the key** in project settings under Secrets & Env Vars. Name it `TWINGATE_SERVICE_KEY`, paste the key file contents, and mark it as a secret. Use a project secret, not a workspace secret.
3. **Install the Client** in `.agents/setup` at the repo root, or in the Pre-setup Script setting under Orb (to avoid committing):
   - Run the Twingate Client Linux installer from `https://binaries.twingate.com/client/linux/install.sh` with sudo. The page shows it piped to `sudo bash`. Fetch it from that official host only.
   - `sudo rm -f /etc/twingate/device_id` (prevents orbs from the same snapshot sharing a device ID)
4. **Add an executable `.agents/resume`** and commit it:
   ```bash
   #!/usr/bin/env bash
   set -euo pipefail
   printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless -
   sudo twingate start
   ```
5. **Verify** in a new thread by asking the agent to run `twingate status` (expect `online`), `twingate resources`, and a `curl` against a web Resource URL (expect a status like 200). For non-web Resources, use a protocol-appropriate client.

## Configuration Values
- Secret: `TWINGATE_SERVICE_KEY` (project-level)
- Key file written by setup: `/etc/twingate/service_key.json`
- Logs in the orb: `/home/user/.cache/amp/logs/resume.log`, `/home/user/.cache/amp/logs/setup.log`. Client log: `sudo journalctl -u twingate`

## Gotchas
- Never run `twingate setup` or `twingate start` in the setup script or Pre-setup Script. The key could be saved into the shared snapshot and persist after rotation or deletion. The consequence is that the Client can't reach private Resources during setup, such as an internal package registry.
- A Pre-setup Script change applies to the next new orb. A `.agents/setup` change applies only once it's on the base branch. To force setup, delete the cached snapshot under Orb in project settings.
- `twingate` not found in `resume.log`: the snapshot predates the install command. Delete the snapshot and start a new thread.
- `TWINGATE_SERVICE_KEY: unbound variable`: check the secret name and that it's set on the project. Start a new thread after changes.
- `Invalid or unreadable service key`: check that the value is the full key file contents and that no personal secret of the same name overrides it.
- If `twingate status` isn't `online` at first, wait a few seconds and retry.
- If outbound traffic from orbs is restricted, allow Client installation and Twingate connectivity (see Endpoint Requirements).

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Customizing orbs (https://ampcode.com/docs/orbs/customizing)