---
source: https://help.twingate.com/articles/8458642629-twingate-client-logs
type: help
fetched: 2026-12-14
source_version: 47c05f809b9a775fd4b6b427e6c6f96c0d6afc80eef551a74be29b48403beed4
trust: official
---

# Page Title
Twingate Client Logs (https://help.twingate.com/articles/8458642629-twingate-client-logs)

## Summary
Explains how to collect Twingate Client logs on Windows, macOS, Linux, iOS, Android, and ChromeOS. Covers enabling detailed logging, the preferred upload method for Windows/Mac, manual retrieval, and Linux CLI commands.

## Key Information
- Detailed logging is not retroactive. Enable it, then reproduce the issue before collecting logs.
- Preferred method for Windows and Mac: in-client log upload, which attaches logs to an existing support ticket.
- Manual retrieval is available on Windows and Mac. Compress the logs and upload them to the existing support request.
- Linux uses `sudo twingate report` to produce a ZIP of diagnostics in the current working directory.
- The Linux Client runs as a systemd service. Logs are viewable via `journalctl`.

## Prerequisites
- An active support ticket ID. The upload queue is unmonitored. Admins without a ticket should open one first at help.twingate.com (https://help.twingate.com) via "Open a Support Request".
- Detailed logging enabled, and the issue reproduced afterward.

## Step-by-Step

**Enable detailed logs**
- macOS/Windows: tray icon > More > Troubleshoot > confirm a checkmark next to Collect Detailed Logs.
- iOS: tap the gear icon or user initials > enable Collect Detailed Logs.
- Android: tap the burger icon (top left) > Advanced > enable Collect Detailed Logs.

**Method 1: Upload (Windows/Mac)**
1. More > Troubleshoot > Upload Logs...
2. At the Upload Diagnostic Logs prompt, click Create Ticket.
3. In the browser page, enter the existing ticket ID and a description, then click Upload Logs.

**Method 2: Manual (Windows/Mac)**
- Windows: More > Troubleshoot > View Logs. Two Explorer windows open.
- Mac: More > Troubleshoot > View Logs > Finder.

**Linux**
1. `sudo twingate config` and check `log-level`.
2. If not debug: `sudo twingate config log-level debug`
3. Restart: `twingate stop`, then `twingate start`.
4. Reproduce the issue.
5. `sudo twingate report` and attach the ZIP to the ticket.

**iOS**
- Not logged in: gear icon > Share with Developer > Save to Files > attach each file to the ticket.
- Logged in: Profile image > Share with Developer > Save to Files > attach each file to the ticket.

**Android/ChromeOS**
- Burger icon > Advanced > Share Logs with developer.

## Configuration Values
- Linux config key: `log-level` (set to `debug`)
- Windows log paths: `%LOCALAPPDATA%\Twingate\logs\` and `%PROGRAMDATA%\Twingate\logs\`
- Mac log paths: `~/Library/Group Containers/6GX8KVTR9H.com.twingate.com/Logs/` and `/private/var/log/twingate/`
- Linux fallback log (no journalctl, e.g. container or headless): `/var/log/twingated.log`
- Live Linux viewing: `sudo journalctl -u twingate --since "1 hour ago"`

## Gotchas
- Logs captured before detailed or debug logging was enabled will lack detail.
- The Linux Client must be restarted after changing the log level.
- The upload ticket queue is unmonitored, so a valid existing ticket ID is required.
- Without journalctl (containers, headless), use `/var/log/twingated.log`.

## Related Docs
- Twingate Support Portal (https://help.twingate.com)