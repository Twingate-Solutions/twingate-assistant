---
source: https://www.twingate.com/docs/crowdstrike-configuration
type: docs
fetched: 2026-12-06
source_version: 898cb1d2577fe8b89c0203f18c7e13bba3c697db12cca80206b79ff530c2a693
trust: official
---

# CrowdStrike Configuration

## Summary
Twingate's CrowdStrike integration lets admins require CrowdStrike-verified devices as a Trust Method in Device Security Trusted Profiles. Twingate uses the CrowdStrike API to list devices in a customer's tenant. The Twingate Client checks the device's CrowdStrike Agent ID or ZTA file to match the device to that tenant.

## Key Information
- Available on Business and Enterprise plans only. See the pricing page (https://www.twingate.com/pricing).
- Only devices verified through the integration satisfy a Trusted Profile that requires CrowdStrike.
- Verification: the Client reads the Agent ID or ZTA file, validates it, and pulls the unique device identifier. The device is CrowdStrike-verified if it is managed under the customer's tenant.
- Supported platforms for Trusted Profiles: macOS, Windows, Linux.

## Prerequisites
- CrowdStrike Falcon Zero Trust Assessment (ZTA) enabled on your Falcon CID, and the CID shared with CrowdStrike Support. Request this by contacting CrowdStrike customer support directly.
- Without ZTA, the score isn't deployed to devices and Twingate can't assess posture.
- Verify ZTA on an endpoint by confirming this file exists and is not 0KB:
  - Windows: `%ProgramData%\CrowdStrike\ZeroTrustAssessment\data.zta`
  - macOS: `/Library/Application Support/Crowdstrike/ZeroTrustAssessment/data.zta`

## Step-by-Step
1. In CrowdStrike Falcon, generate a new API client with the required scopes. Save the Client ID and Client Secret.
2. In Twingate, go to Settings > Device Settings.
3. Click "Connect" next to CrowdStrike.
4. Enter the API Client ID, API Client Secret, and the Base URL for your CrowdStrike tenant.
5. Confirm the integration status on the Device Settings page.
6. Create a Trusted Profile (macOS, Windows, or Linux) that requires CrowdStrike as a Trust Method.
7. Add the Trusted Profile to Security Policies.

## Configuration Values
- API scopes: `Hosts: Read`, `Zero Trust Assessment: Read`
- Twingate inputs: API Client ID, API Client Secret, Base URL (the CrowdStrike tenant's)

## Gotchas
- The initial sync can take up to 10 minutes. Meanwhile devices may show the wrong verification state and Device Settings shows "Waiting to sync".
- Recoverable errors (e.g., CrowdStrike API unresponsive): the page shows the last successful sync and the latest failure. These resolve automatically once the API is reachable.
- Unrecoverable errors (e.g., API client deleted or permissions changed): Twingate stops trying to connect and emails admins. Reconfigure the integration with new API client details.
- An empty or missing `data.zta` file means ZTA isn't enabled or permission isn't granted.

## Related Docs
- Device Security Trusted Profiles (https://www.twingate.com/docs/device-security-guide)