---
source: https://www.twingate.com/docs/clients
type: docs
fetched: 2026-12-06
source_version: 6fced8bf120d6c055545b842fd5f8eda8ee995054aef582cc809653fb25d8996
trust: official
---

# Client Application

**Source:** https://www.twingate.com/docs/clients

## Summary
The Twingate Client gives users access to a Twingate Network and protects them from threats. It runs on macOS, Windows, Linux, iOS, Android, and ChromeOS. On first launch, users enter only their organization name (the account subdomain).

## Key Information
- Supported platforms: macOS, Windows, Linux, iOS, Android, ChromeOS.
- Setup: enter the subdomain prefix only. For `autoco.twingate.com`, the organization name is `autoco`. This is needed only on first use.
- The Client needs no special permissions. It sets up a local VPN connection to `127.0.0.1` to intercept traffic destined for private Resources.
- End users with install rights can go to get.twingate.com (https://get.twingate.com), which auto-downloads the right Client for their platform.
- Managed devices follow the managed devices docs (https://www.twingate.com/docs/managed-devices).
- Updates are hosted by Twingate (macOS, Windows), public repositories (Linux), the App Store (iOS), or Google Play (Android, ChromeOS).
- The Mac App Store version of the macOS Client is no longer supported. Use the PKG installer instead.
- Historical versions are in the public changelog (https://www.twingate.com/changelog/clients).

## Prerequisites
- A Twingate account and its subdomain.
- Install rights on the device, or a software distribution tool for managed deployments.
- See Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements).

## Download Endpoints
- macOS PKG: `https://api.twingate.com/download/darwin?installer=pkg`
- Windows EXE: `https://api.twingate.com/download/windows`
- Windows MSI: `https://api.twingate.com/download/windows?installer=msi`
- iOS: `https://api.twingate.com/download/ios`
- Android/ChromeOS: `https://api.twingate.com/download/android`
- Linux: use the convenience script (https://www.twingate.com/docs/linux#installation-and-setup), or the package repositories listed in the Linux docs (https://www.twingate.com/docs/linux#manual-client-installation-via-package-management).

## Updating
- Keep Clients current. **Clients older than 12 months are unsupported and cannot connect to the Twingate service.**
- Automate updates where possible. Where users have elevated permissions, the Client can check for and install updates itself.
- With software distribution tools, use these guides:
  - macOS & iOS (https://www.twingate.com/docs/macos-and-ios)
  - Windows (https://www.twingate.com/docs/windows-managed-devices)
- The Client changelog is the source of truth for release changes.

## Configuration Values
- Organization name: the subdomain prefix, e.g. `autoco`.
- Local VPN loopback: `127.0.0.1`.
- MSI vs EXE on Windows is selected with `?installer=msi`. The macOS PKG is selected with `?installer=pkg`.

## Gotchas
- Don't enter the full domain as the organization name, only the subdomain prefix.
- The Mac App Store macOS build is deprecated.
- A Client more than 12 months old will lose connectivity.
- The local `127.0.0.1` VPN may be flagged by endpoint security tools. Check the endpoint requirements.

## Related Docs
- macOS (https://www.twingate.com/docs/macos)
- Windows (https://www.twingate.com/docs/windows)
- Linux (https://www.twingate.com/docs/linux)
- iOS (https://www.twingate.com/docs/ios)
- Android (https://www.twingate.com/docs/android)
- ChromeOS (https://www.twingate.com/docs/chromeos)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Managed devices (https://www.twingate.com/docs/managed-devices)
- Download page (https://www.twingate.com/download)
- Client changelog (https://www.twingate.com/changelog/clients)