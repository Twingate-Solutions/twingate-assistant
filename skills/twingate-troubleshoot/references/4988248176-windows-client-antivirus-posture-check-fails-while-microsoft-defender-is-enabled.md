---
source: https://help.twingate.com/articles/4988248176-windows-client-antivirus-posture-check-fails-while-microsoft-defender-is-enabled
type: help
fetched: 2026-12-06
source_version: 1f84c65270fb6dfd996295ee60940006246109bd26a8bf758941ad4762744501
trust: official
---

# Page Title
[Windows Client] Antivirus Posture Check Fails While Microsoft Defender Is Enabled

## Summary
The Twingate Antivirus device posture check can report antivirus as not enabled even though Microsoft Defender is running normally. The cause was a Microsoft issue in which Windows Security Center (WSC) misreports antivirus state. Microsoft fixed it in Defender platform version 4.18.26080.4, so the resolution is to update Defender. No Twingate change or Client upgrade is needed.

## Key Information
- Applies to the Twingate Client on Windows 10, Windows 11 (all supported versions), and Windows Server.
- Microsoft attributes the issue to Defender platform 4.18.26070.9 (released Aug 5, 2026). Devices between 4.18.26070.9 and 4.18.26080.4 can be affected.
- The fix shipped in 4.18.26080.4 (Sept 17, 2026). Microsoft marked the advisory Resolved on Sept 30, 2026.
- It is not caused by a Windows security update and is not tied to a specific Windows build.
- Symptoms:
  - The posture check fails.
  - Users see "Device security not met", or "Block reason: Verified device" in Resource access events.
  - Windows may show notifications that Defender is turned off.
  - The failure persists across sign-outs and Client reinstalls.
  - The set of affected devices can change from day to day.
- Cause: WSC misreports status at service start and keeps the wrong value until the service restarts or the state is changed. Because the value is sampled at each start, the problem looks intermittent.
- `Get-MpComputerStatus`, the `root\SecurityCenter2` WMI class, and the Windows Security app read a different source and often show Defender as healthy. A disagreement with Twingate is expected on affected devices.

## Prerequisites
- Access to the affected device (PowerShell) or to your Defender/endpoint management update channel.
- Admin Console access if you need to change the Device Security Policy.

## Step-by-Step
1. Check the Defender version in PowerShell:
   `Get-MpComputerStatus | Select-Object AMProductVersion, AMEngineVersion`
2. Compare `AMProductVersion` with `4.18.26080.4`. Below it, the device can still be affected. At or above it, the device has the fix.
3. Update Defender through the normal update channel to 4.18.26080.4 or later.

**Stopgap if a device is blocked and cannot update yet:**
1. Open Windows Security > Virus & threat protection > Manage settings.
2. Switch Real-time protection off, then back on.

## Configuration Values
- `AMProductVersion` target: `4.18.26080.4` or later.
- Affected range: `4.18.26070.9` up to (not including) `4.18.26080.4`.

## Gotchas
- The Real-time protection toggle is a stopgap with mixed results. It briefly disables protection, and the state can revert after the Security Center service restarts (for example, after a reboot).
- For many devices, deploy the Defender platform update fleet-wide instead of toggling per device.
- Removing the Antivirus requirement from the Device Security Policy restores access immediately but drops that check for every device on the policy. Use it only as a last resort, and re-enable it once devices are on 4.18.26080.4 or later.
- Earlier guidance said updating Defender was not a fix. That is outdated, and updating is now the correct action.
- Updating the Twingate Client does not help.

## Related Docs
- Windows release health: Incorrect notifications that "Microsoft Defender Antivirus is turned off" (https://learn.microsoft.com/en-us/windows/release-health/status-windows-11-25H2#4956msgdesc)
- Microsoft Defender for Endpoint release notes (https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-releases)