---
source: https://www.twingate.com/docs/grok-build-with-twingate
type: docs
fetched: 2026-12-20
source_version: 5d48b0bfe94eae0a21aff413c42ea243f7bf24839063b5db6a69b94cd4a34717
trust: official
---

# Access Private Resources from Grok Build Cloud Agents

## Summary
Grok Build (formerly Cursor) cloud agents run on isolated Ubuntu VMs in Grok Build's AWS infrastructure, outside your private network. This page shows how to install the Twingate Client in the VM as a Service, so each agent can reach only the Resources assigned to that Service.

## Key Information
- Grok Build prepares a VM in two stages:
  - **Build**: runs the `install` command, which installs the Client and saves the VM disk.
  - **Agent start**: each agent starts from the Build and runs the `start` command, which sets up the Client with the Service Key and starts it.
- Only traffic to the Service's Resources goes through Twingate. Other traffic goes to the internet as before.
- Not covered: self-hosted machines (use Linux Headless Mode instead), the Grok Build desktop app, and the Terminal UI. The last two use the Twingate Client on your device.

## Prerequisites
- A Grok Build plan that includes cloud agents: Premium or higher, Teams, Enterprise, or a legacy paid plan.
- A saved environment for your repository.
- Cloud agent network access set to **Allow all network access**.

## Step-by-Step
1. **Create a Service** in Twingate, assign it the Resources the agent needs, and generate a Service Key with a reasonable expiration.
2. **Store the key** as a Grok Build cloud agent secret:
   - Name: `TWINGATE_SERVICE_KEY`
   - Value: the raw JSON from the key file
   - Type: **Runtime Secret** (not Build Secret)
   - Scope: the narrowest available (environment or repository)
3. **Edit `.cursor/environment.json`**:
   ```json
   {
     "install": "curl -fsSL https://binaries.twingate.com/client/linux/install.sh | sudo bash",
     "start": "printf '%s' \"$TWINGATE_SERVICE_KEY\" | sudo twingate setup --headless - && sudo twingate service-start"
   }
   ```
   - If you already have an `install` command, put yours first and join with `&&`, for example `pnpm install && curl ... | sudo bash`.
   - Commit the file and set the saved environment's environment.json location to `.cursor/environment.json`. Grok Build reads it from the default branch for each Build.
4. **Verify**: start a cloud agent and have it run `twingate status` (expect `online`), `twingate resources`, and a `curl` against a web Resource URL (expect e.g. `200`). For non-web Resources, use a client for that protocol.

## Configuration Values
- `TWINGATE_SERVICE_KEY`: Runtime Secret containing raw Service Key JSON.
- `.cursor/environment.json`: `install` and `start` fields.
- Client log: `/var/log/twingated.log`
- Other `twingate setup` options (such as log level) are described in Linux Headless Mode.

## Gotchas
- Do not run `twingate setup` in `install`. The key would be saved in the Build, and agents would keep using it after you rotate or delete the secret.
- The Client is not connected during the Build, so `install` cannot reach private Resources (such as an internal package registry).
- A failed Build leaves agents starting from the last successful Build. Check the environment's **Builds** tab for the log.
- Other network access modes can break Client install or its Twingate connections. See Endpoint Requirements for required ports.
- Agents may connect through Relays rather than peer-to-peer.

## Troubleshooting
- Empty key error: confirm the secret is a Runtime Secret available to the environment or repository the agent uses.
- `Invalid or unreadable service key` in the log: the value must be the raw JSON from the key file.
- `twingate status` prints `not-running`: run `sudo twingate service-start`.
- No internet from install or Client: confirm **Allow all network access**.
- Read the log with `sudo cat /var/log/twingated.log`.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Understanding Relays (https://www.twingate.com/docs/understanding-relays)