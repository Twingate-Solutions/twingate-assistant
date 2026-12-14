---
source: https://help.twingate.com/articles/9756496886-windows-client-v2026-7-client-fails-connect-unexpected-disconnections-or-client-unresponsive
type: help
fetched: 2026-12-14
source_version: fbdebc5cc803bf075697b1e346b1e7a9bf89f23aa3f0c2c666472b1cd1f7f449
trust: official
---

# Page Title
[Windows Client] v2026.7 | Client Fails Connect, Unexpected Disconnections, or Client Unresponsive

# Summary
Twingate Windows Client version 2026.7 has a known issue where, after a network change event (power on, reboot, sleep/wake), the client can fail to connect, disconnect unexpectedly, or hang. The fix is included in Windows Client 2026.36; upgrade to resolve.

# Key Information
- Applies to: Twingate Client 2026.7, Windows.
- Symptoms:
  - Login fails with "Could not join network".
  - Connection toggle spins, then returns to OFF.
  - Client disconnects shortly after connecting, or cannot connect.
  - Stopping the Twingate service in `services.msc` hangs at "Stopping".
  - Reboot doesn't always recover.
- Cause (edge case): the device isn't on a network right after sign-in, DHCP hasn't assigned config, and no default route exists, so the client can't find a bypass interface or DNS servers. Network initialization fails and the client can stay stuck even after connectivity returns.
- Fix: upgrade to 2026.36.

# Prerequisites
- Ability to install the client (admin rights likely needed; MSI for managed deployments).
- Ability to terminate Twingate processes if the service is in a zombie state.

# Step-by-Step (Upgrade)
1. Quit the client: system tray > Twingate > Quit.
2. In Task Manager, end remaining Twingate processes (`Twingate.exe`, `Twingate.Service.exe`).
3. Download and run the 2026.36 installer:
   - EXE: https://binaries.twingate.com/client/windows/versions/2026.36.4338/TwingateWindowsInstaller.exe
   - MSI (managed deployments): https://binaries.twingate.com/client/windows/versions/2026.36.4338/TwingateWindowsInstaller.msi
   - Latest releases: https://www.twingate.com/download

# Confirming the Issue (Logs)
Open the client in system tray > Client > More > Troubleshoot > View Logs. This opens:
- `%PROGRAMDATA%\Twingate\logs\` (`C:\ProgramData\Twingate\logs`)
- `%LOCALAPPDATA%\Twingate\logs\`

Checks:
- In `Twingate.Service.log`, look for a repeating `failed to initialize libhydra: code -1` after "Start packet manager initialization".
- In `system-events.log` (created after clicking View Logs), look for:
  - A .NET Runtime error from `Twingate.Service.exe` with `System.AccessViolationException` and a stack containing `PktDevice_WFPBlockTrafficOutsideTun`.
  - A Windows Error Reporting `APPCRASH` event with P1 `Twingate.Service.exe`, P2 `2026.7.2078.0`.

# Configuration Values
- Service process: `Twingate.Service.exe`
- Log files: `Twingate.Service.log`, `system-events.log`
- Error string: `failed to initialize libhydra: code -1`

# Gotchas
- The service may be in a zombie state after a fault; you must manually end Twingate processes before upgrading.
- The MSI links in the source are inconsistent: the "Download" and "(MSI)" links point to version 2025.338.1789, while the "Installer" link text implies 2026.36. Verify the MSI version before deploying to managed devices. The 2026.36 MSI URL above follows the EXE's path pattern but should be confirmed on the download page.
- Rebooting alone does not reliably recover the client.

# Related Docs
- Twingate Downloads page (https://www.twingate.com/download)