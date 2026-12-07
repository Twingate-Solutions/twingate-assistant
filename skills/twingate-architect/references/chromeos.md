---
source: https://www.twingate.com/docs/chromeos
type: docs
fetched: 2026-12-06
source_version: 657a106624ffaf72414c922e7eefa25e7505dbea6b31f8eb02bb19f53dd80cf8
trust: official
---

# ChromeOS

## Summary
The Twingate Client on ChromeOS is the Android app, installed from the Google Play Store and run through ChromeOS's Android compatibility layer. Users connect by entering their Twingate Network name and authenticating with their identity provider. Several device posture checks are unavailable on ChromeOS because of this architecture.

## Key Information
- The client is the Android app running in ChromeOS's Android compatibility layer.
- Once connected, the app can be closed and left running. It does not affect regular internet browsing and only intercepts traffic destined for private Resources.
- Authentication opens a browser window for the identity provider. The window closes automatically afterward, and the client shows it is online.
- If the user is already authenticated with the IdP, they usually will not need to log in again.
- Posture checks that are **not supported** on ChromeOS:
  - **Screen lock**: ChromeOS does not allow querying it.
  - **Biometric configuration**: ChromeOS does not expose biometric status to Android apps as native Android does.
  - **Hard drive encryption**: ChromeOS manages disk encryption at the OS level, separate from the Android layer, so the app cannot report it.

## Prerequisites
- A ChromeOS device with Google Play Store access (Android app support).
- The name of your Twingate Network.
- Credentials for your organization's identity provider.

## Step-by-Step
1. Install Twingate from the Google Play Store (search "Twingate") or go to get.twingate.com (https://get.twingate.com).
2. Open the app and enter your Twingate Network name.
3. Tap **Connect**.
4. Authenticate with your identity provider in the browser window that opens.
5. Confirm the client shows it is online. You can then close the app and leave it connected.

## Configuration Values
None. There are no environment variables, CLI flags, or API parameters. The only input is the Twingate Network name.

## Gotchas
- Do not create access policies that require screen lock, biometric, or disk encryption posture checks for ChromeOS devices. These checks cannot be reported, so the devices will likely fail them. (This is an inference from the unsupported-check list.)
- Posture check availability on standard Android devices does not carry over to ChromeOS.

## Related Docs
- Twingate device posture checks documentation (no URL given in source)
- Twingate Android client documentation (no URL given in source)