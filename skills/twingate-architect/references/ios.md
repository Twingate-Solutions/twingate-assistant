---
source: https://www.twingate.com/docs/ios
type: docs
fetched: 2026-12-06
source_version: bf63b1d9c386f80da484d0b7fdc4f9995d1d72e531daa5022a4f54965adaba3b
trust: official
---

# iOS

## Summary
This page covers installing the Twingate Client on iOS and connecting it to your organization's Twingate network. Setup involves installing the app, entering your network name, and authenticating through your identity provider.

## Key Information
- The Twingate iOS app is available from the App Store. Search for "Twingate" or use get.twingate.com (https://get.twingate.com).
- The network name looks like `autoco.twingate.com` and is in the welcome email.
- Authentication opens a browser window for your identity provider (IdP). If you are already signed in to the IdP, you usually won't need to log in again.
- After authentication, the browser closes and the Client shows it is online.
- The app can be closed while connected. It does not affect regular internet browsing and only intercepts traffic destined for private Resources.

## Prerequisites
- An iOS device with access to the App Store
- Network name (from the welcome email)
- Credentials for your organization's identity provider

## Step-by-Step
1. Install Twingate from the App Store.
2. Open the app. On first use, enter your network name (e.g., `autoco.twingate.com`).
3. Tap **Join Network**.
4. Tap **Sign in to Connect**.
5. Complete login with your identity provider in the browser window that opens.
6. When the browser closes, confirm the Client shows as online.
7. Optionally close the app. The connection stays active.

## Configuration Values
- Network name: `<your-network>.twingate.com` (the only value the page requires)
- No environment variables, CLI flags, or API parameters are documented on this page.

## Gotchas
- The network name prompt only appears if Twingate has never been set up on the device.
- Authentication relies on an external browser session, so the IdP must be reachable from the device.
- Only traffic for private Resources is routed through Twingate, so don't expect general internet traffic to be affected or tunneled.

## Related Docs
The page does not link to other documentation pages. It only references get.twingate.com (https://get.twingate.com) for the download.