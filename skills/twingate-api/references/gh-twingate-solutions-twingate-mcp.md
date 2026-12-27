---
source: https://github.com/Twingate-Solutions/twingate-mcp
type: github
fetched: 2026-12-27
source_version: d9e34e5e50bf34d576c063374d46b1662f00f3aa
trust: official
---

# twingate-mcp

## Summary
A read-only MCP server for the Twingate Admin API. It lets MCP clients (Claude Code, Claude Desktop, Cursor, VS Code with GitHub Copilot, Windsurf, Gemini CLI, GitHub Copilot CLI, Grok Build, OpenAI Codex CLI and others that run local stdio servers) answer questions about a Twingate tenant, such as Connector health, who can access a Resource, and which Service Account keys are expiring. It is a community tool provided as-is, with no support or warranty, and is not a supported Twingate product. Clients that only accept a remote server URL (ChatGPT on the web, Microsoft Copilot Studio) can't use it.

## Key Information
- Read-only in three ways: the server contains only queries, the client refuses any GraphQL `mutation`, and a Read-only API key lets the tenant enforce it.
- Key secrets and Connector tokens are never returned. There is no telemetry.
- Built on tgcli (https://github.com/Twingate-Labs/Twingate-CLI), reusing its API client and GraphQL queries. tgcli is pinned to v3.2.5, the first release under Apache License 2.0.
- Requests send the User-Agent `TwingateMCP/<version> TwingatePythonCLI/<tgcli version>`.
- Tools cover Remote Networks, Connectors (including `connector_health_summary`), Resources, Groups, Users, `who_can_access`, `user_access`, Devices, Security Policies, Service Accounts (`list_expiring_keys`), DNS filtering profiles, and Gateways.
- Tools accept an object's ID or exact name (Users: ID or email). List tools return `{total, returned, truncated, items}`; the default limit is 100 and the maximum is 1000.
- Tool input schemas use plain JSON Schema types (no `anyOf`/null, no titles), and tool descriptions carry the usage advice, because clients differ in what they accept and not all pass server instructions to the model.
- Current release is v0.4.1 (v0.4.0 added multi-client support).
- Tenant data goes to your AI client, which sends it to whichever model provider it uses; check your data policies first.
- Licensed under Apache License 2.0. Contributions are released under the same license.

## Prerequisites
- Recommended: uv (for `uvx`). Alternatively Python 3.10+ and git for a pip install.
- A Twingate API key with Read-only permission (Admin Console → Settings → API → Generate Token → Read)
- Node/npx only if you use the MCP Inspector

## Usage / Step-by-Step
1. Choose how to run it:
   - Recommended, `uvx` (no install path needed): command `uvx`, args `--from git+https://github.com/Twingate-Solutions/twingate-mcp.git@v0.4.1 twingate-mcp`.
   - Or pip:
     ```bash
     python3 -m venv ~/.twingate-mcp
     ~/.twingate-mcp/bin/pip install "git+https://github.com/Twingate-Solutions/twingate-mcp.git@v0.4.1"
     ```
     and use `~/.twingate-mcp/bin/twingate-mcp` (Windows: `%USERPROFILE%\.twingate-mcp\Scripts\twingate-mcp.exe`) as the command.
2. Register with Claude Code:
   ```bash
   claude mcp add --scope user twingate --env TWINGATE_NETWORK=acme.twingate.com --env TWINGATE_API_KEY=<read-only key> -- uvx --from git+https://github.com/Twingate-Solutions/twingate-mcp.git@v0.4.1 twingate-mcp
   ```
   For a tgcli session, use `--env TGCLI_SESSION=<session name>` instead of the two `TWINGATE_*` variables.
3. For other clients, the README has setup sections for Claude Desktop (`claude_desktop_config.json`), Cursor, VS Code (choose GitHub Copilot as the chat agent; other agents don't use `mcp.json`), Windsurf, Gemini CLI, GitHub Copilot CLI, Grok Build (`grok mcp add`), and Codex CLI (`~/.codex/config.toml`, also read by the ChatGPT desktop app). Start a new chat or session after adding the server.
4. For several tenants, add one server per tenant and name the tenant in your question.

## Configuration Values
| Variable | Meaning |
|---|---|
| `TWINGATE_NETWORK` | Tenant domain, e.g. `acme.twingate.com` or `acme.us2.twingate.com`; a bare `acme` means `acme.twingate.com` |
| `TWINGATE_API_KEY` | Read-only API key for the tenant |
| `TGCLI_SESSION` | Name of a session saved by `tgcli auth login` (read from the OS keychain); use instead of the two above |

## Gotchas
- Pass settings with `--env` and put the server command after `--`. Otherwise Claude Code treats the variable assignment as the program and fails with `Executable not found in $PATH`.
- Most client configs are plain-text files, so a key written into them is stored in plain text. Prefer a tgcli session, or the client's secret support (VS Code password prompt, `${env:...}` in Cursor, `$VAR` in Gemini CLI, `${VAR}` in Copilot CLI, `env_vars` in Codex).
- Keychain sessions need a desktop keychain; they don't work in Docker or on headless Linux.
- If Claude Desktop can't find `uvx`, use its full path; desktop apps may not inherit your shell `PATH`.
- Gemini CLI only starts MCP servers in trusted folders, and its free Google sign-in no longer works; use Vertex AI or a `GEMINI_API_KEY`.
- Each list reads the whole collection, so large tenants can be slow. Rate limiting is retried automatically.
- `user_access` reports access through Group membership only; use `get_resource` for per-grant Security Policies.
- No Network Events or audit data, because the Admin API does not expose them.
- Test against a non-production tenant first.
- Contributions that add tools which change a tenant are not accepted.

## Related Docs
- Twingate Admin API docs (https://www.twingate.com/docs/api-overview)
- tgcli (https://github.com/Twingate-Labs/Twingate-CLI)
- GitHub Issues (https://github.com/Twingate-Solutions/twingate-mcp/issues)
- MCP (https://modelcontextprotocol.io)
- uv (https://docs.astral.sh/uv/getting-started/installation/)
- In-repo: CHANGELOG.md, AGENTS.md, SECURITY.md, LICENSE