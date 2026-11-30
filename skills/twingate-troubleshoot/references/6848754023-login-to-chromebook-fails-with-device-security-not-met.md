---
source: https://help.twingate.com/articles/6848754023-login-to-chromebook-fails-with-device-security-not-met
type: help
fetched: 2026-11-29
source_version: ca864c0792f5a1bf7aa8ba78ecf0a591cc444ed63c88468ff01191c7c80b5755
trust: official
---

# Page Title
Login to Chromebook fails with "Device Security not met"
(Source: https://help.twingate.com/articles/6848754023-login-to-chromebook-fails-with-device-security-not-met)

## Summary
Chromebook logins fail with "Device Security not met" when a Device Security Posture Check includes a Biometric configuration criterion. ChromeOS APIs limit biometric reporting, so Twingate cannot reliably validate biometrics on ChromeOS. No supported workaround exists.

## Key Information
- **Applies to:** Twingate Client component; all Google Chromebook models; all Chrome OS versions.
- **Symptom:** Posture check fails with the message "Device Security not met".
- **Trigger:** Biometric configuration is enabled as a criterion in a Device Security posture check that applies to Chromebooks.
- **Root cause:** Limitation in ChromeOS APIs for biometric reporting, not a misconfiguration on the device.
- **Workaround:** None supported for using the biometric posture check on ChromeOS.
- **Page last updated:** about 8 months before the scrape.

## Prerequisites
- Admin access to the Twingate Admin Console to review the device posture/security settings (inferred from context; the page does not state this explicitly).

## Step-by-Step
The page gives no remediation steps. Practical implications (inferred, not stated in the source):
1. Identify the Device Security posture check affecting Chromebook users.
2. Avoid applying a biometric-required check to ChromeOS devices.
3. Consider keeping biometric checks scoped to other platforms only, since ChromeOS cannot satisfy them.

## Configuration Values
None specified in the source.

## Gotchas
- The failure is expected behavior, so troubleshooting the device itself will not resolve it.
- Any policy or resource that requires the biometric check will block all Chromebook users.
- The error message does not mention biometrics, so it is easy to miss the cause. Check whether the posture check includes the biometric criterion.

## Related Docs
No related pages or URLs are listed in the source. Relevant topics to look up in Twingate docs: Device Security Posture Checks, Twingate Client for ChromeOS.