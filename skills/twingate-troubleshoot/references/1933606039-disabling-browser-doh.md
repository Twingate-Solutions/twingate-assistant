---
source: https://help.twingate.com/articles/1933606039-disabling-browser-doh
type: help
fetched: 2026-11-29
source_version: dfacf3d042dbb43ac85283dfebb819306d44b92129e6844ccc6a3e0795660cb9
trust: official
---

# Page Title
Disabling Browser DOH (https://help.twingate.com/articles/1933606039-disabling-browser-doh)

## Summary
Browsers increasingly enable DNS-over-HTTPS (DoH) by default, which encrypts DNS lookups and bypasses the Twingate Client's DNS proxy. This makes private DNS Resources unreachable. Twingate recommends disabling DoH in Chrome, Edge, and Firefox.

## Key Information
- Applies to: Twingate Client and Resources; Google Chrome, Microsoft Edge, Mozilla Firefox.
- Twingate uses a DNS proxy to intercept traffic for private DNS Resources. DoH encrypts the requests, so the proxy never sees them.
- If an MDM solution manages devices, these settings can likely be defined centrally and pushed to all users.
- Chrome enables DoH by default from version 83 onward. Firefox also enables it by default.

## Prerequisites
- Access to browser settings on the user's device (or an MDM for central rollout).

## Step-by-Step

**Google Chrome**
1. Menu button > **Settings**.
2. **Privacy and security** > **Security**.
3. Scroll to **Use Secure DNS** and uncheck it.
4. Restart the browser.

**Microsoft Edge**
1. Menu button > **Settings**.
2. Search for "Secure DNS".
3. Under "Use secure DNS to specify how to lookup the network address for websites", uncheck the option.
4. Restart the browser.

**Mozilla Firefox (116 and later)**
1. Menu button > **Settings**.
2. Search for "Secure DNS".
3. Under **Enable secure DNS using**, select **Off**.

**Mozilla Firefox (before 116)**
1. Menu button > **Settings**.
2. In **Network Settings**, click **Settings**.
3. Uncheck **Enable DNS over HTTPS**.
4. Click **OK**.

## Configuration Values
None given in the source. No env vars, CLI flags, or API parameters are listed. MDM policy names are not specified.

## Gotchas
- Browsers may re-enable or default to DoH, so verify the setting after browser updates.
- Chrome and Edge require a browser restart for the change to take effect. The source does not state this for Firefox.
- The Firefox steps differ depending on whether the version is below 116.
- Symptom of DoH being active: private DNS Resources protected by Twingate fail to resolve or are inaccessible in the browser.

## Related Docs
No related pages are linked in the source.