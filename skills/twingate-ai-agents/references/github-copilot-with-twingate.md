---
source: https://www.twingate.com/docs/github-copilot-with-twingate
type: docs
fetched: 2026-12-20
source_version: b058377a617c2fd4fdb1261aca58d9b386e24952c3419e94bd8f2af876cb537a
trust: official
---

# Use Twingate with GitHub Copilot

## Summary
Explains how to give GitHub Copilot access to private Twingate Resources via three routes: local (developer's Client), Copilot cloud agent on GitHub-hosted Actions runners, and Copilot cloud agent on self-hosted runners. On both cloud routes the runner connects as a Twingate Service using a Service Key and the headless Linux Client.

## Key Information
- **Local:** Traffic goes through the developer's Twingate Client, under their Security Policies. Copilot CLI local sandbox and VS Code agent sandbox are off by default.
- **GitHub Actions:** Access is limited to the Service's Resources.
- **Self-hosted:** Access is the Service's Resources plus anything the runner's network can reach. Use ephemeral, single-use runners (GitHub recommendation).
- **Cloud sandboxes (default Cloud environment, `copilot --cloud`):** the Twingate Client is not yet supported. Choose the **Actions** environment instead. The environment can't be changed after a session starts.
- Local sandbox (`/sandbox enable`): once any Allow rule exists, all non-matching hosts are blocked. Deny rules alone don't block other hosts, and Deny wins on conflict. Host rules also apply to MCP server connections.
- On macOS/Linux, the sandbox routes through a local proxy. Non-web tools (DB clients, plain `ssh`) can't resolve Resource hostnames inside it.
- On Windows, enable "Allow local network" (CLI) or `chat.agent.sandbox.network.allowLocalNetwork` (VS Code) when limiting domains.

## Prerequisites
- A Twingate Service with assigned Resources and a Service Key (set a reasonable expiration)
- Repository access to add Agents secrets and `.github/workflows/copilot-setup-steps.yml` on the default branch
- Self-hosted: Ubuntu x64 runners

## Step-by-Step (Actions route)
1. Create a Service, assign Resources, generate a Service Key.
2. In repo **Settings > Secrets and variables > Agents**, add the key JSON as `TWINGATE_SERVICE_KEY`. It must be an Agents secret, not an Actions secret.
3. Add `copilot-setup-steps.yml` with a single job named `copilot-setup-steps`, and a "Connect to Twingate" step that maps the secret via `env:`. The step installs the Linux Client (from binaries.twingate.com), then runs `twingate setup --headless -` with the key piped on stdin, runs `sudo twingate start`, and polls `twingate status` for up to 30 seconds until it reads `online`. See the Coding Agent Sandboxes page for the exact commands.
4. Add Resource hostnames to the firewall allowlist (**Copilot > Internet access**, or the org custom allowlist).
5. Verify in an Actions-environment session: `twingate status`, `twingate resources`, and `curl -sS -o /dev/null -w '%{http_code}\n' <resource URL>`.

## Configuration Values
- Secret: `TWINGATE_SERVICE_KEY`
- Job name: `copilot-setup-steps`
- `~/.copilot/settings.json`: `sandbox.userPolicy.network.allowedHosts` (array of hostnames)
- VS Code: `chat.agent.sandbox.network.allowedDomains`, `chat.agent.sandbox.network.allowLocalNetwork`
- CLI: `/sandbox enable`, `/sandbox config`, `copilot --no-sandbox`
- Self-hosted: `runs-on` (ARC scale set name or label), `no_proxy`/`https_proxy`

## Self-hosted changes
- Turn off Copilot's firewall (incompatible with self-hosted runners) and skip the allowlist.
- Skip the install command if the image already has the Client. Never run `twingate setup` at image build, or the key ends up in the image.
- Containers need `/dev/net/tun` and `NET_ADMIN`; otherwise use userspace networking.
- Without systemd, use `sudo twingate service-start`.
- With `/dev/net/tun`, add Resource domains to `no_proxy`. With userspace networking, leave them out.
- For least privilege, place runners on a network without direct Resource access.

## Gotchas
- If a setup step fails, Copilot skips the remaining setup steps and still starts the agent, with no Client connected.
- The firewall doesn't apply to the Client but can block the agent's DNS lookups (shown as `(dns block)` in logs). Add the hostname to the allowlist and start a new session.
- `Invalid or unreadable service key`: the secret isn't an Agents secret, isn't mapped via `env:`, or the run was started manually from the Actions tab (no Agents secrets).
- Local 403 in sandbox: add an Allow rule. MCP error `sandbox network host rules deny host`: allow the named host.

## Related Docs
- Coding Agent Sandboxes (https://www.twingate.com/docs/coding-agents-with-twingate)
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Linux userspace networking (https://www.twingate.com/docs/linux-userspace-networking)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)