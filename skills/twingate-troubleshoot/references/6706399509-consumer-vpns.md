---
source: https://help.twingate.com/articles/6706399509-consumer-vpns
type: help
fetched: 2026-11-29
source_version: 0dd65627cde73c96c5f00832c5cec3b42e431485cd8cf3fdb1a05bc9f79e1750
trust: official
---

# Page Title
Consumer VPNs (Twingate Help Center)

## Summary
Some consumer VPN products conflict with the Twingate Client because they use the same system functionality Twingate needs. Many consumer VPNs keep running in the background even when they appear disconnected, which blocks Twingate from connecting. The recommended fix is a full uninstall of the conflicting VPN software.

## Key Information
- Applies to the Twingate Client component.
- Incompatibility is generally caused by both products trying to use the same system functionality.
- Consumer VPNs often run in the background at all times, even when the UI shows "disconnected".
- Known incompatible clients:
  - TunnelBear
  - TunnelBlick
  - NordVPN
  - ExpressVPN
  - InfoBlox BloxOne
  - PIA VPN (Private Internet Access)
  - HMA VPN (HideMyAss)
  - CSC/AnyConnect Umbrella Roaming Security Module

## Prerequisites
- Twingate Client installed on the affected device.
- Ability to uninstall software on the device (may require admin rights).

## Step-by-Step (Resolution)
1. Identify any VPN software installed on the device, including software you believe is not running.
2. Fully uninstall it (disconnecting or quitting is not sufficient).
3. Retry connecting with the Twingate Client.

## Configuration Values
None. The page documents no environment variables, CLI flags, or API parameters.

## Gotchas
- A VPN that shows as disconnected may still be active in the background and block Twingate.
- Disabling or disconnecting is not enough; the page strongly recommends a full uninstall.
- The list is of known incompatibilities only; other VPN or security products using similar system functionality may also conflict.
- Enterprise security modules (for example the CSC/AnyConnect Umbrella Roaming Security Module) are on the list, not only consumer apps.

## Related Docs
No related pages or URLs are linked in the source material.