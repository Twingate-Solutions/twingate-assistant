---
source: https://www.twingate.com/docs/twingate-cli
type: docs
fetched: 2026-12-27
source_version: 4f5a8653ab50924ab1ad4942b8d980a88674ce59ade90f7d5998ba95da93204f
trust: official
---

# Twingate CLI

## Summary
The `twingate` command ships with the Twingate Client on macOS, Windows, and Linux and controls the same Client as the desktop app. It handles connecting, account management, Resource listing/auth/sync, Exit Networks, Client settings, updates, and shell completion. It replaces the classic Linux CLI commands (`setup`, `start`, `stop`, `resources`).

## Key Information
- No separate download; installed with the Client. Verify with `twingate --version`.
- macOS CLI path: `/usr/local/bin/twingate`.
- Global options: `-h/--help`, `-V/--version`.
- `status`, `resource list`, `account list`, `exit-network list` accept `-o/--output text|json` and `-v/--verbose`. Use `json` in scripts; text format may change between versions.
- Core commands: `connect [ACCOUNT]`, `disconnect`, `status`, `resource list [--all]`, `resource auth <RESOURCE>`, `resource sync [RESOURCE] [--type kube|ssh]`, `account add|list|switch|remove`, `exit-network list|set|off|status`, `update [--check]`, `completion [SHELL]`, `help [COMMAND]`.
- `twingate status --output json` fields: `state`, `network`, `user`, `internet_security`, `exit_network`, `client_version`.
- Resource sync writes Kubernetes entries to the first file in `KUBECONFIG` (or `~/.kube/config`) and SSH `@cert-authority` entries to `~/.ssh/known_hosts`.
- Exit Networks require the Enterprise plan.

## Prerequisites
- Twingate Client installed for your platform.
- A new terminal window after install.
- For headless use: a Service Account and service key.

## Configuration Values
`twingate config <setting> [value]` (no value prints the current setting):
- `collect-detailed-logs [true|false]`
- `share-crash-report [true|false]`
- `enable-local-telemetry [true|false]`
- `ssh [true|false]`: automatic SSH Resource sync
- `kube [true|false]`: automatic Kubernetes sync
- `tun [true|false]`: Linux only
- `http-proxy [IP:PORT|off]`: Linux only, e.g. `127.0.0.1:9999`

## Common Workflows
- Script connect: `twingate connect acme.twingate.com`, then `twingate status --output json` and check `state` is `Connected`.
- Switch networks: `twingate account list`, `twingate account switch acme-staging`, `twingate connect`.
- Headless: `twingate account add ./service-key.json`, `twingate connect`, `twingate resource list --output json`. A key can also be piped to `twingate account add` via stdin.
- Switch Linux from TUN to proxy only: `twingate config http-proxy 127.0.0.1:9999`, `twingate config tun false`, `twingate connect`.
- Support logs: `twingate config collect-detailed-logs true`, reproduce, then set to `false`.
- Shell completion: `twingate completion [bash|zsh|powershell]` prints setup lines and doesn't modify files. Bash: `source <(COMPLETE=bash twingate)` in `~/.bashrc`.

## Gotchas
- `tun` and `http-proxy` changes apply only after the next `twingate connect`.
- At least one Linux network mode must stay on; enable the proxy before disabling TUN.
- A proxy on `0.0.0.0` accepts connections from any reachable host; prefer `127.0.0.1`.
- If multiple accounts share a network, use the short ID from `account list` for `switch`/`remove`.
- `resource sync` with a RESOURCE argument can't be combined with `--type`; SSH Resources only sync all at once.
- Service keys grant access to all of the Service Account's Resources; store them in a secrets manager, not source control.
- Shell completion for PowerShell requires version 7+.
- Quote Exit Network names containing spaces.

## Related Docs
- Linux Client (https://www.twingate.com/docs/linux) (classic commands)
- Twingate Client (https://www.twingate.com/docs/clients)
- Security Policies (https://www.twingate.com/docs/security-policies)
- Headless Clients / services (https://www.twingate.com/docs/services-headless-clients)
- Privileged Access for SSH (https://www.twingate.com/docs/pam-ssh)
- Sync kubeconfig (https://www.twingate.com/docs/pam-kubernetes#sync-kubeconfig)
- Userspace Networking (https://www.twingate.com/docs/linux-userspace-networking)
- Exit Networks (https://www.twingate.com/docs/exit-networks)
- Troubleshooting (https://www.twingate.com/docs/how-to-troubleshoot)