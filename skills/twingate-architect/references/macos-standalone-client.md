---
source: https://www.twingate.com/docs/macos-standalone-client
type: docs
fetched: 2026-12-06
source_version: 973734e5560399b9840a5dd7289bba8a1009f278292f65553bc3e50a1181eb19
trust: official
---

# macOS standalone Client

## Summary
The standalone macOS Client is installed from a PKG without the App Store or an Apple ID. The Mac App Store version is no longer supported. The Client uses a system extension for its VPN adapter, and that extension must be enabled or Twingate cannot connect.

## Key Information
- PKG download: Twingate download page (https://www.twingate.com/download). Specific versions are on the Client changelog (https://www.twingate.com/changelog/clients) under the macOS changelog.
- Automatic updates work only if the user has local administrator permissions.
- Clients older than 12 months are unsupported and cannot connect to Twingate. Fully managed devices need a regular update process.
- Existing custom configuration profile pre-configuration (such as preselecting the network, or disabling automatic updates) still works with the standalone app.
- MDM distribution uses each vendor's PKG/custom-app process:
  - Iru: Custom App (https://support.kandji.io/support/solutions/articles/72000558748-custom-apps-overview)
  - Jamf: package (https://learn.jamf.com/en-US/bundle/jamf-pro-documentation-current/page/Package_Management.html)
  - Omnissa Workspace ONE: non-App Store app (https://techzone.omnissa.com/deploying-third-party-macos-applications-workspace-one-operational-tutorial#deploying-non-app-store-macos-apps)
  - Hexnode UEM: enterprise app (https://www.hexnode.com/mobile-device-management/help/distribute-macos-enterprise-app-using-hexnode-mdm/)

## Prerequisites
- macOS device with permission to approve a system extension.
- Local admin rights if automatic updates are wanted.
- Twingate.app located at `/Applications/Twingate.app`.

## Step-by-Step
1. Download the PKG from the download page.
2. Double-click the PKG and complete onboarding, following the general macOS onboarding guide (https://www.twingate.com/docs/macos#set-up-twingate).
3. On first connection, click "Open System Settings" at the system extension prompt. If you clicked "OK", open System Settings manually.
4. Go to Privacy & Security, scroll to Security, find "System software from application 'Twingate.app' was blocked from loading", and click Allow.
5. Verify the status at the bottom of Privacy & Security under "Extensions".

## Configuration Values
- No env vars or CLI flags are documented.
- Pre-enabling the system extension: deploy a macOS profile. Twingate provides an example .mobileconfig (https://www.twingate.com/docs-assets/147df10/docs/84b8ad98450bd90d0d939f71e6c74377/Twingate.mobileconfig).
- Custom configuration profiles: see the configuring Twingate with custom configuration profiles section (https://www.twingate.com/docs/macos-and-ios#configuring-twingate-with-custom-configuration-profiles).

## Gotchas
- If the system extension isn't enabled, Twingate won't connect.
- System extensions fail if the app runs from outside `/Applications/Twingate.app`.
- If no blocked message appears, scroll to "Others" > "Extensions" and confirm Twingate is enabled (it may be under "Added extensions" in the "Networking" section).
- The App Store version is unsupported, so migrate those devices to the PKG.

## Related Docs
- macOS onboarding guide (https://www.twingate.com/docs/macos#set-up-twingate)
- macOS and iOS custom configuration profiles (https://www.twingate.com/docs/macos-and-ios#configuring-twingate-with-custom-configuration-profiles)
- Client changelog (https://www.twingate.com/changelog/clients)
- Apple system extensions (https://developer.apple.com/system-extensions/)