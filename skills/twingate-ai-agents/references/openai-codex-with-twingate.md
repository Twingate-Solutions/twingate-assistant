---
source: https://www.twingate.com/docs/openai-codex-with-twingate
type: docs
fetched: 2026-12-20
source_version: 1a04cb087a49659b5933a0f8875ea6ccd9b7262261dcc566c1f4e55209845dda
trust: official
---

# Use Twingate with OpenAI Codex

## Summary
Explains how to give OpenAI Codex access to private Resources (e.g., a staging API or internal package registry) through Twingate. Covers a local route, using the developer's Twingate Client, and sandbox provider routes, where the sandbox connects to Twingate as a Service using a Service Key and the headless Linux Client.

## Key Information
- **Local route:** Codex runs on the developer's device. Traffic uses the developer's Client, Resource access, and Security Policies.
- **Sandbox provider, agent outside the sandbox:** Codex runs on the developer's device and sends commands to the sandbox. Only those commands use the Service's access. Everything else uses the developer's own access.
- **Sandbox provider, agent inside the sandbox:** Codex and its commands both run in the sandbox, using only the Service's Resources.
- Use the local route when a developer works alongside the agent. Use a sandbox when the agent runs unattended or needs less access than the developer has.
- **Codex cloud:** The Twingate Client is not yet supported in Codex cloud environments. Use a sandbox provider instead.
- Codex's local sandbox turns network access off by default, so commands can't resolve Resource hostnames even when the Client is running.

## Prerequisites
- Twingate Client on the developer's device (local route).
- For sandbox routes: a Twingate Service, a Service Key, and the headless Linux Client in the sandbox, with Resources assigned to the Service.
- A sandbox provider configured per its own docs.

## Step-by-Step: Local Route
1. Install and sign in to the Twingate Client.
2. Edit `~/.codex/config.toml`:
   ```toml
   sandbox_mode = "workspace-write"
   [sandbox_workspace_write]
   network_access = true
   ```
3. Verify by asking Codex to run (substituting your Resource URL):
   ```
   curl -sS -o /dev/null -w '%{http_code}\n' https://staging.internal.example.com
   ```
   It should print an HTTP status such as `200`. Decline any request to run it with more permissions or outside the sandbox, so the check tests your sandbox settings.

## Step-by-Step: Sandbox Providers
- **Agent outside:** Set up the provider so Codex can send commands to it, then connect each sandbox to Twingate per the provider's setup guide. If Codex sends commands from its own local sandbox, allow network access as above.
- **Agent inside:** Create a sandbox that includes Codex, then connect it to Twingate per the provider guide. Unless Codex's own sandbox is turned off, write the config settings above to `~/.codex/config.toml` inside the sandbox. Once the Client is online, run `codex`. For unattended jobs, go to a Git checkout and run `codex exec "run the tests"`.

## Configuration Values
- `sandbox_mode = "workspace-write"`: also lets commands change files in the workspace.
- `sandbox_workspace_write.network_access = true`
- Config file: `~/.codex/config.toml`

## Gotchas
- `network_access = true` also allows outbound access to every other host the device can reach.
- Without the config file in an in-sandbox setup, Codex starts in `read-only` mode and its commands can't reach Resources.
- Codex's sandbox behaves differently per OS, and a permissions profile can change which connections are allowed.
- Symptom `Could not resolve host`, when `curl` works in your own terminal: enable `sandbox_workspace_write.network_access`.

## Related Docs
- Coding Agent Sandboxes (https://www.twingate.com/docs/coding-agents-with-twingate), including its troubleshooting section for Client, systemd, and network issues
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case), with sandbox provider setup guides
- Codex network access settings (https://learn.chatgpt.com/docs/agent-approvals-security#network-access)
- OpenAI Agents API self-hosted sandboxes (https://developers.openai.com/api/docs/guides/agents-api/environments/self-hosted), a separate API product