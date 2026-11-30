---
source: https://help.twingate.com/articles/8487611740-dns-using-adguard-for-mac-alongside-twingate
type: help
fetched: 2026-11-29
source_version: 56b1a1e137364e1edd60b928374302c00bf77dbd1dcd77bfcc4d199e551de7c8
trust: official
---

# DNS: Using AdGuard for Mac alongside Twingate

## Summary
When AdGuard for Mac is active, Twingate DNS Resources may fail to resolve because both products use the same system DNS functionality. Switching AdGuard's Filtering Mode to Automatic Proxy lets the Twingate Client keep acting as a transparent DNS proxy. Twingate notes this was only briefly tested and full interoperability has not been verified.

## Key Information
- **Applies to:** Twingate Client on macOS with the AdGuard for Mac OS-installed app. Other platforms and other AdGuard OS installs are untested.
- **Not applicable:** AdGuard DNS and AdGuard Home when they are not installed as OS-level applications. These cause no unexpected incompatibility, because network-configured DNS servers resolve queries upstream of the device.
- **Symptom:** With the AdGuard client active, Twingate DNS Resources don't resolve for connections.
- **Cause:** Both products try to use the same system functionality. Whether the fix is needed depends on your AdGuard ad blocker configuration.

## Prerequisites
- macOS device with the Twingate Client installed
- AdGuard for Mac installed (download: https://adguard.com/en/download.html)

## Step-by-Step (in AdGuard for Mac)
1. Open the AdGuard application.
2. Click the **Gear** icon.
3. Click **Preferences**.
4. Click the **Network** icon at the top of the preferences window.
5. Next to **Filtering Mode**, click **Change Mode**.
6. Select **Automatic Proxy**.
7. Click **Apply**.

## Configuration Values
- AdGuard setting: Preferences > Network > Filtering Mode = **Automatic Proxy**
- No Twingate-side env vars, CLI flags, or API parameters are given.

## Gotchas
- The fix was briefly tested only. Verify that DNS Resources resolve after applying it.
- Other platforms and other AdGuard OS installations are untested.
- The resolution may not be needed or sufficient for every AdGuard configuration.
- Standalone AdGuard DNS and AdGuard Home deployments are out of scope for this guidance.

## Related Docs
- AdGuard for Mac download (https://adguard.com/en/download.html)
- No other related Twingate pages are linked in the source.