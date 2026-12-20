---
source: https://github.com/Twingate-Solutions/twingate-mcp
type: github
fetched: 2026-12-20
source_version: 7bdea5567a5816e4b812c521e215d5828e31c9fb
trust: official
---

<!-- triage: unassigned -->

# twingate-mcp

## Summary
A read-only MCP server for the Twingate Admin API. It lets Claude Code, Claude Desktop, and other MCP clients answer questions about a Twingate tenant, such as Connector health, who can access a Resource, and which Service Account keys are expiring. It is a community tool provided as-is, with no support or warranty, and is not a supported Twingate product.

## Key Information
- Read-only in three ways: the server contains only queries, the client refuses any GraphQL `mutation`, and a Read-only API key lets the tenant enforce it.
- Key secrets and Connector tokens are never returned. There is no telemetry.
- Built on tgcli (https://github.com/Twingate-Labs/Twingate-CLI), reusing its API client and GraphQL queries.
- Requests send the User-Agent `TwingateMCP/<version> TwingatePythonCLI/<tgcli version>`.
- Tools cover Remote Networks, Connectors (including `connector_health_summary`), Resources, Groups, Users, `who_can_access`, `user_access`, Devices, Security Policies, Service Accounts (`list_expiring_keys`), DNS filtering profiles, and Gateways.
- Tools accept an object's ID or exact name (Users: ID or email). List tools return `{total, returned, truncated, items}`; the default limit is 100 and the maximum is 1000.
- Licensed under Apache License 2.0.

## Prerequisites
- Python 3.10+ and git
- A Twingate API key with Read-only permission (Admin Console → Settings → API → Generate Token → Read)
- Node/npx only if you use the MCP Inspector

## Usage / Step-by-Step
1. Create a virtual environment and install a tagged release:
   ```bash
   python3 -m venv ~/.twingate-mcp
   ~/.twingate-mcp/bin/pip install "git+https://github.com/Twingate-Solutions/twingate-mcp.git@v0.3.0"
   ```
2. Register with Claude Code:
   ```bash
   claude mcp add twingate --env TWINGATE_NETWORK=acme.twingate.com --env TWINGATE_API_KEY=<read-only key> -- ~/.twingate-mcp/bin/twingate-mcp
   ```
   Or reuse a tgcli session: `claude mcp add twingate --env TGCLI_SESSION=<session name> -- ~/.twingate-mcp/bin/twingate-mcp`
3. For Claude Desktop, add an `mcpServers` entry to `claude_desktop_config.json` with `command` set to the full path of `twingate-mcp` and the `env` values, then restart.
4. For several tenants, add one server per tenant and name the tenant in your question.

## Configuration Values
| Variable | Meaning |
|---|---|
| `TWINGATE_NETWORK` | Tenant domain, e.g. `acme.twingate.com` or `acme.us2.twingate.com`; a bare `acme` means `acme.twingate.com` |
| `TWINGATE_API_KEY` | Read-only API key for the tenant |
| `TGCLI_SESSION` | Name of a session saved by `tgcli auth login` (read from the OS keychain); use instead of the two above |

## Gotchas
- Pass settings with `--env` and put the server command after `--`. Otherwise Claude Code treats `TGCLI_SESSION=...` as the program and fails with `Executable not found in $PATH`.
- Claude Desktop stores the API key in plain text in its config file; keep the file private.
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
- In-repo: CHANGELOG.md, AGENTS.md, SECURITY.md, LICENSE