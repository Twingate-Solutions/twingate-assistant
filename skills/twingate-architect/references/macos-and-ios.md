---
source: https://www.twingate.com/docs/macos-and-ios
type: docs
fetched: 2026-12-06
source_version: 30551b119bdd51670c813b55e0622e60410e57d68b7237efcbc9304db308428e
trust: official
---

# macOS & iOS (Distribution & Configuration via MDM)

## Summary
Twingate's macOS Client (standalone PKG) and iOS Client can be distributed and configured on managed devices through an MDM such as Iru (formerly Kandji), Jamf, or Omnissa Workspace ONE. Behavior is configured with a `.mobileconfig` custom configuration profile. iOS distribution uses Apple Business Manager.

## Key Information
- The Mac App Store version of the macOS Client is **no longer supported**. Use the standalone PKG from the Twingate download page (https://www.twingate.com/download).
- The iOS Client is free on the App Store.
- Clients older than 12 months are unsupported and cannot connect. On fully managed devices, disable automatic update checks and update the Client regularly.
- A `.mobileconfig` profile is an XML file of payloads. It can pre-populate the network name, control update checks, and enable a silent install.
- Tools for building profiles: iMazing Profile Editor (https://imazing.com/profile-editor), ProfileCreator (https://github.com/ProfileCreator/ProfileCreator), and Apple's tutorial (https://it-training.apple.com/tutorials/deployment/dm105/).
- The example profile (silent install, network `acme`) contains these payloads:
  - VPN (`com.apple.vpn.managed`), with `ProviderBundleIdentifier` `com.twingate.macos.tunnelprovider`, `VPNSubType` `com.twingate.macos`, and `RemoteAddress` `null`
  - Twingate app settings (`com.twingate.macos`)
  - Notifications (`com.apple.notificationsettings`)
  - Background Items (`com.apple.servicemanagement`), using the TeamIdentifier rule `6GX8KVTR9H`
  - System Extension Policy (`com.apple.system-extension-policy`), allowing `com.twingate.macos.tunnelprovider` under team `6GX8KVTR9H`
- A profile manifest (JSON schema) for the Standalone Client is published, which is useful for custom profiles in Jamf.

## Prerequisites
- An MDM solution
- The standalone macOS PKG (macOS) or the App Store app (iOS)
- An Apple Business Manager account with a central Apple ID (iOS distribution)

## Step-by-Step: Distribute iOS via Apple Business Manager
1. Sign in to Apple Business Manager (https://business.apple.com) with your company's central Apple ID.
2. Search for "Twingate" and select the number of seats. There is no cost.
3. The app and its unallocated seats appear in your MDM. Install it on managed devices without requiring personal Apple IDs.

Apple Business Manager is for iOS only. For macOS, deploy the standalone PKG through your MDM.

## Configuration Values (app payload `com.twingate.macos`)
| Key | Type | Description |
|---|---|---|
| `PresentedDataPrivacy` | Boolean | `true` skips the privacy screen |
| `PresentedEducation` | Boolean | `true` skips the education screen |
| `automaticallyInstallSystemExtension` | Boolean | `true` auto-installs the system extension (standalone only) |
| `network` | String | Pre-populates the Twingate network name |
| `LaunchApp` | Boolean | `true` starts the app at login |
| `SUEnableAutomaticChecks` | Boolean | `true` enables automatic update checks (standalone only) |
| `SUAutomaticallyUpdate` | Boolean | `true` auto-downloads updates and prompts to install (standalone only) |

## Gotchas
- Set `LaunchApp` to `false` if you deploy with the Twingate Launch Agent (keep-alive launch daemon), to avoid conflicts.
- The example profile sets `SUEnableAutomaticChecks` to `false`, which fits fully managed devices that are updated through MDM.
- A silent install needs the system extension policy, background items, and VPN payloads in addition to the app settings.
- Setting `SUEnableAutomaticChecks` to `true` suppresses the post-install prompt asking about automatic update checks.

## Related Docs
- macOS Standalone Client (https://www.twingate.com/docs/macos-standalone-client)
- Iru MDM guide (https://www.twingate.com/docs/iru-mdm)
- Jamf MDM guide (https://www.twingate.com/docs/jamf-mdm)
- Omnissa Workspace ONE MDM guide (https://www.twingate.com/docs/omnissa-workspace-one-mdm)