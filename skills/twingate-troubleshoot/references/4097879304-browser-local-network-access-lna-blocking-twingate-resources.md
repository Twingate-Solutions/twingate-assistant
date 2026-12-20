---
source: https://help.twingate.com/articles/4097879304-browser-local-network-access-lna-blocking-twingate-resources
type: help
fetched: 2026-12-20
source_version: 7b4c456cc3d47374679c18f0bb495ef97bad89564c27db089b1438aa52cb1216
trust: official
---

# Browser Local Network Access (LNA) Blocking Twingate Resources

## Summary
Chrome/Chromium 142+, Edge, and Firefox 151+ enforce Local Network Access (LNA), which prompts for permission or blocks requests from public sites to local-network addresses. The Twingate Client maps DNS Resources to CGNAT IPs (`100.96.0.0/12`), which browsers treat as local. The browser blocks the request before it reaches Twingate, so Twingate cannot override it.

## Key Information
- Permission belongs to the **site in the address bar** making the request, not the Twingate Resource.
- Applies to Mac, Windows, Linux.
- Blocking happens in the browser, so Twingate shows no denial.
- **Symptoms:** a previously working site fails to load data/images/embeds from a Resource; an LNA prompt appears or was blocked earlier; CORS/network errors.
- **Confirm:** DevTools (F12) Console shows:
  - Chrome/Edge: `blocked by CORS policy: Permission was denied for this request to access the 'local' address space`
  - Firefox: `Local Network Access permission required`
  - Network tab/HAR: request or `OPTIONS` preflight fails with status `0` and no response.

## Prerequisites
- Admin access to Resource definitions and browser policy deployment (for fleet fixes).
- Chrome/Edge 146+ for the IP override policy; Firefox 145+ for the `LocalNetworkAccess` policy.

## Step-by-Step
**1. Tune Resources (start here).** Narrow broad wildcards that pull in public content, e.g. `*.amazonaws.com`, `*.microsoftonline.com`, `azureedge.net`, `*.azure.com`, `*.googleapis.com`, `*.googleusercontent.com`, `*.run.app`, `*.appspot.com`. This is the only option that leaves LNA fully intact. Users who already clicked Block still need to unblock.

**2. End-user resolution.** Allow only for work sites that need internal Resources; block unknown sites; ask IT if unsure.
- Chrome/Edge: click Allow on the prompt. If blocked: site information icon > turn on **Local network**, or **Reset permission** and reload.
- Firefox: check **Remember my choice for this site**, then Allow. If blocked: permissions icon > click X beside Blocked for **Access local network devices**, reload, Allow. Or Settings > Permissions and data > Local network devices.

**3. Fleet workarounds** (each reduces LNA protection; choose the narrowest).

## Configuration Values
- Chrome/Edge, treat Twingate range as public (146+, restart browser required):
  ```json
  {"LocalNetworkAccessIpAddressSpaceOverrides": ["100.96.0.0/12=public"]}
  ```
  Windows registry: `HKLM\SOFTWARE\Policies\Google\Chrome\LocalNetworkAccessIpAddressSpaceOverrides` (Edge: `HKLM\SOFTWARE\Policies\Microsoft\Edge\...`), string value named `1` = `100.96.0.0/12=public`. Verify at `chrome://policy` or `edge://policy`.
- Chrome/Edge, pre-allow specific sites:
  ```json
  {"LocalNetworkAccessAllowedForUrls": ["https://app.example.com"]}
  ```
- Firefox (145+), skip domains:
  ```json
  {"policies": {"LocalNetworkAccess": {"SkipDomains": ["*.your-internal-domain.int"]}}}
  ```
  Verify at `about:policies`.

## Gotchas
- The IP override policy lets any website reach your Resources from a user's browser without a prompt. Twingate still enforces access, but internal apps must require authentication.
- `LocalNetworkAccessAllowedForUrls` must list the **requesting sites**, not Resource URLs (listing a Resource has no effect). Entries match the exact host; use `https://[*.]example.com` for subdomains. Never list shared hosting domains.
- Firefox cannot reclassify an address range. `SkipDomains` entries can be the requester or the destination, and `*.` includes the domain itself. Any site can reach listed domains without a prompt.
- Narrowing wildcards does not affect Resources intended to be reached via Twingate.

## Related Docs
- Chrome Enterprise policy: LocalNetworkAccessAllowedForUrls (https://chromeenterprise.google/policies/local-network-access-allowed-for-urls/)
- Chrome policy: IP address space overrides (https://chromeenterprise.google/policies/local-network-access-ip-address-space-overrides/)
- Chrome policy deployment (https://support.google.com/chrome/a/answer/187202)
- Edge LNA (https://learn.microsoft.com/en-us/deployedge/ms-edge-local-network-access)
- Edge IP override policy (https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies/LocalNetworkAccessIpAddressSpaceOverrides)
- Firefox user permissions (https://support.mozilla.org/en-US/kb/control-personal-device-local-network-permissions-firefox)
- Firefox LocalNetworkAccess policy (https://firefox-admin-docs.mozilla.org/reference/policies/localnetworkaccess/)
- Firefox policies.json (https://support.mozilla.org/en-US/kb/customizing-firefox-using-policiesjson)