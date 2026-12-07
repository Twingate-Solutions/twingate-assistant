---
source: https://www.twingate.com/docs/depot-with-twingate
type: docs
fetched: 2026-12-06
source_version: 30ad7290b7d875c21363c9110342be56a0130c74d75668127d2d13f87b9204c2
trust: official
---

<!-- triage: unassigned -->

# Access Private Resources from Depot Managed Agents

## Summary
Depot Managed Agents run agent commands (Claude Code, Devin, OpenAI, etc.) in Depot sandboxes outside your private network. By storing a Twingate Service Key as a Depot run secret and adding install commands to the connection's setup script, each sandbox connects to Twingate as a Service and reaches only the Resources assigned to that Service.

## Key Information
- Per run, Depot starts the sandbox, runs the connection's setup script in `/workspace` with run secrets as environment variables, then starts the run.
- The script installs the Twingate Client, configures it with the Service Key, starts it, and waits up to 30 seconds for it to come online.
- Only Resource traffic goes through Twingate. Other traffic goes to the internet as before.
- Depot starts the run even if the Client fails to come online. In that case the agent can't reach the Resources.
- Changes to run secrets and the setup script apply only to new runs.

## Prerequisites
- A Depot organization with a Managed Agents connection to a supported provider.
- The owner role in that Depot organization (only owners can change run secrets and setup scripts).

## Step-by-Step
1. **Create a Service** in Twingate. Assign it the needed Resources and generate a Service Key with a reasonable expiration.
2. **Store the key in Depot**: go to Settings > Managed Runs, open the provider connection, and add a run secret named `TWINGATE_SERVICE_KEY` with the Service Key JSON as its value. Leave "Send only to hosts" empty.
3. **Add to the connection's setup script**:
   ```
   curl -fsSL https://binaries.twingate.com/client/linux/install.sh | sudo bash
   printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless -
   sudo twingate service-start
   for _ in $(seq 30); do
     [ "$(twingate status)" = online ] && break
     sleep 1
   done
   if [ "$(twingate status)" != online ]; then
     echo "Twingate didn't come online:" >&2
     sudo tail -n 50 /var/log/twingated.log >&2
   fi
   ```
4. **Verify**: start a run and have the agent execute `twingate status` (expect `online`), `twingate resources` (lists the Service's Resources), and `curl -sS -o /dev/null -w '%{http_code}\n' <web Resource URL>` (expect a status code such as 200). For non-web Resources, such as databases, use a client for that protocol.

## Configuration Values
- Run secret: `TWINGATE_SERVICE_KEY` (Service Key JSON)
- "Send only to hostsʺ: must be empty
- `twingate setup --headless -` reads the key from stdin
- Client log: `/var/log/twingated.log`
- Depot setup log: `/workspace/.depot-setup/setup.log` (also shown in the run's "Run setup script" step)

## Gotchas
- With no network policy, Depot allows unrestricted outbound access. If you assign a network policy, it must allow the Client install and its connections to Twingate.
- `401 Unauthorized` in the Client log: check the `TWINGATE_SERVICE_KEY` value and that "Send only to hosts" is empty.
- No Twingate output in the setup log: you likely changed a different connection than the one the run used.
- "Twingate didn't come online" in the setup log: read the Client log lines printed below it.
- The Service Key expires, so plan for rotation.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Depot Managed Agents (https://depot.dev/docs/managed-agents/overview)
- Depot network policies (https://depot.dev/docs/network-policies)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)