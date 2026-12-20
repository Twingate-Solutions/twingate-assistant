---
source: https://github.com/Twingate-Solutions/general-scripts
type: github
fetched: 2026-12-20
source_version: f12f5006c74c9911f202f2c88d51992a5392bcfc
trust: official
---

# Twingate-Solutions/general-scripts

## Summary
A collection of small, self-contained operational scripts from Twingate Solutions Engineering, covering client deployment, log/report parsing, gateway setup, and diagnostics. The top-level README is only an index; each folder has its own README with purpose and usage. The scripts are reference examples, provided as-is with no support or warranty.

## Key Information
- Each folder is its own mini-project with its own README.
- Folder index:
  - `bash-scripts/`: macOS/Linux client diagnostics and admin helpers (Bash).
  - `powershell-scripts/`: Windows client deployment and lifecycle scripts for Intune/MDM (PowerShell).
  - `powershell-scripts/autopilot-scripting/`: headless Windows machines that self-promote to the user-mode client on first logon.
  - `powershell-scripts/hyperv-connector-deployment/`: moved to Twingate-Solutions/twingate-connector-hyperv (https://github.com/Twingate-Solutions/twingate-connector-hyperv).
  - `twingate-headless-client-gateway/`: configure a Linux box as a whole-network Twingate gateway plus DNS for IoT/unmanaged devices (Bash).
  - `filter-network-events-report/`: filter a Network Events report CSV to one user's events (Python).
  - `unique_ports/`: extract unique host:port combinations accessed, from a Network Events report (Python).
  - `remove-users/`: bulk-remove all users from a Twingate group via the Twingate CLI (Bash, Linux/macOS).
  - `internet-security-include-only-group/`: populate an exclude group from an include group for an Internet Security rollout, via the Twingate CLI (Bash, Linux/macOS).
  - `keycloak-group-sync/`: one-way sync of Keycloak group membership into Twingate groups (Python). The Keycloak integration is OIDC sign-in only, with no SCIM.
- License: Apache 2.0.
- The scripts were developed with help from an LLM-based coding assistant.

## Prerequisites
Vary by folder; see each folder's README. Likely needs include the Twingate CLI (for the `remove-users` and `internet-security-include-only-group` scripts), Python, Bash, or PowerShell depending on the script, plus a Twingate API token where applicable.

## Usage / Step-by-Step
1. Pick the folder matching your task from the index.
2. Read that folder's README.
3. Test on a throwaway system before any production use.
4. Adapt the script to your environment.

## Configuration Values
None at the top level. Per-script arguments and environment variables are documented in each folder's README.

## Gotchas
- No support or warranty; review and test the code before using it in critical or production environments.
- Scripts are templates, not turnkey products.
- Never hardcode or commit Twingate API tokens or service keys. Pass them at runtime via arguments, environment variables, or a local file excluded from git.
- The Hyper-V connector deployment content is no longer in this repo.

## Related Docs
- CONTRIBUTING.md (pattern for adding new scripts: one folder, one README)
- LICENSE (Apache 2.0)
- Twingate-Solutions/twingate-connector-hyperv (https://github.com/Twingate-Solutions/twingate-connector-hyperv)