---
source: https://www.twingate.com/docs/cursor-with-twingate
type: docs
fetched: 2026-11-29
source_version: 8206d020c04f3a53c416eec5e66fc53f48c273880f353ce28b99c233470bc3d0
trust: official
---

<!-- triage: unassigned -->

# Access Private Resources from Cursor Cloud Agents

## Summary
Cursor cloud agents run on isolated Ubuntu VMs in Cursor's AWS infrastructure, outside your private network. This setup installs the Twingate Linux Client on each agent VM and connects it as a Twingate Service, so the agent reaches only the Resources assigned to that Service. Other traffic goes to the internet as before.

## Key Information
- Two-stage VM prep: the **Build** runs the `install` command (installs the Client); each agent start runs the `start` command (sets up the Client with the Service Key and starts it).
- Not covered: Cursor self-hosted machines (use Linux Headless Mode instead), the Cursor editor, and the Cursor CLI (these use the Twingate Client on your device).
- The Client is not connected during the Build, so `install` cannot reach private Resources (e.g., an internal package registry).

## Prerequisites
- Cursor plan that includes cloud agents (Premium or higher, Teams, Enterprise, or legacy paid plan)
- A saved Cursor environment for the repository
- Cloud agent network access set to **Allow all network access**

## Step-by-Step
1. **Create a Service** in Twingate, assign it the needed Resources, and generate a Service Key with a reasonable expiration.
2. **Store the key** as a Cursor cloud agent secret named `TWINGATE_SERVICE_KEY`. The value is the raw JSON from the key file. Type must be **Runtime Secret** (not Build Secret). Use the narrowest scope available.
3. **Edit `.cursor/environment.json`:**
   ```json
   {
     "install": "curl -fsSL https://binaries.twingate.com/client/linux/install.sh | sudo bash",
     "start": "printf '%s' \"$TWINGATE_SERVICE_KEY\" | sudo twingate setup --headless - && sudo twingate service-start"
   }
   ```
   If you already have an `install` command, put yours first and join with `&&` (e.g., `pnpm install && curl ... | sudo bash`). Commit the file and set the saved environment's environment.json location to `.cursor/environment.json`. Cursor reads it from the default branch for each Build; the first Build after it lands will install the Client.
4. **Verify:** have an agent run `twingate status` (expect `online`), `twingate resources` (lists the Service's Resources), and `curl -sS -o /dev/null -w '%{http_code}\n' <web Resource URL>` (expect e.g. `200`). For non-web Resources, use a protocol-appropriate client.

## Configuration Values
- Secret: `TWINGATE_SERVICE_KEY` (Runtime Secret, raw JSON)
- File: `.cursor/environment.json` (`install`, `start`)
- Commands: `twingate setup --headless -`, `twingate service-start`, `twingate status`, `twingate resources`
- Log: `/var/log/twingated.log` (read with `sudo cat`)

## Gotchas
- Never put `twingate setup` in `install`: the Service Key would be saved in the Build, and agents would keep using it after you rotate or delete the secret.
- Don't use the Build Secret type; it's only available to the Dockerfile build.
- Other Cursor network access modes may break Client install or Twingate connections. See Endpoint Requirements for required ports.
- A failed Build means agents keep starting from the last successful Build; check the environment's Builds tab for the log.
- Empty key error in `twingate setup`: confirm the secret is a Runtime Secret scoped to the environment/repository in use.
- `Invalid or unreadable service key` in log: the value isn't the raw JSON.
- `twingate status` shows `not-running`: run `sudo twingate service-start`.
- Agents may connect through Relays rather than peer-to-peer.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Understanding Relays (https://www.twingate.com/docs/understanding-relays)