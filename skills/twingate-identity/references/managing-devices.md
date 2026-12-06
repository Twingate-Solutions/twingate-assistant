---
source: https://www.twingate.com/docs/managing-devices
type: docs
fetched: 2026-12-06
source_version: 1566097be59e7ec9c683034018060f3b22ee97d87d77dc48ecd93c7111326666
trust: official
---

# Device Administration

## Summary
Twingate shows each device a user connects from on the user detail page and in the Devices tab. It displays attributes collected from the device, posture information, and which Trusted Profiles are met. Admins can verify devices (via EDR/MDM integrations or manually) and manage device state (active, archived, blocked) in the Admin Console or via the API.

## Key Information
- **Device attributes** (platform support varies):
  - Name: Windows, macOS, iOS
  - Hostname: Windows, macOS, Linux
  - Make and Model: macOS, Linux, iOS
  - OS name, OS version, Client version, Active state, Connection indicator: all platforms
  - Serial number and Local username: Windows, macOS, Linux
  - Internet Security status: Windows, macOS, Linux
- A green dot on the device icon means the user is currently logged in on that device.
- **Verified devices**: EDR and MDM integrations can mark devices as verified automatically. Admins with the Admin or Helpdesk role can mark devices as manually verified. Verification status can be used in Security Policies, enforceable on any device with the Twingate Client regardless of platform or location.
- **Device states** (set in the Admin Console or API):

| State | Use case | Console visibility | Resource access |
|---|---|---|---|
| Active | Default; in-use devices | Visible | Requires sign in |
| Archived | Old or deprecated devices; no sign-in or Resource access in 90 days | Filtered out | Requires sign in |
| Blocked | Lost, stolen, or deprecated devices | Filtered out | No access |

- New devices default to Active. Access still depends on meeting the relevant Security Policy requirements.
- Devices with no sign-in or Resource access in 90 days are archived automatically. Manual archiving is also possible.
- Archiving signs the user out of the device. Re-authenticating returns the device to Active.
- Blocking signs the user out, prevents signing in again on that device, and removes access to protected Resources.

## Prerequisites
- Admin or Helpdesk role to manually verify devices.
- EDR/MDM integration configured for automatic verification (details not on this page).

## Step-by-Step
Not provided on this page. State changes are made through the Admin Console or API.

## Configuration Values
None listed. The page does not specify API parameters or field names for setting device state.

## Gotchas
- Some attributes are not collected on every platform (e.g., Serial number is not collected on iOS; Name is not collected on Linux).
- Archived and blocked devices are hidden from the default Admin Console view.
- Archived devices still require sign in, but blocked devices cannot sign in at all.
- Archiving or blocking forces immediate sign-out of the user on that device.

## Related Docs
- Device Security Guide (https://www.twingate.com/docs/device-security-guide)
- Manually Verified Devices (https://www.twingate.com/docs/manually-verified-devices)