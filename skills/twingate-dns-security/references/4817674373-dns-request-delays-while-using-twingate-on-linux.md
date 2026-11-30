---
source: https://help.twingate.com/articles/4817674373-dns-request-delays-while-using-twingate-on-linux
type: help
fetched: 2026-11-29
source_version: c91c19e85d28477cad4eaf3b2f0a912bb4b38bf3c3b12d213ca7482a35f55d2a
trust: official
---

# DNS request delays while using Twingate on Linux

**Source:** https://help.twingate.com/articles/4817674373-dns-request-delays-while-using-twingate-on-linux

## Summary
Some Linux users, particularly on Arch Linux, see sporadic 5-second timeouts on network requests while the Twingate Client is active. The delay comes from glibc's parallel IPv4/IPv6 DNS lookups. Setting the `single-request` option in `/etc/resolv.conf` is the documented fix.

## Key Information
- **Applies to:** Twingate Client on Linux.
- **Symptoms:** Sporadic 5-second timeouts on network requests, and slow DNS resolution that hurts network performance.
- **Root cause:** glibc's libresolv sends IPv4 (A) and IPv6 (AAAA) queries in parallel. If the server answers out of order, the resolver waits 5 seconds, then retries the requests sequentially.
- **Fix:** The `single-request` option makes glibc send IPv4 and IPv6 queries sequentially. The page says this "potentially mitigates" the timeouts, so it is not guaranteed.

## Prerequisites
- Linux host running the Twingate Client.
- Permission to edit `/etc/resolv.conf` (typically root).

## Step-by-Step
1. Open `/etc/resolv.conf` with root privileges.
2. Add the `single-request` option, using the standard resolv.conf syntax: `options single-request`.
3. Save the file and retest DNS resolution while Twingate is connected.

The page only says to set the option. The exact line syntax comes from the resolv.conf man page, so check it there.

## Configuration Values
| File | Option | Effect |
|---|---|---|
| `/etc/resolv.conf` | `single-request` | Performs IPv4 and IPv6 lookups sequentially instead of in parallel |

## Gotchas
- On many distributions `/etc/resolv.conf` is generated or overwritten by tools such as systemd-resolved or NetworkManager, so manual edits may be lost. The page does not cover this. Verify the setting persists after a reconnect or reboot.
- The fix is described as a mitigation, not a guaranteed cure.
- The behavior was reported mainly on Arch Linux, but the cause is in glibc, so other glibc-based distributions may be affected too.

## Related Docs
- resolv.conf man page (https://man7.org/linux/man-pages/man5/resolv.conf.5.html)