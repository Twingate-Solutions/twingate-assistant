---
source: https://help.twingate.com/articles/8933604231-access-being-denied-to-macos-users-due-to-screen-lock-posture-check
type: help
fetched: 2026-12-14
source_version: eb045dc98eea4e0a48709dd407d825d5aa0b5b478e7f97242adeda966daea5cf
trust: official
---

# Page Title
[MacOS Client] Biometric posture check fails when Twingate starts in clamshell mode

## Summary
When a Device Security policy requires biometric configuration, a MacBook in clamshell mode (lid closed, external display) can fail the posture check because macOS disables Touch ID with the lid closed. The Client caches the last successful biometric result while running, but the cache is cleared on quit or restart. Starting Twingate in clamshell mode therefore leaves no cached value to use.

## Key Information
- **Applies to:** Twingate Client and Device Security, on macOS.
- **Symptoms:**
  - Sign-in or Resource access fails with "Device security not met" or "Device requirements not met", even though Touch ID is set up.
  - Typically occurs after a Mac restart, or after Twingate is quit and reopened, while the lid is closed.
- **Log signature:** `Unable to evaluate DeviceOwnerAuthenticationWithBiometrics policy, error - systemCancel, will return cached value`
- **Cause:**
  - macOS disables Touch ID in clamshell mode unless a keyboard with Touch ID is connected.
  - The Client remembers the last successful biometric check while it runs, so closing the lid after a successful check does not cause failure.
  - Quitting Twingate or restarting the Mac clears that remembered result. If Twingate starts with the lid already closed, biometrics are reported as not available.

## Prerequisites
- A Device Security policy that requires biometric configuration.
- A MacBook with Touch ID configured, used in clamshell mode.

## Step-by-Step (Resolution)
Use either option:
1. **Open the lid when starting Twingate**
   1. After a restart, or after reopening Twingate, open the lid.
   2. Connect to Twingate.
   3. Once connected, close the lid and continue in clamshell mode.
2. **Use a keyboard with Touch ID**
   - Pair an Apple Magic Keyboard with Touch ID with the Mac. Biometrics stay available with the lid closed.

## Configuration Values
None. This is a device and behavior issue, with no env vars, CLI flags, or API parameters.

## Gotchas
- The cache lasts only while the Client is running. Any quit or restart requires a fresh biometric check.
- The failure appears even though Touch ID is correctly configured, so it is easy to misdiagnose as a policy or enrollment problem.
- Check the Client logs for the `systemCancel` error to confirm this cause.
- If the check still fails with the lid open, contact Support and include your Client logs.

## Related Docs
- Twingate Device Security policies (no URL in source)
- Twingate Support, for log submission (no URL in source)