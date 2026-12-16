---
source: https://www.twingate.com/docs/claude-code-with-twingate
type: docs
fetched: 2026-12-16
source_version: 32dcda33b2d0acce045d33cc4c6e3a826c0f861f562bafe5aca711d5f603f196
trust: official
---

# Use Twingate with Claude Code

## Summary
Covers the routes that let Claude Code reach private Resources: locally through the developer's Twingate Client, in a sandbox provider's sandbox, or in a self-hosted environment. On every route except local, the sandbox or runner connects as a Twingate Service with a Service Key and the headless Linux Client. The Client isn't yet supported in Anthropic-hosted cloud environments.

## Key Information
| Route | Where commands run | Access |
|---|---|---|
| Local | Developer's device | Developer's own access, under their Security Policies |
| Sandbox provider, agent outside | Provider's sandbox | Developer's own access, plus the Service's Resources for commands sent to the sandbox |
| Sandbox provider, agent inside | Same sandbox | The Service's Resources |
| Self-hosted environment | Your runner (container or VM) | The Service's Resources, plus anything the runner's network can reach |

- Use local when a developer works alongside the agent. For unattended work, or less access than the developer has, use a sandbox or self-hosted environment.
- Self-hosted environments are in public beta on Team and Enterprise plans and must be enabled by an Owner.

## Local Setup
- Claude Code's local sandbox is off by default, so commands reach Resources with no extra settings.
- With the local sandbox on, the allowed-domains list starts empty. In `~/.claude/settings.json`:
  ```json
  {"sandbox": {"enabled": true,
    "network": {"allowedDomains": ["staging.internal.example.com"]},
    "excludedCommands": ["psql *", "ssh *"]}}
  ```
- `excludedCommands` runs tools that ignore proxy variables (database clients, plain `ssh`) outside the sandbox.

## Step-by-Step (Self-hosted Environment)
1. Create a Service, assign Resources, and generate a Service Key with a reasonable expiration.
2. Install the headless Client in the runner image or VM. Connect it with the key before `claude self-hosted-runner` starts. Pass the key at runner start, not during the image build.
3. In a container, give the Client `--device /dev/net/tun --cap-add=NET_ADMIN`, or use userspace networking. In Kubernetes, a `twingate/client` sidecar also works.
4. Verify in a session: `twingate status` (`online`), `twingate resources`, and `curl` to a web Resource. With a sidecar, run the `twingate` commands in the sidecar.

## Gotchas
- For least privilege, put the runner on a network without direct access to your Resources.
- TUN mode with `HTTPS_PROXY` set to another proxy: add Resource domains to `NO_PROXY`. With userspace networking, send Resource requests through the Client's proxy instead.
- Private git host: turn off the Anthropic git proxy. If clones fail with `/git_proxy/`, remove `--use-anthropic-git-proxy` and `CLAUDE_RUNNER_USE_GIT_PROXY`.
- Sandboxed local command gets `403` or host-not-allowed: add the hostname to `sandbox.network.allowedDomains`.
- Local database client or `ssh` gets `Operation not permitted` or `Network is unreachable`: add it to `sandbox.excludedCommands`.

## Related Docs
- Coding Agent Sandboxes (https://www.twingate.com/docs/coding-agents-with-twingate)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Userspace Networking (https://www.twingate.com/docs/linux-userspace-networking)
- Claude Code sandboxing (https://code.claude.com/docs/en/sandboxing)
- Claude Code self-hosted environments (https://code.claude.com/docs/en/self-hosted-environments)
