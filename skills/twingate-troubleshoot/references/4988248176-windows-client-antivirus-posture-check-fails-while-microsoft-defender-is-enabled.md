---
source: https://help.twingate.com/articles/4988248176-windows-client-antivirus-posture-check-fails-while-microsoft-defender-is-enabled
type: help
fetched: 2026-11-29
source_version: 4db691756a3d97ce97bd2811435b4fe6435a258c78b651dd9ed1d6a66ec053cc
trust: official
---

# Page Title
[Windows Client] Antivirus Posture Check Fails While Microsoft Defender Is Enabled

## Summary
The Twingate Antivirus device posture check can report antivirus as not enabled even though Microsoft Defender is running normally. The cause is a Microsoft issue in which Windows Security Center (WSC) misreports antivirus status. Microsoft fixed it in Defender platform version 4.18.26080.4, so updating Defender resolves it. No Twingate change or Client upgrade is needed.

## Key Information
- Applies to the Twingate Client on Windows 10, Windows 11 (all supported versions), and Windows Server.
- Affected Defender platform versions are those between 4.18.26070.9 (released Aug 5, 2026) and 4.18.26080.4.
- The fix shipped in 4.18.26080.4 on Sep 17, 2026. Microsoft marked the advisory Resolved on Sep 30, 2026.
- It is not caused by a Windows security update or a specific Windows build.
- The posture check reads the antivirus state that WSC publishes. WSC samples a wrong value at service start and keeps it until the service restarts or the state is changed manually.
- The problem looks intermittent because the wrong value is sampled at each service start. The set of affected devices can change from day to day.
- Symptoms:
  - Posture check fails.
  - Users see "Device security not met" or "Block reason: Verified device" in Resource access events.
  - Windows may show "Microsoft Defender Antivirus is turned off" notifications.
  - The failure persists across sign-outs and Client reinstalls.
- `Get-MpComputerStatus`, the `root\SecurityCenter2` WMI class, and the Windows Security app read a different source and often show Defender as healthy. This disagreement is expected on affected devices.

## Prerequisites
- Devices must be able to receive Microsoft Defender platform updates through their normal update channel.
- PowerShell is needed to check the version.

## Step-by-Step
**Permanent fix**
1. On the device, run: `Get-MpComputerStatus | Select-Object AMProductVersion, AMEngineVersion`
2. Compare `AMProductVersion` to `4.18.26080.4`. Anything below that can still be affected.
3. Update Defender to 4.18.26080.4 or later through the normal Defender update channel.

**Stopgap (device cannot update yet)**
1. Open Windows Security > Virus & threat protection > Manage settings.
2. Switch Real-time protection off, then on again.
3. Real-time protection is briefly disabled while you do this.

## Configuration Values
- `AMProductVersion`: must be ≥ 4.18.26080.4
- `AMEngineVersion`: returned for reference only

## Gotchas
- Updating the Twingate Client does not help.
- The Real-time protection toggle is a stopgap. Results are mixed, and it does not survive a reboot, because the state reverts when the Security Center service next starts.
- For many devices, deploy the Defender update through your endpoint management channel instead of toggling per device.
- Removing the Antivirus requirement from the Device Security Policy restores access immediately, but it drops the check for every device on that policy. Use it only as a last resort, and re-enable it once devices are on 4.18.26080.4 or later.
- Earlier guidance said updating Defender was not a fix. That is outdated. Updating is now the correct action.

## Related Docs
- Incorrect notifications that "Microsoft Defender Antivirus is turned off" (https://learn.microsoft.com/en-us/windows/release-health/status-windows-11-25H2#4956msgdesc)
- Microsoft Defender for Endpoint release notes (https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-releases)
- Twingate Device Security Policy documentation (no URL in source)