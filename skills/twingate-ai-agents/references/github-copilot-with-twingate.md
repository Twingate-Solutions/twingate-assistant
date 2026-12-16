---
source: https://www.twingate.com/docs/github-copilot-with-twingate
type: docs
fetched: 2026-12-16
source_version: 14804cd694f1f60e6f39531336723f973caad2cc5b071dcbc6d5b5c8e8ba21cc
trust: official
---

# Use Twingate with GitHub Copilot

## Summary
Covers three routes for Copilot to reach private Resources: local (Copilot CLI or IDE) through the developer's Client, Copilot cloud agent on GitHub-hosted Actions runners, and Copilot cloud agent on self-hosted runners. Both cloud routes connect the runner as a Twingate Service. The Client isn't yet supported in Copilot's cloud sandboxes, which are the default **Cloud** environment, so choose the **Actions** environment.

## Key Information
| Route | Access |
|---|---|
| Local | Developer's own access, under their Security Policies |
| Cloud agent on GitHub Actions | The Service's Resources |
| Self-hosted runners (e.g. an ARC scale set) | The Service's Resources, plus anything the runner's network can reach |

- Copilot CLI's local sandbox and the VS Code agent sandbox are off by default, so local commands reach Resources without extra settings.

## Local Sandbox Settings
- **Copilot CLI** (`/sandbox enable`): once you add one Allow rule, every unmatched host is blocked. Add each Resource hostname, and your MCP servers' hosts, to `sandbox.userPolicy.network.allowedHosts` in `~/.copilot/settings.json`.
- **VS Code:** if you set `chat.agent.sandbox.network.allowedDomains`, include Resource hostnames.
- **Windows:** limiting hosts also requires allowing the local network (`chat.agent.sandbox.network.allowLocalNetwork` in VS Code).
- Database clients and plain `ssh` can't resolve Resources inside the CLI sandbox on macOS and Linux. Approve running the command outside the sandbox, or use `copilot --no-sandbox`.

## Step-by-Step (Cloud Agent on GitHub Actions)
1. Create a Service, assign Resources, and generate a Service Key with a reasonable expiration.
2. In **Settings > Secrets and variables > Agents**, add the key JSON as `TWINGATE_SERVICE_KEY`. Copilot can't read ordinary Actions secrets.
3. On the default branch, add `.github/workflows/copilot-setup-steps.yml` with a single job named `copilot-setup-steps`. Map the secret with `env:`, install the Client from binaries.twingate.com, then:
   ```bash
   printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless -
   sudo twingate start
   ```
   Wait until `twingate status` prints `online`.
4. In **Settings > Copilot > Internet access**, add each Resource hostname to the firewall's custom allowlist.
5. Start a session with the **Actions** environment and verify with `twingate status`, `twingate resources` and `curl`.

**Self-hosted runners:** same steps, but turn Copilot's firewall off first (it isn't compatible), set `runs-on` to your Ubuntu x64 runners, and skip step 4. Without systemd, use `sudo twingate service-start`.

## Gotchas
- If a setup step fails, Copilot starts the agent anyway, so a session can run without the Client connected.
- The environment can't be changed after a session starts.
- Hostname listed as `(dns block)` in the session log: the firewall blocked the lookup. Add it to the custom allowlist.
- `Invalid or unreadable service key`: check that it is an Agents secret mapped with `env:`. Runs started from the Actions tab don't receive Agents secrets.
- Never run `twingate setup` in a runner image build.
- Self-hosted: put runners on a network without direct access to your Resources. Containers need `/dev/net/tun` and `NET_ADMIN`, or userspace networking.
- Runner with `https_proxy` set: add Resource domains to `no_proxy` in TUN mode; leave them out with userspace networking.

## Related Docs
- Coding Agent Sandboxes (https://www.twingate.com/docs/coding-agents-with-twingate)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Userspace Networking (https://www.twingate.com/docs/linux-userspace-networking)
- Copilot agent firewall (https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/customize-the-agent-firewall)
