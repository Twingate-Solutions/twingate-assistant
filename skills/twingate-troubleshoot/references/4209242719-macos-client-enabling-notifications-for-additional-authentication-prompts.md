---
source: https://help.twingate.com/articles/4209242719-macos-client-enabling-notifications-for-additional-authentication-prompts
type: help
fetched: 2026-11-29
source_version: 4c632e7a21fb447627c15e6cff348b35c1ad0f16dcf0e2263a516d3028122301
trust: official
---

# Page Title
macOS Client: Enabling Notifications for Additional Authentication Prompts

## Summary
The Twingate macOS Client uses system notifications to prompt users for additional authentication (2FA) when a Security Policy requires it. If notifications are disabled for Twingate, those prompts may not appear. This page explains how to enable them in macOS settings.

## Key Information
- Applies to: Twingate Client, macOS.
- Additional authentication prompts defined by Security Policies are delivered via macOS notifications.
- Focus modes (e.g., Do Not Disturb) can block these prompts, even when notifications are otherwise enabled.
- The recommended alert style is **Alerts**.
- Page last updated roughly 8 months before scraping.

## Prerequisites
- Signed in as the macOS desktop user.
- Twingate macOS Client installed (it must appear in the Notifications list).

## Step-by-Step
1. While signed in as the macOS desktop user, click the **Apple icon** at the top left of the screen.
2. Click **System Preferences**.
3. Click **Notifications & Focus**.
4. Scroll down and click **Twingate**.
5. Enable the **Allow Notifications** toggle.
6. Set the Twingate alert style to **Alerts**.
7. Configure optional alerts as desired.

## Configuration Values
- No env vars, CLI flags, or API parameters.
- macOS settings:
  - Allow Notifications: **On**
  - Alert style: **Alerts**

## Gotchas
- Focus settings such as Do Not Disturb can suppress the authentication prompt. Check Focus configuration if users report missing prompts.
- The menu names reflect the source page's wording ("System Preferences", "Notifications & Focus"). Newer macOS versions may label these differently (e.g., System Settings), so the path may vary.
- Without the **Alerts** style, a notification may disappear automatically and the user could miss the prompt (the page recommends Alerts).

## Related Docs
- Twingate Security Policies (2FA / additional authentication), no URL given in the source.