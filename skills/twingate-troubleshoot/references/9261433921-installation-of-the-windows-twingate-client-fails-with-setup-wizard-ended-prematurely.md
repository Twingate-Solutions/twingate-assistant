---
source: https://help.twingate.com/articles/9261433921-installation-of-the-windows-twingate-client-fails-with-setup-wizard-ended-prematurely
type: help
fetched: 2026-11-29
source_version: 2f57744c477e343b8bfea9df42acb877d343bc547b6d18daa39f551b94baad4a
trust: official
---

# Installation of the Windows Twingate Client fails with: "Setup wizard ended prematurely."

## Summary
The Windows Twingate Client installer can fail or roll back with "Setup wizard ended prematurely" for several reasons. The page gives an escalating series of fixes: generate a verbose install log, verify the .NET Desktop Runtime, repair WMI, disable MSI rollback, clean up stale network profile registry entries, and check for OS corruption.

## Key Information
- Applies to supported Windows operating systems and the Windows Client.
- Symptom: the install fails or rolls back, usually with "Setup wizard ended prematurely."
- The EXE installer automatically installs its matching .NET Desktop Runtime. The MSI does not, so the runtime must be installed first.
- .NET requirements by client version:
  - 2024.311 and newer: .NET 8.X Desktop Runtime (https://dotnet.microsoft.com/en-us/download/dotnet/8.0)
  - 2024.297 and older: .NET 6.X Desktop Runtime (https://dotnet.microsoft.com/en-us/download/dotnet/6.0)

## Prerequisites
- Administrator access to the Windows machine (CMD as Administrator).
- The correct .NET Desktop Runtime if installing via MSI.

## Step-by-Step (troubleshooting, in order)
1. **Generate an install log** to narrow the cause:
   `'[path]\TwingateWindowsInstaller.exe' /L*V "TGinstall.log"`
2. **MSI installs:** confirm the correct .NET Desktop Runtime is installed (see versions above).
3. **Repair WMI.** In an administrator CMD run:
   `mofcomp %windir%\system32\wbem\cimwin32.mof`
   Then retry the install.
4. **Disable MSI rollback** following Microsoft's instructions (https://learn.microsoft.com/en-us/windows/win32/msi/disablerollback). Restart, then reinstall.
5. **Remove stale network profile entries:**
   - Uninstall Twingate.
   - Open regedit and browse to `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\NetworkList\Profiles`.
   - Check each GUID key for a `ProfileName` of `Twingate`, and delete every GUID key where it appears.
   - Restart and reinstall.
6. **Check for OS corruption.** In an administrator CMD run `sfc /scannow`, restart, and retry. Microsoft's guide: Use the System File Checker tool to repair missing or corrupted system files (https://support.microsoft.com/en-us/topic/use-the-system-file-checker-tool-to-repair-missing-or-corrupted-system-files-79aa86cb-ca52-166a-92a3-966e85d4094e)

## Configuration Values
- `/L*V "TGinstall.log"`: verbose install logging.
- `preq_share=true` and `/quiet`: silent EXE install including prerequisites.
- Silent install command: `TwingateWindowsInstaller.exe preq_share=true /quiet`

## Gotchas
- Silent installs with prerequisites require the EXE installer with these specific args in this order.
- Only delete registry GUID keys whose `ProfileName` is `Twingate`.
- Disabling MSI rollback is a diagnostic step. Follow Microsoft's instructions carefully.
- In extreme suspected-corruption cases, the page also suggests CCleaner (https://www.ccleaner.com/ccleaner/download).
- Restart after each remediation before retrying.

## Related Docs
- Microsoft: DisableRollback (https://learn.microsoft.com/en-us/windows/win32/msi/disablerollback)
- Microsoft: System File Checker (link above)