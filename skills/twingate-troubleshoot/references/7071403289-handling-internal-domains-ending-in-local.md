---
source: https://help.twingate.com/articles/7071403289-handling-internal-domains-ending-in-local
type: help
fetched: 2026-11-29
source_version: d11252b294d450266fae7f60526a65d2044a74a53332521eab811c8b59004ef3
trust: official
---

# Handling Internal Domains Ending in .local

## Summary
`.local` is a reserved TLD (RFC 6762) for multicast DNS (mDNS), used heavily by Apple's Bonjour. Twingate Resources with `.local` addresses can fail to resolve, especially on Linux and macOS, because the client's mDNS resolver intercepts them. The page offers several workarounds, ordered roughly from least to most invasive.

## Key Information
- Apple recommends using a registered domain or non-reserved TLD for internal networks. Renaming is the best long-term fix.
- Workarounds, least to most disruptive:
  1. Add a sub-domain (e.g. `fileshare.local` → `fileshare.companyname.local`). Effectiveness depends on the OS or client app. It allows gradual migration, since existing host entries can stay.
  2. Assign an Alias to the Resource in Twingate so the client doesn't use mDNS for it.
  3. Reprioritize DNS over mDNS in `/etc/nsswitch.conf` (Connector host).
  4. Disable mDNS entirely (last resort, not recommended).

## Prerequisites
- Admin access to the Twingate Admin Console (for Alias).
- sudo/root access on the Connector host or client (for the OS-level changes).
- For macOS: ability to boot into Recovery mode.

## Step-by-Step

**Alias**
1. Open the Resource in your Remote Network and click Edit.
2. Click "Alias" next to the domain name and enter a new alias (e.g. a `.int` domain).
3. Save, confirm the change reached the Client, and test both the `.local` and alias names.

**nsswitch.conf (Connector host)**
1. `sudo nano /etc/nsswitch.conf`
2. Change `hosts: files mdns4_minimal [NOTFOUND=return] dns` to `hosts: files dns mdns4_minimal [NOTFOUND=return]`
3. `sudo systemctl restart systemd-resolved`

**Linux: disable the stub listener**
1. Edit `/etc/systemd/resolved.conf`.
2. Change `#DNSStubListener=yes` to `DNSStubListener=no`.
3. `sudo systemctl restart systemd-resolved`

**macOS: disable mDNS services**
1. Reboot into Recovery (hold Command+R), open Utilities → Terminal.
2. Run `csrutil status`. If enabled, run `csrutil disable`, then reboot.
3. Run:
   - `sudo launchctl unload -w /System/Library/LaunchDaemons/com.apple.mDNSresponder.plist`
   - `sudo launchctl unload -w /System/Library/LaunchDaemons/com.apple.mDNSresponderHelper.plist`
4. To revert: run the same commands with `load`, reboot into Recovery, and run `csrutil enable`.

## Configuration Values
- `/etc/nsswitch.conf` `hosts:` line order
- `/etc/systemd/resolved.conf`: `DNSStubListener=no`
- `csrutil status|disable|enable`
- `launchctl unload -w` (the `-w` flag persists across reboots)

## Gotchas
- Disabling mDNS can break network discovery, file shares, printers, and screen sharing.
- Disabling macOS System Integrity Protection gives full root access to the OS and reduces security. Re-enable it after any revert.
- Sub-domain success varies by OS and client application.
- The source text has a typo, "systemd-resovlved"; the correct service name is `systemd-resolved`.
- The Alias example shows a `.int` domain, but the screenshot isn't included in the source.

## Related Docs
- RFC 6762 (https://datatracker.ietf.org/doc/html/rfc6762)
- Reserved TLDs (https://en.wikipedia.org/wiki/Top-level_domain#Reserved_domains)
- Apple Bonjour mDNS (https://support.apple.com/en-us/101903)