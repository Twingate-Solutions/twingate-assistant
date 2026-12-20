---
source: https://www.twingate.com/docs/depot-with-twingate
type: docs
fetched: 2026-12-20
source_version: af8e2b0af039cb18598abb92fa251682f6b659950d0cab49cf52d3ef4a25e577
trust: official
---

# Access Private Resources from Depot Sandboxes

## Summary
Connects Depot sandboxes (Managed Agents or the Depot Sandbox SDK) to Twingate. Each sandbox runs the Twingate Linux Client headless as a Service, so it can reach only the Resources assigned to that Service. Other sandbox traffic goes to the internet as before.

## Key Information
- Managed Agents flow: Depot runs the connection's setup script in `/workspace` with run secrets as env vars before each run. The script installs the Client, sets it up with the Service Key, starts it, and waits up to 30 seconds for it to come online.
- Depot starts the run only after the setup script ends, even if the Client never came online.
- Setup script changes and run secret changes apply only to new runs.
- SDK flow: your code calls `connectToTwingate(sandbox)` right after creating each sandbox, before running any agent commands.
- Depot does not mask command output, so never print the Service Key.

## Prerequisites
- Depot organization with a Managed Agents connection to a supported provider.
- Owner role in that Depot organization (only owners can change run secrets and setup scripts).
- A Twingate Service with assigned Resources and a Service Key.
- SDK flow: Node.js 20+, the `@depot/sandbox` package, a Depot token, and the org ID.

## Step-by-Step (Managed Agents)
1. In Twingate, create a Service, assign Resources, and generate a Service Key with a reasonable expiration.
2. In Depot, go to Settings > Managed Runs on the provider connection. Add a run secret named `TWINGATE_SERVICE_KEY` whose value is the Service Key JSON. Leave "Send only to hosts" empty.
3. Add the following to the connection's setup script:
   - Install the Client using the official installer from binaries.twingate.com (`https://binaries.twingate.com/client/linux/install.sh`), run with sudo.
   - `printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless -`
   - `sudo twingate service-start`
   - Loop up to 30 times, 1 second apart, checking `twingate status` for `online`. If it is not online, print `sudo tail -n 50 /var/log/twingated.log` to stderr.
4. Verify by asking the agent in a run to execute `twingate status` (expect `online`), `twingate resources`, and a `curl` against a web Resource URL (expect a status code such as 200). Use a protocol-appropriate client for non-web Resources.

## Configuration Values
- `TWINGATE_SERVICE_KEY`: run secret (Managed Agents) or env var (SDK) holding the Service Key JSON.
- `DEPOT_TOKEN`, `DEPOT_ORG_ID`: SDK authentication.
- `twingate setup --headless -`: reads the key from stdin.
- `twingate service-start`, `twingate status`, `twingate resources`.
- Client log: `/var/log/twingated.log`. Depot setup log: `/workspace/.depot-setup/setup.log`.

## SDK Flow
Create a Service and key as above and expose the key as `TWINGATE_SERVICE_KEY`. `connectToTwingate` runs install, setup, and service-start via `sandbox.runCommand` (with sudo), polls `twingate status` for 30 seconds, and throws with the log tail on failure. Pass the key only as an env var to the `twingate setup` command.

## Gotchas
- A network policy on the connection must allow the Client install and its connections to Twingate. Default is no policy (unrestricted outbound). See the Endpoint Requirements page for ports.
- `401 Unauthorized` in the Client log: check the run secret value and make sure "Send only to hosts" is empty.
- No Twingate output in the setup log: you likely edited a different connection than the one the run used.
- "Twingate didn't come online": the run still starts, but Resources are unreachable until the Client is online.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Depot Managed Agents (https://depot.dev/docs/managed-agents/overview)
- Depot Sandbox SDK (https://depot.dev/docs/api/sandbox-sdk-reference)
- Depot network policies (https://depot.dev/docs/network-policies)