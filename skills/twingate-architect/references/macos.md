---
source: https://www.twingate.com/docs/macos
type: docs
fetched: 2026-12-06
source_version: ac6111b77cdb955a30b3fb9bdec2646562d5864fa05df43f343fd71d607a48c3
trust: official
---

# macOS Client Installation

## Summary
Covers installing and first-run setup of the Twingate Client on macOS. The Mac App Store version is no longer supported; use the standalone PKG from the Twingate download page. First run walks through required macOS settings, then joining a network and authenticating via your identity provider.

## Key Information
- Mac App Store Client is **no longer supported**. Use the standalone PKG installer from the Twingate download page (https://www.twingate.com/download).
- Native Apple Silicon support is included.
- The onboarding wizard on first launch prompts for three settings and links to the matching macOS settings pane for each:
  - Notifications (strongly encouraged, not required)
  - VPN configurations (required)
  - System extension (required)
- Notifications are used to prompt for additional authentication on sensitive Resources.
- Once connected, Twingate can run in the background. It only intercepts traffic for private Resources and does not affect regular browsing.

## Prerequisites
- Twingate network name (found in the welcome email; pre-filled for returning users)
- Credentials for your identity provider
- Ability to approve VPN configuration and system extension in macOS settings

## Step-by-Step
1. Download the PKG from the Twingate download page (https://www.twingate.com/download) and follow the standalone Client setup directions (https://www.twingate.com/docs/macos-standalone-client).
2. Launch Twingate and complete the onboarding wizard: allow notifications, add the VPN configuration, enable the system extension.
3. (Recommended) Make notifications persistent:
   - Open **System Settings > Notifications**.
   - Under **Application Notifications**, select **Twingate**.
   - Turn on **Allow notifications**.
   - Set alert style to **Persistent** (called **Alerts** on older macOS).
4. Enter your network name (e.g., `autoco`) and click **Join Network**.
5. Choose your identity provider from the drop-down. A browser window opens for authentication.
6. When the browser prompts, click **Open Twingate.app** to activate the Client.
7. The browser closes and the Client shows as online.

## Configuration Values
- Network name: `<network>` (e.g., `autoco`)
- macOS notification alert style: Persistent (or Alerts on older versions)

No env vars, CLI flags, or API params are given on this page.

## Gotchas
- Default macOS banner notifications vanish after a few seconds. If you miss an auth prompt, the only cue is a small red dot on the Twingate menu bar icon.
- You must click **Open Twingate.app** in the browser prompt, or the Client won't activate.
- VPN configuration and system extension must both be enabled or Twingate won't function.
- Managed environments need a few extra installation steps.

## Related Docs
- Twingate download page (https://www.twingate.com/download)
- Standalone Client setup (https://www.twingate.com/docs/macos-standalone-client)
- Managed environment installation (https://www.twingate.com/docs/macos-and-ios)