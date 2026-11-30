---
source: https://help.twingate.com/articles/4097879304-browser-local-network-access-lna-blocking-twingate-resources
type: help
fetched: 2026-11-29
source_version: df4ee14169ff5b8919bece45c35bae0e463d20165434e0424c8e30a654b4c370
trust: official
---

# Browser Local Network Access (LNA) Blocking Twingate Resources

## Summary
Chrome/Chromium 142+ and Firefox (with LNA rolling out) treat Twingate Resources as local network targets, because Twingate routes traffic via CGNAT over loopback to its virtual interface. This triggers LNA permission prompts. If users click Block, they can lose browser access to Resources. Fixes include narrowing Resource scope, user self-service toggles, or enterprise policy.

## Key Information
- **Applies to:** Chrome/Chromium 142+ (LNA on by default), Firefox Beta/Nightly/standard with ETP Strict (Nightly has LNA on by default); Mac, Windows, Linux.
- **Symptoms:** Resources inaccessible after Block, elevated CORS errors, blocked images, "Not secure" label (Chrome).
- **Admin workaround:** Narrow Resource definitions that unnecessarily cover public CDN domains (e.g., `*.amazonaws.com`, `*.microsoftonline.com`, `azureedge.net`, `*.azure.com`) when they can be resolved privately.

## Prerequisites
- Chrome managed profiles required for Workspace policy (setup: Manage user profiles on Chrome browser, https://support.google.com/chrome/a/answer/9025411?hl=en).
- Google Admin Console access or MDM (Intune, macOS .mobileconfig, Android managed config) for enterprise deployment.

## Step-by-Step

**Chrome, unmanaged (user):**
1. Click "Not Secure" in the address bar.
2. Toggle Local Network Access, or open Site settings > Local network access > Allow.

**Chrome, Google Workspace:**
1. Admin console > Chrome Browser > Custom Configurations.
2. Select the target OU.
3. Add JSON: `{"LocalNetworkAccessAllowedForUrls": ["https://your-internal-domain.int"]}`
4. Save, then check `chrome://policy` and click Reload policies.

**Chrome, MDM:** Deploy `LocalNetworkAccessAllowedForUrls` using the platform format in the Chrome Enterprise policy reference (https://chromeenterprise.google/policies/#LocalNetworkAccessAllowedForUrls).

**Firefox, unmanaged (user):**
1. Click the permissions icon in the address bar.
2. Next to "Access local network devices," click the X after Blocked.
3. Refresh, then click Allow (check "Remember my choice for this site" to persist).

Saved permissions: Settings > Privacy & Security > Permissions > Device apps and services / Local network devices > Settings...

## Configuration Values
**Chrome**
- Policy: `LocalNetworkAccessAllowedForUrls`
- Flag: `chrome://flags/#local-network-access-check` (disable LNA; advanced users)
- Opt-out policies: `LocalNetworkAccessRestrictionsEnabled`, `LocalNetworkAccessRestrictionsTemporaryOptOut` (https://chromeenterprise.google/policies/#LocalNetworkAccessRestrictionsEnabled)

**Firefox (`about:config`)**
- `network.lna.enabled` (bool, default true): false disables all LNA restrictions.
- `network.lna.blocking` (bool, default true): false allows access without prompts.
- `network.lna.block_trackers` (bool, default false, experimental): true blocks third-party trackers from local access.
- `network.lna.skip-domains` (string, default empty): comma-separated domains that skip checks; wildcard prefix supported, e.g. `intranet.company.com,*.devices.local`.
- Enterprise policy: `LocalNetworkAccess` (https://mozilla.github.io/policy-templates/)

## Gotchas
- The Chrome opt-out policies are **deprecated as of Chrome v144**; prefer the allow-list policy.
- Editing `chrome://flags` or `about:config` can affect stability and security; intended for advanced users.
- The JSON example in the source contains a trailing comma; remove it for valid JSON.
- Broad Resource definitions that match CDN domains increase LNA prompts and CORS errors.
- Firefox "Don't ask again" remembers the decision, including a Block.

## Related Docs
- Chrome Enterprise policy reference (https://chromeenterprise.google/policies/#LocalNetworkAccessAllowedForUrls)
- Configuring custom Chrome policies in Workspace (https://support.google.com/chrome/a/answer/14749672)
- Chrome Browser quick start, Mac (https://support.google.com/chrome/a/answer/9020077)
- Mozilla: Control local network permissions in Firefox (https://support.mozilla.org/en-US/kb/control-personal-device-local-network-permissions-firefox)
- Firefox Enterprise Policy Documentation (https://mozilla.github.io/policy-templates/)