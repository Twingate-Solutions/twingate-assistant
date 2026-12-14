---
source: https://help.twingate.com/articles/4097879304-browser-local-network-access-lna-blocking-twingate-resources
type: help
fetched: 2026-12-14
source_version: 1ebd5e8b5fe14cff24347d91ceec087c5038fab2f419de4c1d1c8f537b9b3d61
trust: official
---

# Browser Local Network Access (LNA) Blocking Twingate Resources

## Summary
Chrome, Edge, and Firefox enforce Local Network Access (LNA), prompting users or blocking requests when a public site reaches a local-network address. The Twingate Client maps DNS Resources to CGNAT addresses (`100.96.0.0/12`), which browsers treat as local. A blocked or unanswered prompt stops that site from reaching Twingate Resources even though Twingate allows the connection.

## Key Information
- Applies to Chrome/Chromium 142+, Microsoft Edge, Firefox 151+ (earlier for Beta, Nightly, ETP Strict); Mac, Windows, Linux.
- The permission belongs to the site in the address bar, not the Twingate Resource.
- The check happens in the browser before traffic reaches Twingate, so Twingate cannot override it.
- **Symptoms:** a previously working site fails to load data, images, or embeds; a prompt appears or was blocked earlier; CORS or network errors.
- **Confirm via DevTools (F12) Console:**
  - Chrome/Edge: `blocked by CORS policy: Permission was denied for this request to access the 'local' address space`
  - Firefox: `Local Network Access permission required`
  - Network tab/HAR: the request (or its `OPTIONS` preflight) fails with status `0`.

## Prerequisites
- Admin access to Twingate Resource definitions and to browser policy deployment (registry, plist, Intune, Google Admin, policies.json) for fleet workarounds.
- Chrome/Edge 146+ for the IP override policy.
- Firefox 145+ for the `LocalNetworkAccess` policy.

## Step-by-Step
**1. Tune Resources (start here, keeps LNA fully intact).** Narrow broad wildcards to the specific hosts that need Twingate, such as `*.amazonaws.com`, `*.microsoftonline.com`, `azureedge.net`, `*.azure.com`, `*.googleapis.com`, `*.googleusercontent.com`, `*.run.app`, `*.appspot.com`. Users who already clicked Block still need to unblock.

**2. End-user resolution.** Allow only for work sites that need internal Resources; block unknown sites; ask IT if unsure.
- Chrome/Edge: click Allow on the prompt. If blocked, click the site info icon, turn on **Local network** (or **Reset permission** and reload). Also under Site settings.
- Firefox: check **Remember my choice for this site**, then Allow. If blocked, click the permissions icon, click the X beside Blocked for **Access local network devices**, reload, and Allow. Or go to Settings > Permissions and data > Local network devices.

**3. Fleet workarounds (reduce protection; pick the narrowest).**

## Configuration Values
Chrome/Edge, mark Twingate range public (146+, restart browser required):
```json
{ "LocalNetworkAccessIpAddressSpaceOverrides": ["100.96.0.0/12=public"] }
```
Windows registry: `HKLM\SOFTWARE\Policies\Google\Chrome\LocalNetworkAccessIpAddressSpaceOverrides` (Edge: `HKLM\SOFTWARE\Policies\Microsoft\Edge\...`), string value named `1` = `100.96.0.0/12=public`. Verify at `chrome://policy` or `edge://policy`.

Chrome/Edge, pre-allow specific sites:
```json
{ "LocalNetworkAccessAllowedForUrls": ["https://app.example.com"] }
```
Firefox, skip domains:
```json
{ "policies": { "LocalNetworkAccess": { "SkipDomains": ["*.your-internal-domain.int"] } } }
```
Verify at `about:policies`.

## Gotchas
- The IP override lets any website send requests to Twingate Resources without a prompt. Twingate still enforces access, but internal apps must require authentication.
- `LocalNetworkAccessAllowedForUrls` lists the requesting sites, not Resource URLs; listing a Resource URL has no effect. Entries match the exact host; use `https://[*.]example.com` for subdomains. Avoid shared hosting domains.
- Firefox cannot reclassify an address range. `SkipDomains` entries can be the requester or the destination; `*.` includes the domain itself. Any site can then reach the listed domains without a prompt.
- Wildcard tuning does not help for Resources meant to be reached via Twingate.

## Related Docs
- Chrome Enterprise policy, allowed URLs (https://chromeenterprise.google/policies/local-network-access-allowed-for-urls/)
- Chrome IP override policy (https://chromeenterprise.google/policies/local-network-access-ip-address-space-overrides/)
- Chrome policy deployment (https://support.google.com/chrome/a/answer/187202)
- Edge LNA (https://learn.microsoft.com/en-us/deployedge/ms-edge-local-network-access)
- Edge policy (https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies/LocalNetworkAccessIpAddressSpaceOverrides)
- Firefox user permissions (https://support.mozilla.org/en-US/kb/control-personal-device-local-network-permissions-firefox)
- Firefox LocalNetworkAccess policy (https://firefox-admin-docs.mozilla.org/reference/policies/localnetworkaccess/)
- Firefox policies.json (https://support.mozilla.org/en-US/kb/customizing-firefox-using-policiesjson)