---
source: https://github.com/Twingate-Solutions/general-scripts
type: github
fetched: 2026-11-29
source_version: a51e93afc71b2bc746d20240693e46a6b598d00f
trust: official
---

# Twingate-Solutions/general-scripts

## Summary
A collection of small, self-contained operational scripts from Twingate Solutions Engineering. They cover client deployment, log/report parsing, gateway setup, and diagnostics. The scripts are reference examples provided as-is, with no support or warranty, and the README says they were developed with help from an LLM-based coding assistant.

## Key Information
- Each folder is its own mini-project with its own README; the top-level README is only an index.
- Folders:
  - `bash-scripts/`: macOS/Linux client diagnostics and admin helpers (Bash).
  - `powershell-scripts/`: Windows client deployment and lifecycle scripts for Intune/MDM (PowerShell).
  - `powershell-scripts/autopilot-scripting/`: headless Windows machines that self-promote to the user-mode client on first logon.
  - `powershell-scripts/hyperv-connector-deployment/`: moved to the Twingate-Solutions/twingate-connector-hyperv repo (https://github.com/Twingate-Solutions/twingate-connector-hyperv).
  - `twingate-headless-client-gateway/`: configures a Linux box as a whole-network Twingate gateway and DNS for IoT/unmanaged devices (Bash).
  - `filter-network-events-report/`: filters a Network Events report CSV to a single user's events (Python).
  - `unique_ports/`: extracts unique host:port combinations accessed, from a Network Events report (Python).
  - `remove-users/`: bulk-removes all users from a Twingate group via the Twingate CLI (Bash, Linux/macOS).
  - `internet-security-include-only-group/`: populates an exclude group from an include group for an Internet Security rollout via the Twingate CLI (Bash, Linux/macOS).
  - `keycloak-group-sync/`: one-way sync of Keycloak group membership into Twingate groups (Python). The Keycloak integration is OIDC sign-in only, with no SCIM.
- License: Apache 2.0.

## Prerequisites
- Depend on the folder: Bash, PowerShell, or Python, and the Twingate CLI for `remove-users/` and `internet-security-include-only-group/`.
- Details are in each folder's README.

## Usage / Step-by-Step
1. Pick the folder matching your task and platform from the index.
2. Read that folder's README for purpose and usage.
3. Review the code and test it on a throwaway system.
4. Adapt it to your environment before any production use.

## Configuration Values
The top-level README lists no specific env vars, flags, or API parameters. Twingate API tokens and service keys should be passed at runtime (arguments, environment variables, or a local file excluded from git). See each folder's README for the exact inputs.

## Gotchas
- No support or warranty; the scripts are templates, not turnkey products.
- Never hardcode or commit API tokens or service keys.
- The Hyper-V connector deployment content is no longer in this repo.
- The Keycloak sync is one-way and does not use SCIM.

## Related Docs
- `CONTRIBUTING.md`: the pattern for adding new scripts (one folder, one README).
- `LICENSE`: Apache 2.0 terms.
- twingate-connector-hyperv repo (https://github.com/Twingate-Solutions/twingate-connector-hyperv)