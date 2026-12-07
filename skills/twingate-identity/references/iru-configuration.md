---
source: https://www.twingate.com/docs/iru-configuration
type: docs
fetched: 2026-12-06
source_version: 1b38802c8b4920ae339b735681c5cbc91d375827840813e0ad28359f175dbe5b
trust: official
---

# Iru Configuration

## Summary
Twingate integrates with Iru (formerly Kandji) to verify macOS devices and require managed-device status for signing in to Twingate or accessing private Resources. Iru is added as a Trust Method in a Device Security Trusted Profile, which is then used in Security Policies. Business and Enterprise plans only.

## Key Information
- Twingate calls the Iru API to pull the list of devices managed in the configured tenant.
- The Twingate Client reports the device serial number, which is matched against Iru's list.
- Only macOS devices are supported.
- A device is Iru-verified if all of these are true:
  - Its serial number is returned by Iru
  - It has reported to Iru within the past 7 days
  - The Iru agent is installed
  - An MDM profile is installed
  - It has not been removed from Iru
- The Mac App Store version of the macOS Client is no longer supported. Use the standalone client, deployed via the Twingate Iru Auto App (https://www.twingate.com/docs/iru-mdm) or downloaded from the Twingate download page (https://www.twingate.com/download).

## Prerequisites
- Twingate Business or Enterprise plan (pricing: https://www.twingate.com/pricing)
- Admin access to the Iru web app and to Twingate
- Devices running the standalone macOS Client

## Step-by-Step
**Generate an API token in Iru**
1. Go to Settings > Access.
2. Scroll to API Token and select Add Token.
3. Enter a Name and Description.
4. Save the API token (needed later).
5. In the Manage API Permissions modal, click Configure.
6. Under Devices, select **Device details** and **Device list**.

**Connect in Twingate**
1. Go to Settings > Device Integration.
2. Click Connect next to Iru and enter your credentials.
3. Check the Device Settings page for integration status.

**Use in policy**
1. Create a macOS Trusted Profile in Device Security.
2. Require Iru as a Trust Method.
3. Add the Trusted Profile to a Security Policy.

## Configuration Values
- Iru URL format: `<subdomain>.api.kandji.io` or `<subdomain>.api.eu.kandji.io` (EU tenants)
- Required API permissions: Devices > Device details, Device list
- API token from Iru

## Gotchas
- Right after setup the status shows "Waiting to sync." Device verification states may be wrong until the first sync finishes (a few minutes).
- "Iru not verified" means: not managed by Iru, no report in 7 days, agent uninstalled, no MDM profile, or removed from Iru.
- Recoverable errors (e.g. Iru API unresponsive): the integration shows a failed sync and the last successful sync time, and recovers automatically.
- Unrecoverable errors (credentials invalid or deleted, permissions changed): Twingate stops trying to connect and emails admins. Reconfigure the integration with new API credentials.
- Changing the token's permissions after setup can break the integration.

## Related Docs
- Twingate Iru Auto App (https://www.twingate.com/docs/iru-mdm)
- Twingate download page (https://www.twingate.com/download)
- Twingate pricing (https://www.twingate.com/pricing)
- Device Security / Trusted Profiles and Security Policies (no URL in source)