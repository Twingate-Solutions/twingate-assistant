---
source: https://help.twingate.com/articles/3973356701-windows-client-freezes-after-clicking-join-network
type: help
fetched: 2026-11-29
source_version: 61786734af9ad431e0e4e15fface97083cd7b99a071dacd29065389e226b335a
trust: official
---

# [Windows Client] Freezes after clicking join network

## Summary
The Twingate Windows Client appears to freeze after the user clicks "Join Network" because the Twingate service can't complete device posture data collection. The cause is a corrupt WMI win32 repository. Recompiling the win32 MOF file restores WMI and fixes the issue.

## Key Information
- **Symptoms:**
  - The client freezes after clicking join network.
  - `%LOCALAPPDATA%\Twingate\logs\Twingate.Service.log` shows the sequence: join network validation `Ok`, then state `Authenticating`, then `RunPreconnectionChecks`, then `DevicePostureDataProvider.GenerateClientData`, then an `[ERROR]` of `System.ServiceModel.CommunicationObjectFaultedException` (the ServiceChannel is in the Faulted state).
  - Twingate errors appear in Windows Event Viewer under Application.
  - PowerShell can't return system info, e.g. `gwmi Win32_DISKDRIVE | select *` fails.
- **Cause:**
  - The Twingate service fails to start because it can't complete the posture checks that verify the OS and hardware.
  - It pulls this data from the win32 repository in WMI (Windows Management Instrumentation).
  - The WMI repository can become corrupt after improper shutdowns, bluescreens, or application crashes.

## Prerequisites
- Administrator access to Windows (elevated command prompt).

## Step-by-Step
1. Confirm the symptom: run `gwmi Win32_DISKDRIVE | select *` in PowerShell. Failure to return data points to WMI corruption.
2. Open an administrative command prompt.
3. Recompile the win32 MOF (Managed Object Format) file:
   ```
   mofcomp %windir%\system32\wbem\cimwin32.mof
   ```
4. Re-test the PowerShell command, then retry joining the network in the Twingate Client.

## Configuration Values
- Log file: `%LOCALAPPDATA%\Twingate\logs\Twingate.Service.log`
- MOF file: `%windir%\system32\wbem\cimwin32.mof`
- Command: `mofcomp`

## Gotchas
- The command must run from an **administrative** prompt.
- The freeze is a symptom of the service failing, not a network or auth problem. The log shows validation succeeding before the fault.
- The source doesn't say whether a Twingate service or client restart is needed after the fix. Retry the join, and restart the client if the problem persists.

## Related Docs
- WMI overview (https://docs.microsoft.com/en-us/windows/win32/wmisdk/about-wmi)
- Managed Object Format (MOF) (https://docs.microsoft.com/en-us/windows/win32/wmisdk/managed-object-format--mof-)