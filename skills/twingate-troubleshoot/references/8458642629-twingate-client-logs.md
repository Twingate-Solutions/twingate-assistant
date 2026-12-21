---
source: https://help.twingate.com/articles/8458642629-twingate-client-logs
type: help
fetched: 2026-12-20
source_version: 40b24ec7d7011c4c37a8dfe1fb5e9706b738ecebc668d5a3a3176ce6d9ec4769
trust: official
---

# Twingate Client Logs

**Source:** https://help.twingate.com/articles/8458642629-twingate-client-logs

## Summary
Explains how to collect Twingate Client logs on Android, iOS, Linux, macOS, and Windows. Windows and macOS support a preferred in-client upload tied to a support ticket, or manual retrieval. Linux uses the `twingate` CLI and `journalctl`.

## Key Information
- Detailed logging is **not retroactive**. Enable it, then reproduce the issue before collecting logs.
- Preferred method on Windows/Mac: upload from the Client (More > Troubleshoot > Upload Logs...).
- The upload ticket queue is unmonitored, so you need an active support ticket ID.
- Admins without a ticket should create one first at help.twingate.com (https://help.twingate.com) via "Open a Support Request".

## Prerequisites
- "Collect Detailed Logs" enabled (Linux: log-level `debug`).
- An existing support ticket ID (for upload or attaching files).

## Enable Detailed Logs
- **macOS/Windows:** tray icon > More > Troubleshoot > check "Collect Detailed Logs".
- **iOS:** gear icon / user initials > enable Collect Detailed Logs.
- **Android:** Settings burger icon (top left) > Advanced > enable Collect Detailed Logs.

## Step-by-Step

**Windows/Mac upload**
1. More > Troubleshoot > Upload Logs...
2. At "Upload Diagnostic Logs", click Create Ticket to approve.
3. In the browser page, enter the Existing Support Request ID and a description.
4. Click Upload Logs.

**Manual retrieval**
- **Windows:** More > Troubleshoot > View Logs opens two Explorer windows. Compress the contents and attach them to the support request.
- **Mac:** More > Troubleshoot > View Logs > Finder.

**Linux**
1. Check the level: `sudo twingate config` (look at `log-level`).
2. Set debug: `sudo twingate config log-level debug`
3. Restart: `twingate stop`, then `twingate start`.
4. Reproduce the issue.
5. Generate the bundle: `sudo twingate report` (ZIP saved in the current directory).
6. Live view: `sudo journalctl -u twingate --since "1 hour ago"`

**iOS**
- Not logged in: Settings gear (top right) > Share with Developer > Save to Files > attach each file to the ticket.
- Logged in: Profile image > Share with Developer > Save to Files > attach each file to the ticket.

**Android/ChromeOS:** Settings burger icon > Advanced > Share Logs with developer.

## Configuration Values
- **Linux config:** `log-level` (set to `debug`)
- **Windows log paths:** `%LOCALAPPDATA%\Twingate\logs\`, `%PROGRAMDATA%\Twingate\logs\`
- **Mac log paths:** `~/Library/Group Containers/6GX8KVTR9H.com.twingate.com/Logs/`, `/private/var/log/twingate/`
- **Linux fallback log (no journalctl):** `/var/log/twingated.log`

## Gotchas
- Enabling logging after the issue occurred captures nothing useful. You must reproduce the issue.
- On Linux, restart the Client after changing the log level, or the change won't apply.
- In containers or headless mode, `journalctl` may be missing. Use `/var/log/twingated.log`.
- Uploads to an unmonitored queue are not seen unless linked to a valid ticket ID.

## Related Docs
- Twingate Support portal: help.twingate.com (https://help.twingate.com)