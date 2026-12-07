---
source: https://www.twingate.com/docs/android
type: docs
fetched: 2026-12-06
source_version: 8a61ee6f7c3ac3038a27bc8fde2373ef8bcfc780b579ffb353ce30e2c133d056
trust: official
---

# Page Title
Android (Twingate Client)

## Summary
This page explains how to install the Twingate Client on Android and connect it to a Twingate Network. Users install the app from Google Play, enter their network name, and authenticate through their identity provider in a browser window.

## Key Information
- Install from the Google Play Store by searching for "Twingate", or use get.twingate.com (https://get.twingate.com).
- Minimum supported version: Android 10.
- Authentication happens in a browser window opened by the app, using the identity provider's existing credentials.
- If the user is already authenticated with the identity provider, they usually don't need to log in again.
- After sign-in, the browser window closes and the Client shows it is online.
- The app can be closed while remaining connected. It does not affect regular internet browsing and only intercepts traffic destined for private Resources.

## Prerequisites
- Android device running Android 10 or later.
- The name of your Twingate Network.
- Credentials for the identity provider configured for that network.

## Step-by-Step
1. Install the Twingate app from Google Play (or via get.twingate.com).
2. Open the app and enter your Twingate Network name.
3. Tap **Sign in to connect**.
4. Complete authentication with your identity provider in the browser window that opens.
5. Once the browser closes, confirm the Client shows as online.
6. Optionally close the app. The connection remains active.

## Configuration Values
- None (no env vars, CLI flags, or API parameters). The only input is the Twingate Network name.

## Gotchas
- Devices below Android 10 are unsupported.
- The Client only routes traffic for private Resources, so public internet traffic is unaffected. Don't expect it to act as a full-tunnel VPN.
- Authentication requires a browser, so ensure one is available and can open from the app.

## Related Docs
- No related page links are given in the source.