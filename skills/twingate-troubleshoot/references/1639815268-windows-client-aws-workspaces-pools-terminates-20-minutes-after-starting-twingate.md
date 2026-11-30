---
source: https://help.twingate.com/articles/1639815268-windows-client-aws-workspaces-pools-terminates-20-minutes-after-starting-twingate
type: help
fetched: 2026-11-29
source_version: 076c3a9bf13e6ef92b15335c0b4299d82288ce32dd2ee632e248e2f0038710ca
trust: official
---

# [Windows Client] AWS WorkSpaces Pools terminates 20 minutes after starting Twingate

## Summary
AWS WorkSpaces Pool instances can be terminated about 20 minutes after launch because heartbeat checks fail. While Twingate is connected, the management service cannot resolve `squid-proxy.appstream.local`. The workaround is to add the hostname's A records to the Windows hosts file so it resolves locally.

## Key Information
- **Applies to:** Twingate Windows Client on AWS WorkSpaces Pools.
- **Cause:** a known limitation with multiple NICs and split-horizon DNS (see Related Docs).
- **Without Twingate:** the frontend NIC's DNS returns no A record, then the backend NIC's DNS (198.19.0.2) returns one.
- **With Twingate:** the query goes to the frontend DNS servers (10.30.51.4, 10.30.50.4), which return no A record. It is never forwarded to the backend DNS, so resolution fails, the heartbeat fails, and AWS terminates the instance.

## Prerequisites
- Administrator access (Notepad or PowerShell run as Administrator).
- Ability to run commands while Twingate is NOT connected, to capture the real IPs.

## Confirm the Issue
1. Disconnected from Twingate, run `nslookup squid-proxy.appstream.local`. It should return one or more A record IPs; note them all.
2. Connected to Twingate, run the same command. It should return no IPs.

## Workaround

### Method 1: Manual hosts file update
1. Back up `C:\Windows\System32\drivers\etc\hosts`.
2. While not connected to Twingate, run `nslookup` and copy the A records.
3. Open Notepad as Administrator and edit the hosts file.
4. At the bottom, add one line per A record in the form `<IP> squid-proxy.appstream.local`.
5. Save the file.

### Method 2: Scripted hosts file update
- Run it **once only**, and not after Method 1. If you ran Method 1 or run the script repeatedly, manually remove all `squid-proxy.appstream.local` entries first.
- While NOT connected to Twingate, open PowerShell as Administrator. The script does the following:
  - Copies the hosts file to `hosts.bak`.
  - Appends a blank line.
  - Uses `Resolve-DnsName squid-proxy.appstream.local`, filters to `A` records, and appends `<IP> squid-proxy.appstream.local` lines to the hosts file in ASCII encoding.

### Verify
Open the hosts file in Notepad and confirm it has one `<IP> squid-proxy.appstream.local` line per real A record.

## Configuration Values
- Hostname: `squid-proxy.appstream.local`
- Hosts file: `C:\Windows\System32\drivers\etc\hosts`
- Backup: `C:\Windows\System32\drivers\etc\hosts.bak` (Method 2)
- Backend DNS: 198.19.0.2
- Frontend DNS: 10.30.51.4, 10.30.50.4 (example values from this environment)

## Gotchas
- The IPs for `squid-proxy.appstream.local` differ between environments and can change over time.
- WorkSpaces Pool instances are ephemeral, so apply the change at image creation or automate it with a script.
- Ideally, script the hosts update to run dynamically while Twingate is not running.
- Duplicate entries result from running Method 2 repeatedly or after Method 1.
- The workaround forces local name resolution, which keeps the hostname resolving while Twingate is connected.

## Related Docs
- [Windows Client] Limitations with Multiple NICs and Split-Horizon DNS (https://help.twingate.com/hc/en-us/articles/26275483642525)