---
source: https://www.twingate.com/docs/openai-codex-with-twingate
type: docs
fetched: 2026-12-16
source_version: 6f996271b7c3b80d3aa3eb7c5973f09895302a656e99369e86a9bbda473c422a
trust: official
---

# Use Twingate with OpenAI Codex

## Summary
Covers how Codex reaches private Resources: locally through the developer's Twingate Client, or in a sandbox provider's sandbox connected as a Twingate Service. The Client isn't yet supported in Codex cloud environments, so use a sandbox provider instead.

## Key Information
| Route | Where commands run | Access |
|---|---|---|
| Local (CLI, IDE extension, desktop app) | Developer's device | Developer's own access, under their Security Policies |
| Sandbox provider, Codex outside | Provider's sandbox | Developer's own access, plus the Service's Resources for commands sent to the sandbox |
| Sandbox provider, Codex inside | Same sandbox | The Service's Resources |

- Use local when a developer works alongside the agent. For unattended work, or less access than the developer has, run Codex in a sandbox.
- Codex runs commands in its own local sandbox with **network access off by default**, so they can't resolve a Resource's hostname until you allow it.

## Step-by-Step
1. **Local:** allow network access in `~/.codex/config.toml`:
   ```toml
   sandbox_mode = "workspace-write"
   [sandbox_workspace_write]
   network_access = true
   ```
2. **Sandbox, Codex outside:** set up the provider so Codex can send commands to it, then connect each sandbox using the Twingate guide for that provider.
3. **Sandbox, Codex inside:** create a sandbox that includes Codex and connect it using the provider's guide. Write the same `config.toml` inside the sandbox unless Codex's own sandbox is off, then run `codex`. For jobs without a terminal, run `codex exec "<prompt>"` from a Git checkout.
4. **Verify:** have Codex `curl` a web Resource and expect a status such as `200`. Decline any request to run outside the sandbox, so the check tests your settings.

## Gotchas
- `network_access = true` also allows outbound access to every other host the device can reach.
- `workspace-write` also lets commands change files in the workspace.
- Without the config file, Codex in a sandbox starts in `read-only` mode, where commands can't reach Resources.
- `Could not resolve host` from Codex while `curl` works in your own terminal: turn on `sandbox_workspace_write.network_access`.
- Sandbox behavior differs by operating system, and a permissions profile can change which connections are allowed.

## Related Docs
- Coding Agent Sandboxes (https://www.twingate.com/docs/coding-agents-with-twingate)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Codex network access (https://learn.chatgpt.com/docs/agent-approvals-security#network-access)
