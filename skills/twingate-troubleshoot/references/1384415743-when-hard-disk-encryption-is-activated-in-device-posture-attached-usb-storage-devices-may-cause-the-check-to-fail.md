---
source: https://help.twingate.com/articles/1384415743-when-hard-disk-encryption-is-activated-in-device-posture-attached-usb-storage-devices-may-cause-the-check-to-fail
type: help
fetched: 2026-12-14
source_version: 41783a27a42dabe8e29ad57ba1d6aaac435d0e42af99438fd40dd07d5fcad204
trust: official
---

# [Windows Client] Disk encryption posture check fails when an unencrypted external drive is connected

## Summary
When a Device Security policy requires disk encryption, the Twingate Windows Client checks that the system drive and all other non-removable drives are BitLocker-encrypted. An unencrypted external SSD or HDD, which Windows may classify as a local disk, can make the check fail even when the system drive is encrypted.

## Key Information
- Applies to: Twingate Client / Device Security, Windows.
- The check evaluates every drive Windows classifies as a local (non-removable) disk.
- External SSDs and hard drives may be classified as local disks and are then evaluated.
- USB flash drives are usually classified as removable and are not evaluated.
- Only BitLocker encryption is recognised. Drives encrypted with other products fail the check.
- Client versions earlier than 2026.239 treat a locked BitLocker drive (protection status unknown) as unencrypted. Windows Client 2026.239 fixes this, so locked encrypted drives pass.

## Prerequisites
- A Device Security policy that requires disk encryption.
- Windows Client with access to its Troubleshoot info and logs.

## Symptoms
- Connection fails with "Authentication Blocked – Device security not met. This device does not meet the minimum security requirements to access this Network."
- Client Troubleshoot info shows `Block reason: Device posture`.
- Client logs show: `Service posture data collected. {"IsHardDriveEncryptionEnabled":false, ...}`
- The failure starts when an external drive is connected and clears when it is disconnected.

## Step-by-Step Resolution
1. Identify any connected external SSD or hard drive (not a USB flash drive).
2. Either encrypt it with BitLocker or disconnect it while using Twingate.
3. If the drive is already encrypted but locked, update the Client to 2026.239 or later, or unlock the drive.
4. If the check still doesn't clear, quit and relaunch the Twingate Client, then retry.
5. If it still fails, contact Support with your Client logs.

## Configuration Values
- Log field: `IsHardDriveEncryptionEnabled` (false indicates the check failed)
- Troubleshoot field: `Block reason: Device posture`
- Fixed in Client version: 2026.239

## Gotchas
- The system drive being encrypted is not enough. Any non-removable drive that isn't BitLocker-encrypted fails the check.
- Non-BitLocker encryption tools are not recognised.
- Locked BitLocker drives fail on Clients older than 2026.239.
- Symptoms can appear intermittently, tied to when the external drive is connected.

## Related Docs
- Device Security Posture Checks (https://www.twingate.com/docs/device-posture-checks)
- Windows Client 2026.239 release notes (https://www.twingate.com/changelog/clients#windows-2026-239-release)