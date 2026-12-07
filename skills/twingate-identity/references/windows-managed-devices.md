---
source: https://www.twingate.com/docs/windows-managed-devices
type: docs
fetched: 2026-12-06
source_version: 5e09b6eb3e0620c27e3adf3d68b636bd5a6455b525fcf1c424533c426e03dba9
trust: official
---

# Windows Managed Devices

## Summary
The Twingate Windows Client ships as an EXE and an MSI, both supporting the same command line parameters, for deployment through MDM tools such as Microsoft Intune. The EXE bundles the required .NET runtime and is the recommended format. The MSI requires the runtime to be installed separately.

## Key Information
- **EXE (recommended):** includes and auto-installs the .NET Desktop Runtime. Download: https://api.twingate.com/download/windows
- **MSI:** does not include the runtime. Download: https://api.twingate.com/download/windows?installer=msi
- **Runtime by Client version (x64):**
  - Releases from Nov 2024 to Oct 22, 2026: .NET 8.0 Desktop Runtime
  - Releases from Oct 22, 2026 onward: .NET 10 Desktop Runtime
- Microsoft ends .NET 8 support on Nov 10, 2026.
- EXE deployments are unaffected by the .NET 10 move. MSI deployments must install .NET 10 before rolling out the new Client.
- Third-party MDMs: deploy the EXE or MSI with the command line options below.
- Chocolatey (Early Access): `choco install twingate`. Packages are not part of the automated release pipeline, so updates may be delayed.
- Changelog: https://www.twingate.com/changelog/clients

## Prerequisites
- MSI deployments: .NET 8.0 or .NET 10 Desktop Runtime (x64), depending on Client version.
  - .NET 10: https://dotnet.microsoft.com/en-us/download/dotnet/10.0
  - .NET 8: https://dotnet.microsoft.com/en-us/download/dotnet/8.0
- An MDM solution, or a script-based deployment method.

## Configuration Values (command line options, both EXE and MSI)
| Option | Effect |
|---|---|
| `/quiet` | Silent install; suppresses dialog and accepts the user terms of service |
| `network=<name>` | Pre-configures the Twingate Network name |
| `auto_update=true` | Reconnects using the existing session after an update |
| `no_optional_updates=true` | Disables user-triggered updates |
| `ncsi_global_dns=true` | Enables NCSI_GlobalDns; use if users see a false "No internet" status while connected |
| `TUN_DRIVER=Wintun` | Selects the Wintun driver. Default is TunTap |

**Example:**
```
TwingateWindowsInstaller.exe /quiet network=beamreach.twingate.com no_optional_updates=true auto_update=true
```
Run on a device that already has the Client, this performs an in-place update. With `auto_update=true`, the user is logged back into the existing session.

## Gotchas
- **Local admin rights:** user-triggered updates require admin authorization.
  - If users have local admin, leave optional updates enabled (the default).
  - If users lack local admin, set `no_optional_updates=true`. Otherwise they get update prompts they can't act on, and you must push updates via MDM.
- Clients older than 12 months are not supported and cannot connect. If you disable user updates, keep a regular MDM update process.
- MSI deployments will break on the .NET 10 Client release if the runtime isn't pre-installed.
- The installer defaults to TunTap if `TUN_DRIVER` is omitted.

## Related Docs
- Windows Client Migration to .NET 10 (https://www.twingate.com/docs/windows-client-dotnet-10)
- Microsoft Intune & Endpoint Manager guide (https://www.twingate.com/docs/deploy-twingate-client-with-microsoft-endpoint-manager)
- Intune custom script guide (https://www.twingate.com/docs/deploy-twingate-client-with-microsoft-endpoint-manager#deploying-the-twingate-client-with-a-custom-script). It has an example script that installs both .NET and the MSI.
- Microsoft Intune app deployment (https://docs.microsoft.com/en-us/mem/intune/apps/apps-windows-10-app-deploy)
- NCSI_GlobalDns policy (https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-ncsi#ncsi_globaldns)
- Twingate user terms of service (https://www.twingate.com/terms/user)
- Chocolatey install instructions (https://chocolatey.org/install)