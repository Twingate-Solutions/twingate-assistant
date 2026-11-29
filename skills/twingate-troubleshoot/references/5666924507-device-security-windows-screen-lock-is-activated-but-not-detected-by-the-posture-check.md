---
source: https://help.twingate.com/articles/5666924507-device-security-windows-screen-lock-is-activated-but-not-detected-by-the-posture-check
type: help
fetched: 2026-11-29
source_version: 09cf78d6b25cd73e1f63c83a6c075f8e05fb1833d794cb17e27a81bcca11dc8c
trust: official
---

# Page Title
Device Security: Windows screen lock is activated but not detected by the posture check

## Summary
On Windows, the Twingate Client posture check may report screen lock as inactive even though the device has it enabled. Users are then blocked from resources that require screen lock. The check reads a registry-backed value via the Windows API, so the fix is to make sure that value is set to 1.

## Key Information
- **Applies to:** Twingate Client, Windows, all current Windows releases.
- **Symptom:** Users can't access resources that require screen lock, even though it is enabled on the device.
- **Log signature:** `[INFO][client]Client posture data collected. {"IsScreenSaverSecure":false}`
- **Detection method:** Twingate calls `SystemParametersInfo` from `user32.dll` to check screen lock.
- **Underlying setting:** the registry value `ScreenSaverISSecure` under `HKEY_CURRENT_USER\Control Panel\Desktop`.
- **Pass condition:** the device passes the posture check as long as the value is `1`.

## Prerequisites
- Screen Lock configured as a requirement in the resource's access policy or device posture settings.
- Access to the affected user's Windows registry (the setting is per-user, under HKCU).
- A registry backup taken before making any changes (recommended by the page).

## Step-by-Step
1. Check the Twingate Client logs for `"IsScreenSaverSecure":false`.
2. Back up the registry.
3. Open the registry at `HKEY_CURRENT_USER\Control Panel\Desktop`.
4. Check the `ScreenSaverISSecure` value and set it to `1` if it isn't already.
5. Re-run the posture check (for example, by reconnecting the Client) and confirm the log shows `IsScreenSaverSecure` as true.

The source page refers to an example screenshot, which is not included in the scraped text. Step 5 is an inferred verification step, not stated on the page.

## Configuration Values
| Item | Value |
|---|---|
| Registry path | `HKEY_CURRENT_USER\Control Panel\Desktop` |
| Registry value | `ScreenSaverISSecure` |
| Required data | `1` |
| Windows API | `SystemParametersInfo` (`user32.dll`) |
| Log field | `IsScreenSaverSecure` |

## Gotchas
- The setting lives under HKCU, so it applies per user profile. Check it while logged in as the affected user.
- Screen lock can appear enabled in Windows settings while the registry value is not `1`, which causes the posture check to fail.
- Back up the registry before editing, even for minor changes.
- The page does not explain why the value may be unset or what Windows UI setting controls it. Group Policy or other management tooling may also affect it, but the page doesn't say.

## Related Docs
No related links are given in the source material.