---
source: https://help.twingate.com/articles/1782897307-untrusted-certificate-warning-when-accessing-websites-through-embedded-browsers-in-ides
type: help
fetched: 2026-11-29
source_version: b8684b286ad183e823e3f27d5e34d7aa3f540971853d3957c14c8f5dabd573b7
trust: official
---

# Page Title
Untrusted Certificate Warning When Accessing Websites through Embedded Browsers in IDEs

## Summary
Embedded browsers in IDEs may show an "Untrusted Certificate" warning on pages blocked by Twingate internet security policies. The block page uses an SSL certificate issued by NextDNS, and the IDE's separate certificate store may not trust it. The fix is to manually import the NextDNS Blockpage CA certificate into the IDE's trusted root store.

## Key Information
- Applies to: Twingate Client on Linux, Windows, and macOS.
- Trigger: visiting a site blocked by a Twingate internet security policy, where the block page is served with a NextDNS-issued certificate.
- Specific to IDEs with embedded browsers, which keep their own trusted certificate stores.
- Standard browsers (Chrome, Firefox, Edge) typically trust the NextDNS root certificate and don't show the warning, though they may not. Confirm that the `NextDNS Blockpage CA` cert is trusted.
- The IDE's certificate store location is shown at the bottom of the warning window.

## Prerequisites
- A Twingate Client with internet security policies that block the site.
- Access to the IDE's embedded browser certificate store.
- The `NextDNS Blockpage CA` certificate (obtainable from the SSL block page, or download it if needed).

## Step-by-Step Resolution
1. Confirm the warning appears only on a site blocked by an internet security policy.
2. Confirm it occurs in the IDE's embedded browser and not in regular browsers.
3. Note the certificate store location at the bottom of the warning window.
4. Download or export the `NextDNS Blockpage CA` certificate from the SSL block page.
5. Go to the certificate store location in the IDE.
6. Follow the IDE's process for importing a certificate into its trusted root store.
7. Reload the blocked page. The warning should no longer appear.

## Configuration Values
None (no env vars, CLI flags, or API parameters). Certificate names to know:
- `NextDNS Blockpage CA` (import this one)
- `NextDNS Blockpage Edge CA` and `blockpage.nextdns.io` (short rotation, don't import)

## Gotchas
- Import only `NextDNS Blockpage CA`. The Edge CA and `blockpage.nextdns.io` certificates rotate frequently, so importing them will break again soon.
- Import steps differ per IDE, and the page gives no IDE-specific instructions.
- Regular browsers may also fail to trust the root cert. Verify it's trusted there too.

## Related Docs
No related pages or URLs are listed in the source.