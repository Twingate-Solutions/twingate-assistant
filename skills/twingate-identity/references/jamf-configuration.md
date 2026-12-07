---
source: https://www.twingate.com/docs/jamf-configuration
type: docs
fetched: 2026-12-06
source_version: 812f2f46f3815daad32ed4b4ddc48211edc89178dc554bcee3be6d48078325d5
trust: official
---

# Jamf Configuration

## Summary
Twingate integrates with Jamf so that Jamf management can be required as a trust method in Device Security. Only Macs verified through Jamf satisfy a Trusted Profile and can access resources protected by Security Policies that use it. The integration is limited to Business and Enterprise plans.

## Key Information
- Plan restriction: Business and Enterprise only.
- Twingate uses the Jamf API to pull the list of devices managed under a customer's tenant.
- The Twingate Client reports the device serial number, which is matched against the serial numbers from Jamf.
- A device is "Jamf verified" if it is managed by Jamf **and** has reported to Jamf within the last 7 days.
- Jamf is selected as a trust method within Device Security, then used in Trusted Profiles, then in Security Policies.
- Applies to macOS devices.

## Prerequisites
- Business or Enterprise Twingate plan.
- A Jamf user with admin capabilities and API access.
- Twingate admin access to Settings > Device Integration.

## Step-by-Step
1. In Jamf, choose the user credentials to use in Twingate (admin capabilities, API access).
2. In Twingate, go to **Settings**, then **Device Integration**.
3. Click **Connect** next to Jamf and enter the Jamf credentials.
4. Check the Device Settings page for the integration status.
5. Create a macOS Trusted Profile in Device Security and require Jamf as a Trust Method.
6. Add the Trusted Profile to a Security Policy.

## Configuration Values
- Jamf credentials (entered in the Twingate admin console). No env vars, CLI flags, or API parameters are documented.
- Verification window: device must have reported to Jamf within 7 days.

## Gotchas
- The initial sync can take up to 10 minutes. During this time the status shows "Waiting to sync" and devices may lack the correct Jamf verification state.
- **Recoverable errors** (e.g. the Jamf API is unresponsive): the page shows the last successful sync and the most recent failure. Errors clear automatically once the API is reachable.
- **Unrecoverable errors** (credentials invalid or deleted, permissions changed): the integration stops trying to connect and admins are notified by email. Reconfigure the integration with new API client information.
- Only devices with Jamf configured will satisfy a Trusted Profile that requires Jamf.
- Devices that have not checked in to Jamf within 7 days will fail verification.

## Related Docs
- Twingate pricing page (https://www.twingate.com/pricing)
- Device Security / Trusted Profiles documentation (no URL in source)
- Security Policies documentation (no URL in source)