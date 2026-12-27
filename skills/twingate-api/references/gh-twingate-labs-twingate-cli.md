---
source: https://github.com/Twingate-Labs/Twingate-CLI
type: github
fetched: 2026-12-27
source_version: 20fa1926ecf3922db57131ea8b5894cd7ead6c24
trust: official
---

# Twingate Admin CLI

## Summary
A Python command-line tool for the Twingate Admin GraphQL API. Covers CRUD operations on remote networks, resources, connectors, groups, users, service accounts, policies, access requests, gateways, certificate authorities, and DNS security settings. Supports multiple tenant sessions, three output formats, and bulk operations like synced-group migration, backup, restore, import, and remove. `resource bypass` converts network Resources to bypass Twingate in one step. The README opens with a warning banner: this is a community tool, provided as-is with no support or warranty, not a supported Twingate product or official documentation, and it can change and delete things in a live tenant. Use a read-only API key unless changes are needed and try new commands on a non-production tenant first.

## Key Information
- Apache License 2.0 (as of v3.2.5; `LICENSE`, `pyproject.toml` and the README badge previously disagreed, with `LICENSE` holding GPL v3 and the others saying MIT). Unreleased: `LICENSE` now starts with the notice `Copyright (c) Twingate Inc. and others`, the repository has a `COPYRIGHT` file, and the missing word "applicable" was restored in the standard Apache 2.0 appendix notice. Python 3.10+ (Python 3.9 dropped in v3.2.4; on 3.9 `pip` refuses to install this version and keeps the previous release)
- Built with Typer (requirement is `typer>=0.12.0`, no `all` extra); uses `keyring` for credential storage
- Output formats: JSON (default), CSV, Pandas DataFrame
- Auto-retries on HTTP 429 with `Retry-After` respect (3 retries max)
- Multi-tenant support via named sessions (**`-s <session>` is required for every command that contacts Twingate; there is no default session**). After `auth login`, `tgcli` prints an example such as `tgcli -s NAME resource list` on stderr.
- Bulk operations: group migration (Synced → Manual), device trust updates, serial-number allowlists, tenant backup, restore, import from backup or custom CSV/JSON files, bulk remove
- `resource bypass -i <id>[,<id>...]`: removes the Security Policy, opens all TCP/UDP ports, allows ICMP and sets `BYPASS_TWINGATE` in one update. Dry run unless `--execute` is given. Output rows record the prior policy and port/ICMP settings. Non-network Resources, unknown or unreadable IDs are reported as blocked; Resources already bypassing are left alone; exit code 1 if any are blocked or refused. `resource routing -m BYPASS_TWINGATE` fails if the Resource has a Security Policy or port/ICMP restriction and now points at `resource bypass`.
- `device list` / `device show` include an `internetSecurityConfiguration` field (Internet Security Client Configuration state, showing whether a Machine Key was reported). Values are `Present` or `None`; the API types it as free text and does not document values, so treat others as unknown. It can lag behind the device (a reboot after deploying `machinekey.conf` may be needed before it shows `Present`), `Present` does not prove DNS filtering is enforced, and there is no server-side filter, so filter CSV/JSON output instead.
- `restore` devices and roles are opt-in (`--include devices`, `--include roles`). Without them nothing changes, but the "Not touched" line names the devices (with owner) and users that differ (up to ten, then "and N more") and says how many changes would loosen security (trusted, unblocked, unarchived, made ADMIN). With the flags, the summary adds a line like `Makes access less strict: ...`. `restore --only` with an unrecognized selector now lists every accepted kind (v3.2.5).
- `import --ca-files` normalizes CRLF line endings to newlines when reading certificate files (v3.2.2)
- CI: GitHub Actions runs tests on pull requests and pushes to `main`, on Linux, macOS and Windows with Python 3.10 and 3.13 (Windows does not block merges yet)
- Shell completion via `tgcli --install-completion` (zsh, bash 4.4+, fish, PowerShell); `-s`/`--session` and `group migrate --group` complete their values
- Standard output carries only results; progress and advice go to standard error. Exit code `0` = success; `1` = API refused a change (printed in full on stdout, reason repeated on stderr) or any failure in a multi-item operation
- `AGENTS.md` gives guidance for AI assistants that run `tgcli` or change its code: never put API keys in chat or commands, show and get approval for any command that changes the tenant, run dry runs before `--execute`, and use the narrowest API key. It also lists known API limits and the release checklist (version in `pyproject.toml`, `src/tgcli/__init__.py` and the README, matched by a CHANGELOG heading).
- Repository layout: `src/tgcli/` holds `main.py`, `client/`, `commands/`, `queries/`, `output/`, `importer/`, `validators/`, `utils/` and modules for backup, backup diff, restore, removal, bypass, name resolution, pagination, completion and UTF-8 text I/O; `tests/` uses a fake tenant (`tests/fake_tenant.py`); `examples/` has import and remove templates; `scripts/` has helper scripts.
- Current release: **v3.2.5**

## Prerequisites
- Python 3.10 or later
- Twingate account with an Admin API token (created in Admin Console under Settings > API; a long string with no fixed prefix, shown only once)
- **Headless/CI Linux only:** `pip install keyrings.alt` + `export PYTHON_KEYRING_BACKEND=keyrings.alt.file.PlaintextKeyring`

## Installation

**macOS / Linux:**
```bash
git clone https://github.com/Twingate-Labs/Twingate-CLI.git
cd Twingate-CLI
python3 -m venv .venv && source .venv/bin/activate
pip install .
```

To install a specific tagged release instead of latest `main`:
```
pip install "git+https://github.com/Twingate-Labs/Twingate-CLI.git@v3.2.5"
```

**Windows (PowerShell):**
```powershell
git clone https://github.com/Twingate-Labs/Twingate-CLI.git
cd Twingate-CLI
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
pip install .
```
Windows notes: credentials go to Windows Credential Manager; if `Activate.ps1` is blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` first; output is always UTF-8 (no `UnicodeEncodeError` for non-English characters); Windows PowerShell 5.1 re-encodes received output using the console code page and saves `>` redirection as UTF-16 — for clean UTF-8 files use PowerShell 7 (`pwsh`), or in 5.1 run `[Console]::OutputEncoding = [System.Text.Encoding]::UTF8` first and use `| Out-File -Encoding utf8 file.csv`; input files given to `tgcli` (e.g. `device list --fileofids`, `ca create --file`, files read by `import`) may be UTF-8 (with or without BOM) or UTF-16. Windows PowerShell 5.1 `>` redirection writes UTF-16 (use PowerShell 7 or `| Out-File -Encoding utf8`). Developed and tested on macOS; Windows support is best-effort.

## Breaking Changes in v3.0.0
- **Delete commands ask for confirmation and refuse without a terminal.** `account`, `connector`, `group`, `gateway`, `network`, `resource`, `user`, `ca`, and `dns-profile` `delete`, and `key delete` / `key revoke`, ask `[y/N]` before acting. **`--yes` (`-y`) skips the