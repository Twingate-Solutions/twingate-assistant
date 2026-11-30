---
source: https://help.twingate.com/articles/2024206011-crowdstrike-is-not-detected
type: help
fetched: 2026-11-29
source_version: 752d8e17e8598b55f880ba5837c04ff5e889b6c8d541fe0fd41fcc482e9dfdf5
trust: official
---

# Page Title
CrowdStrike is not detected (Twingate Help Center)

## Summary
Twingate may report "CrowdStrike not detected" for a device even though CrowdStrike is installed and reporting to the CrowdStrike dashboard. The usual cause is that the CrowdStrike Falcon Zero Trust Assessment (ZTA) feature for third parties is not fully enabled, so the `data.zta` file is never deployed to the device (or is 0 KB).

## Key Information
- Applies to: Twingate Client, Device Security, CrowdStrike; macOS and Windows.
- Symptom: CrowdStrike is installed and visible in the CrowdStrike dashboard, but Twingate shows "CrowdStrike not detected" for the same device.
- Cause: The ZTA feature for third parties is not enabled or configured. It requires both:
  - Falcon Zero Trust Assessment enabled.
  - Third parties allowed directly with CrowdStrike, which means giving CrowdStrike the CID for the third party being enabled (here, the Twingate integration).
- Without these, the ZTA file is not deployed or stays empty (0 KB).

## Prerequisites
- CrowdStrike Falcon installed on the host and reporting to the CrowdStrike dashboard.
- A CrowdStrike customer account with the ability to contact CrowdStrike support.

## Step-by-Step (Troubleshooting and Resolution)
1. On the affected device, check that `data.zta` exists and is not empty:
   - macOS: `/Library/Application Support/Crowdstrike/ZeroTrustAssessment/`
   - Windows: `%ProgramData%\CrowdStrike\ZeroTrustAsssessment\` (spelling as written in the source; verify the actual directory name on the host, since the source's spelling may contain a typo)
2. If the file is missing or 0 KB, contact CrowdStrike customer support.
3. Ask them to enable the Zero Trust Assessment feature and share the CID with CrowdStrike for the Twingate integration.
4. After enablement, confirm the file is populated and that Twingate detects CrowdStrike.

## Configuration Values
- File: `data.zta`
- macOS path: `/Library/Application Support/Crowdstrike/ZeroTrustAssessment/`
- Windows path: `%ProgramData%\CrowdStrike\ZeroTrustAsssessment\`
- Required CrowdStrike setting: Falcon Zero Trust Assessment with third-party access enabled, using the CID.

## Gotchas
- A healthy CrowdStrike install and dashboard presence does not mean Twingate can detect it; detection depends on the ZTA file.
- A `data.zta` file with 0 KB indicates the feature is not fully enabled.
- The fix is made on the CrowdStrike side (via CrowdStrike support), not in Twingate.
- The Windows path in the source spells "ZeroTrustAsssessment" with three s's, which may be a typo; check the real folder name on the device.

## Related Docs
- CrowdStrike Configuration (https://www.twingate.com/docs/crowdstrike-configuration/)