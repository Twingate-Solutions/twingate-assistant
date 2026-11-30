---
source: https://github.com/Twingate-Solutions/twingate-connector-hyperv
type: github
fetched: 2026-11-29
source_version: 2683b5ab2b76d882bc52d47dce3c81191542b38f
trust: official
---

# Twingate Connector — Hyper-V Deployment Scripts

## Summary
PowerShell scripts that deploy and manage Twingate Connectors as Ubuntu 24.04 Gen2 Hyper-V VMs on Windows Server, using the Twingate API and cloud-init. This is an example project provided as-is, with no support or warranty (Apache 2.0). Review and test the code before any production use.

## Key Information
- `Deploy-TwingateConnector.ps1` supports six actions: Deploy, Remove, UpdateConnector, UpdateOS, List, FixVM.
- `Reset-TwingateConnectorEnvironment.ps1` removes all `TG-Connector-*` VMs, their files, and the `TwingateExternalSwitch` vSwitch after a failed run. Cached `images\` and `tools\` are kept.
- VMs are named `TG-Connector-<RemoteNetwork>-<N>`. Connector IDs are stored in the VM Notes field.
- Per-VM files under `VMPath\TG-Connector-<RemoteNetwork>-<N>\`: `disk.vhdx` (20 GB), `cloud-init.iso`, `ssh_key`/`ssh_key.pub` (ED25519), `ssh_user.txt`.
- The default `ubuntu` user is disabled. A random admin user (`tgadm` plus 4 characters) and 24-character password are created and printed at deploy time.
- API calls send a `User-Agent` of the form `twingate-connector-hyperv/<version> (mode=<action>; op=<operation>) PowerShell/<psversion>`. The version can be overridden with `TWINGATE_DEPLOY_VERSION`.
- `legacy-hyperv-deployment/` holds a deprecated disk-image method that needs manual token entry.

## Prerequisites
- Windows Server 2022 or 2025 with the Hyper-V role (the script can install it and prompt for a reboot)
- PowerShell 5.1+ as Administrator
- Internet access (Ubuntu cloud image of about 600 MB and qemu-img.exe are downloaded on first run)
- Twingate API token with Read, Write & Provision scope
- An existing Remote Network in the Admin Console

## Usage / Step-by-Step
```powershell
# Deploy 2 connectors (default)
.\Deploy-TwingateConnector.ps1 -Action Deploy -TwingateNetwork "acme" -RemoteNetwork "Office"

# List VMs (no API needed)
.\Deploy-TwingateConnector.ps1 -Action List

# Update connector package / OS
.\Deploy-TwingateConnector.ps1 -Action UpdateConnector -TwingateNetwork "acme"
.\Deploy-TwingateConnector.ps1 -Action UpdateOS -TwingateNetwork "acme"

# Repair one VM
.\Deploy-TwingateConnector.ps1 -Action FixVM -TwingateNetwork "acme" -VMName "TG-Connector-NY-1"

# Remove all in a Remote Network, or a single VM
.\Deploy-TwingateConnector.ps1 -Action Remove -TwingateNetwork "acme" -RemoteNetwork "Office"
.\Deploy-TwingateConnector.ps1 -Action Remove -TwingateNetwork "acme" -VMName "TG-Connector-NY-1"

# Reset environment (preview, then force)
.\Reset-TwingateConnectorEnvironment.ps1
.\Reset-TwingateConnectorEnvironment.ps1 -Force
```

## Configuration Values
| Parameter | Default | Notes |
|---|---|---|
| `-Action` | required | Deploy, Remove, UpdateConnector, UpdateOS, List, FixVM |
| `-TwingateNetwork` | prompted | Part of the console URL before `.twingate.com` (e.g. `acme` or `acme.us1`) |
| `-ApiToken` | prompted | String or SecureString |
| `-RemoteNetwork` | prompted | Deploy, Remove |
| `-ConnectorCount` | `2` | Deploy only |
| `-VMPath` | `C:\TwingateConnectors` | VM files, images, tools |
| `-VMCpu` | `1` | Deploy only |
| `-VMMemory` | `2147483648` | Bytes, Deploy only |
| `-VSwitch` | auto-detect | External vSwitch name |
| `-VMName` | none | Required for FixVM, optional for Remove |

## Gotchas
- UpdateConnector and UpdateOS find VMs by the `TG-Connector-*` pattern and update them sequentially over SSH, checking for `ALIVE` after each.
- FixVM may create a net-new connector. The old record stays in the Admin Console and is flagged in an "ACTION REQUIRED" notice for manual removal.
- If the API delete fails during Remove, local VM cleanup still proceeds with a warning.
- Save the printed VM credentials if you need console access.
- Tests in `tests/` (Pester 5+ and a bash bootstrap-retry test) are local only, not in CI.

## Related Docs
- `legacy-hyperv-deployment/` (deprecated method)
- `tests/` directory
- LICENSE (Apache 2.0)