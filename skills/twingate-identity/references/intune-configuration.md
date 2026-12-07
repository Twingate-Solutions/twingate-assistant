---
source: https://www.twingate.com/docs/intune-configuration
type: docs
fetched: 2026-12-06
source_version: 0f0cc8ad104e9407b323cdcc6c18f4116ae8e91db6aa91ce95cfbc12f7255cb8
trust: official
---

# Intune Configuration

## Summary
Twingate integrates with Microsoft Intune so admins can require Intune-managed devices as a trust method in Device Security Trusted Profiles, which feed into Security Policies. Twingate pulls the managed-device list via the Intune API and matches it against serial numbers reported by the Twingate Client. Available on Business and Enterprise plans only. Applies to Mac and Windows devices.

## Key Information
- Twingate calls the Intune API to list devices in the customer's tenant, then matches the serial number returned by the Client.
- A device is "Intune-verified" only if all of these are true:
  - It is managed by Intune.
  - It has reported to Intune within the last 7 days.
  - Its Intune Compliance State is **Compliant** or **In-grace period**.
- Only verified Mac and Windows devices satisfy a Trusted Profile that requires Intune.

## Prerequisites
- Twingate Business or Enterprise plan.
- Azure portal access, with permission to register apps and grant admin consent.
- Devices (macOS/Windows) enrolled in Intune.

## Step-by-Step

**A. Create Azure credentials**
1. Azure portal → Azure Active Directory → App registrations → create a new registration.
2. Go to API permissions → Add a permission → Microsoft Graph → **Delegated permissions** → `DeviceManagementManagedDevices.Read.All`.
3. Add another permission → Microsoft Graph → **Application permissions** → `DeviceManagementManagedDevices.Read.All`.
4. Click **Grant admin consent for…**.
5. On the app's Overview page → Client credentials → create a new client secret. Save the **Value** immediately.
6. From Overview, save the **Application (client) ID** and **Directory (tenant) ID**.

**B. Connect in Twingate**
1. Settings → Device Integration.
2. Click **Connect** next to Intune and enter the credentials.
3. The Device Settings page shows integration status.

**C. Use in policy**
1. Create a Trusted Profile for macOS and/or Windows.
2. Require Intune as a Trust Method.
3. Add the Trusted Profile to a Security Policy.

## Configuration Values
- Application (client) ID
- Directory (tenant) ID
- Client secret Value
- Graph permission: `DeviceManagementManagedDevices.Read.All` (both Delegated and Application)

## Gotchas
- The client secret Value cannot be viewed again after leaving the page.
- Admin consent must be granted for the permissions.
- After setup, status shows "Waiting to sync" for a few minutes; devices may show the wrong verification state until the first sync completes.
- Devices show **Intune not verified** if: not managed by Intune, non-compliant state, no report in 7 days, or Twingate could not retrieve the serial number or Intune data from the device.
- Recoverable errors (e.g., Intune API unresponsive): sync shows as failed with the last successful sync time, and resolves automatically.
- Unrecoverable errors (credentials invalid or deleted, permissions changed): Twingate stops trying to connect and emails admins. Reconfigure the integration with new API client information.

## Related Docs
- Twingate pricing page (https://www.twingate.com/pricing)
- Device Security / Trusted Profiles
- Security Policies
- Device Integration settings