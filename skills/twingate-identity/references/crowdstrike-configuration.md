---
source: https://www.twingate.com/docs/crowdstrike-configuration
type: docs
fetched: 2026-12-27
source_version: 3356e141f0b009100a636ab1ceaf6a0643fa9a1468cab8eddb41841c2e47f9ff
trust: official
---

# CrowdStrike Configuration

## Summary
Twingate integrates with CrowdStrike Falcon so admins can require CrowdStrike verification as a Trust Method in Device Security Trusted Profiles. Twingate uses the CrowdStrike API to list devices in a customer's tenant, and the Twingate Client reads the CrowdStrike Agent ID or ZTA file on the device to match it. Only devices verified this way satisfy the Trusted Profile.

## Key Information
- Available on Business and Enterprise plans only.
- Requires the CrowdStrike Falcon Zero Trust Assessment (ZTA) feature enabled on your Falcon CID. Contact CrowdStrike Support to enable it and share the CID.
- Devices matched to the customer's CrowdStrike tenant are considered CrowdStrike-verified in Twingate.
- Once configured, CrowdStrike can be required as a Trust Method in Trusted Profiles for macOS, Windows, or Linux. Trusted Profiles are then used in Security Policies.

## Prerequisites
- Business or Enterprise Twingate plan.
- ZTA enabled on the Falcon CID.
- Verify ZTA on an endpoint by checking that the file is present and not 0KB:
  - Windows: `%ProgramData%\CrowdStrike\ZeroTrustAssessment\data.zta`
  - macOS: `/Library/Application Support/Crowdstrike/ZeroTrustAssessment/data.zta`

## Step-by-Step
1. In CrowdStrike Falcon, create a new API client with scopes **Hosts: Read** and **Zero Trust Assessment: Read**. Save the Client ID and Client Secret.
2. In Twingate, go to **Settings → Device Settings**.
3. Click **Connect** next to CrowdStrike.
4. Enter API Client ID, API Client Secret, and the Base URL for your CrowdStrike tenant.
5. Check the Device Settings page for integration status.
6. Create or edit a Trusted Profile (macOS, Windows, Linux), require CrowdStrike as a Trust Method, then add the profile to Security Policies.

## Configuration Values
- API Client ID
- API Client Secret
- Base URL (your CrowdStrike tenant)
- Required API scopes: Hosts: Read; Zero Trust Assessment: Read

## Gotchas
- Initial sync can take up to 10 minutes; the status shows "Waiting to sync" and devices may lack the correct verification state meanwhile.
- Recoverable errors (e.g., CrowdStrike API unresponsive): sync shows failed, shows last successful sync and latest failure, and resolves automatically.
- Unrecoverable errors (API client deleted, permissions changed): Twingate stops trying to connect and emails admins. Reconfigure with new API client credentials.
- Intermittent loss of verification: CrowdStrike periodically deletes and recreates `data.zta` (e.g., on reboot or ZTA score change). During that time the file may be empty, partial, or missing, so the Client can't read status. Ask CrowdStrike Support to enable **ZTA caching** on your CID.

## Related Docs
- Device Security Trusted Profiles (https://www.twingate.com/docs/device-security-guide)
- Twingate pricing page (https://www.twingate.com/pricing)