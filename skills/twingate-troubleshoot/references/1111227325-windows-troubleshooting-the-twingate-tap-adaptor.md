---
source: https://help.twingate.com/articles/1111227325-windows-troubleshooting-the-twingate-tap-adaptor
type: help
fetched: 2026-11-29
source_version: e60de0e494d3b869d6a621b9e42a3e7e0cce093309c973725381d820ce7891fb
trust: official
---

# [Windows] Troubleshooting the Twingate TAP adaptor

## Summary
The Twingate TAP adapter is required for the Windows Client to operate. If it is missing, misnamed, duplicated, or disrupted by third-party software (for example other VPN or tunnel software that uses a TAP adapter), the Client fails to start. This page lists the log symptoms, checks, and resolutions.

## Key Information
- Applies to: Client component, Windows platform.
- Symptom: the Twingate Client fails to start, and the steps for "System Service Is Not Running" don't fix it.
- Log `%LOCALAPPDATA%\Twingate\logs\Twingate.log` shows `TapAdapterExistence details` with a `PreconnectionFault`, e.g. `ClientPreconnectionChecksRunner.Start failed`.
- Log `%LOCALAPPDATA%\Twingate\logs\Twingate.Service.log` shows `PreconnectionException: Twingate adapter is missing from the computer`.

## Prerequisites
- Local access to the Windows machine and its Twingate logs.
- Administrator rights (needed for uninstalling software and for registry edits).
- A registry backup before any regedit change.

## Step-by-Step
**Checks**
1. Confirm the `Twingate TAP-Windows Adapter V9` network adapter is enabled.
2. Confirm it is named exactly that.
3. Confirm only one instance of the adapter exists.
4. Confirm no other VPN, tunnel, or DNS provider that uses a TAP adapter is installed and conflicting. See the Known Incompatibility Overview (https://help.twingate.com/hc/en-us/articles/6783892531997).

**Resolution**
1. Uninstall known incompatible software.
2. If the problem persists, uninstall the Twingate Client, delete the Twingate TAP adapter, then reinstall the Client.
3. If still unresolved, check the registry key `HKEY_LOCAL_MACHINE\SYSTEM\ControlSet001\Enum\ROOT\NET\0000`. Its `friendly name` value must be exactly `Twingate TAP-Windows Adapter V9`. Fix it with regedit only after backing up the registry.

## Configuration Values
- Adapter name: `Twingate TAP-Windows Adapter V9`
- Registry path: `HKEY_LOCAL_MACHINE\SYSTEM\ControlSet001\Enum\ROOT\NET\0000` (value: friendly name)
- Logs: `%LOCALAPPDATA%\Twingate\logs\Twingate.log` and `Twingate.Service.log`

## Gotchas
- Registry edits are risky. The page advises creating a Support Request if you need detailed instructions for this change.
- Multiple TAP adapters, or adapters from other VPN software, can cause the conflict.
- The adapter name must match exactly.
- The page's source text ends mid-sentence at the Support Request instruction, so any further detail there is not captured.

## Related Docs
- Windows Twingate Client: System Service Is Not Running (https://help.twingate.com/hc/en-us/articles/4417013407249-Windows-Twingate-Client-System-Service-Is-Not-Running)
- Known Incompatibility Overview (https://help.twingate.com/hc/en-us/articles/6783892531997)