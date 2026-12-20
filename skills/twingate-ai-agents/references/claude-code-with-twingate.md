---
source: https://www.twingate.com/docs/claude-code-with-twingate
type: docs
fetched: 2026-12-20
source_version: eb7ca1a284109649482384a2185b1e69a770d6df6565b1e0ab57415d2a126470
trust: official
---

# Use Twingate with Claude Code

## Summary
Explains how Claude Code can reach private Twingate Resources when it runs locally, in sandbox providers, or in self-hosted environments. Except for the local route, the sandbox or runner connects as a Twingate Service using a Service Key and the headless Linux Client, and can reach only the Resources assigned to that Service.

## Key Information
- **Local:** Traffic uses the developer's Twingate Client, with their access and Security Policies. Claude Code's local sandbox is off by default.
- **Sandbox provider, agent outside sandbox:** Claude Code runs on the developer's device. Only commands sent to the sandbox get the Service's Resources. Everything else uses the developer's access.
- **Sandbox provider, agent inside sandbox:** Claude Code and its commands run in the sandbox and get only the Service's Resources.
- **Self-hosted environments:** Claude Code runs on your runner (container or VM). It reaches the Service's Resources plus anything the runner's network can reach. For least privilege, put the runner on a network without direct access to your Resources. The feature is in public beta on Team and Enterprise plans and is disabled until an Owner enables it.
- **Anthropic-hosted cloud environments:** The Twingate Client is not yet supported. Use a self-hosted environment or a sandbox provider instead.
- Sandbox provider setup guides are on the Coding Agents use case page (https://www.twingate.com/docs/coding-agents-use-case#sandbox-providers).

## Prerequisites
- A Twingate Service with assigned Resources and a Service Key (for all non-local routes)
- Headless Linux Client in the runner or sandbox
- For self-hosted: an Owner has enabled self-hosted environments

## Step-by-Step (Self-hosted)
1. Create a Service, assign it the Resources the agent needs, and generate a Service Key with a reasonable expiration.
2. Install the headless Client in the runner image or on the VM. Connect it with the Service Key before `claude self-hosted-runner` starts. Pass the key at runner start (e.g. from a secret manager), not at image build.
3. Verify from a claude.ai/code session by running `twingate status`, `twingate resources`, and `curl -sS -o /dev/null -w '%{http_code}\n' https://staging.internal.example.com`. Expect `online`, the Resource list, and a status like `200`. With a sidecar, run the `twingate` commands in the sidecar and only `curl` in the session.

## Configuration Values
- Local sandbox settings in `~/.claude/settings.json`:
  ```json
  {"sandbox": {"enabled": true,
   "network": {"allowedDomains": ["staging.internal.example.com"]},
   "excludedCommands": ["psql *", "ssh *"]}}
  ```
- Docker: `--device /dev/net/tun --cap-add=NET_ADMIN`, or use userspace networking.
- Kubernetes: run the Client in a `twingate/client` sidecar.
- `NO_PROXY`: add Resource domains when the Client uses TUN and `HTTPS_PROXY` points to another proxy.
- `--use-anthropic-git-proxy` / `CLAUDE_RUNNER_USE_GIT_PROXY`: turn off if your git host is a private Resource.

## Gotchas
- The local sandbox's allowed domains start empty, so add Resource hostnames.
- Database clients, plain `ssh`, and other tools that ignore proxy variables fail inside the sandbox. Add them to `excludedCommands`.
- With userspace networking, send Resource requests through the Client's proxy.
- Troubleshooting:
  - A 403 or host-not-allowed error means the hostname is missing from `allowedDomains`.
  - "Operation not permitted" or "Network is unreachable" means the command needs `excludedCommands`.
  - A private repo clone failing with `/git_proxy/` means the git proxy must be off.
  - If the Client won't start in a container, pass `/dev/net/tun` and `NET_ADMIN`, or use userspace networking.

## Related Docs
- Coding Agent Sandboxes (https://www.twingate.com/docs/coding-agents-with-twingate)
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Linux userspace networking (https://www.twingate.com/docs/linux-userspace-networking)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Claude Code self-hosted environments (https://code.claude.com/docs/en/self-hosted-environments)
- Claude Managed Agents self-hosted sandboxes (https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes)