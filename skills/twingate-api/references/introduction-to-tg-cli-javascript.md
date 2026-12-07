---
source: https://www.twingate.com/docs/introduction-to-tg-cli-javascript
type: docs
fetched: 2026-12-06
source_version: 095b174b0160bf959626b4c8e7584ece71efccc49d862a459c0e86833cd824c6
trust: official
---

# Introduction to the Twingate JavaScript CLI

## Summary
The `tg` CLI is an open-source JavaScript tool (Node/Deno) that wraps the Twingate GraphQL APIs. It manages users, groups, resources, networks, connectors, devices, policies, and service accounts, and supports export and import of account data. Pre-built binaries are available for Windows, macOS, and Linux.

## Key Information
- Maintained outside Twingate product engineering. Support goes through the project's GitHub issues page (https://github.com/Twingate-Labs/tg-cli/issues).
- A Python CLI alternative exists: Python CLI (https://www.twingate.com/docs/introduction-to-the-python-cli).
- Top-level commands: `export`, `import`, `resource`, `group`, `user`, `network`, `connector`, `device`, `service`. The page also documents a `policy` command.
- Every command prompts for Twingate account and API key, with an option to save them to a config file.
- Resources, groups, and users can be referenced by name or ID, except where noted below (users by ID, service accounts by ID).

## Prerequisites
- Twingate account name and API key.
- Binary from the GitHub releases page (https://github.com/Twingate-Labs/tg-cli/releases). Unzip it and run `./tg --help`.
- Graphviz (https://graphviz.org/) installed and on PATH, only for `png`/`svg` export.

## Commands
- `user list`
- `group`: `list`, `create <name> [userIds...]`, `remove <id>`, `remove_bulk [groupIds...]`, `add_user`, `remove_user`, `add_resource`, `remove_resource`, `set_policy <group> <policy>`, `copy <source> <destination>`
- `network`: `list`, `create <name>`
- `connector`: `list`, `create <remoteNetworkNameOrId> [name]` (outputs ACCESS_TOKEN and REFRESH_TOKEN)
- `resource`: `list`, `create <remoteNetworkNameOrId> <name> <address> [groups...]`, `remove <id>`, `remove_bulk`, `add_group`. The page's examples also show `remove_group`, which is missing from the help output.
- `device list`
- `policy`: `list`, `add_group <policy> [groups...]`
- `service`: `list`, `create <name> [resources...]`, `remove <id>`, `add_resource <serviceAccountId> [resources...]`, `key_create <serviceAccountId> <keyName> <expirationTimeInDays>`

## Configuration Values
Global options:
- `-a, --account-name <string>`
- `-l, --log-level` (default `INFO`; values: TRACE, DEBUG, INFO, WARN, ERROR, SEVERE, FATAL, QUIET, SILENT)

Export options:
- `-f, --format` (`xlsx` (default), `json`, `dot`, `png`, `svg`)
- `-o, --output-file`
- `-n` remote networks, `-r` resources, `-g` groups, `-u` users, `-d` devices

Import options:
- `-f, --file` (required, Excel)
- `-n`, `-r`, `-g`, `-d`
- `-s, --sync` (sync entities with the same natural identifier)
- `-y, --assume-yes`

Example: `./tg export -r -f json` exports resources only, as JSON.

## Gotchas
- Users must be referenced by user ID, not email, when creating groups or adding users.
- Users, resources, groups, and remote networks must already exist before you reference them.
- `policy add_group` replaces any security policy already assigned to those groups.
- A service account can't be removed until it has 0 active keys.
- `key_create` output includes a private key. Store it securely.
- Saved account and API key are written to a local config file, so protect it.
- `group copy` copies the source group's users to the destination group.

## Related Docs
- Python CLI (https://www.twingate.com/docs/introduction-to-the-python-cli)
- tg-cli GitHub releases (https://github.com/Twingate-Labs/tg-cli/releases)
- tg-cli GitHub issues (https://github.com/Twingate-Labs/tg-cli/issues)