---
source: https://www.twingate.com/docs/managed-devices
type: docs
fetched: 2026-12-06
source_version: 226f31935cae23af59822fcf4da587e6275e0d6d4ff389272e093c0388789a90
trust: official
---

# Managed Devices

## Summary
Twingate Clients can be deployed on managed devices through most MDM solutions, including AirWatch, Intune, Jamf, and Iru (formerly Kandji). Platform-specific instructions live in sub-articles for Windows and for macOS/iOS. The client needs no special device privileges, but it must create a VPN profile to operate.

## Key Information
- Compatible MDM solutions: AirWatch, Intune, Jamf, Iru (previously Kandji). Omnissa Workspace ONE is also named for macOS/iOS deployment.
- **Windows:** An EXE or MSI install package is available, with silent-install and pre-configuration options.
- **macOS:** The Client is distributed as a standalone PKG. MDMs such as Iru, Jamf, and Omnissa Workspace ONE can deploy it.
- **iOS:** The Client is available on the Apple App Store. MDMs can deploy it once it has been allocated through Apple Business Manager.
- The client requires no special privileges on the device.
- The client creates a VPN profile. The VPN server address is `127.0.0.1`, and no VPN traffic leaves the device. Twingate uses the VPN connection only to connect to its own application.

## Prerequisites
- An MDM solution that supports the target platform.
- For iOS: the app allocated via Apple Business Manager (https://business.apple.com).

## Step-by-Step
The page itself gives no detailed steps. Follow the platform sub-articles:
1. Windows: see Windows managed devices (https://www.twingate.com/docs/windows-managed-devices) for the EXE/MSI package, silent install, and pre-configuration.
2. macOS and iOS: see macOS and iOS (https://www.twingate.com/docs/macos-and-ios) for PKG deployment and App Store/ABM distribution.

## Configuration Values
- VPN server address shown in the created profile: `127.0.0.1`
- Specific silent-install and pre-configuration parameters are not listed on this page. Refer to the Windows sub-article.

## Gotchas
- The VPN profile is required, so MDM policies that block VPN profile creation will prevent the client from working.
- Seeing `127.0.0.1` as the VPN server is expected, not a misconfiguration.
- iOS MDM deployment depends on the app being allocated via Apple Business Manager first.

## Related Docs
- Windows managed devices (https://www.twingate.com/docs/windows-managed-devices)
- macOS and iOS (https://www.twingate.com/docs/macos-and-ios)
- Apple Business Manager (https://business.apple.com)