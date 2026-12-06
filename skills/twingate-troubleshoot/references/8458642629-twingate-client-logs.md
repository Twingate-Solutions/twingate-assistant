---
source: https://help.twingate.com/articles/8458642629-twingate-client-logs
type: help
fetched: 2026-12-06
source_version: 4cf2c977535b22aecb4bba0c955b2a955361d06294bd7857ce8b0f5f13b8f83d
trust: official
---

# Twingate Client Logs

**Source:** https://help.twingate.com/articles/8458642629-twingate-client-logs

## Summary
Explains how to collect Twingate Client logs on Android/ChromeOS, iOS, Linux, macOS, and Windows for support cases. Detailed logging must be enabled first and the issue reproduced afterward. Windows and macOS support in-client upload (preferred) or manual retrieval.

## Key Information
- Enable detailed logs before collecting. It is **not retroactive**, so reproduce the issue afterward.
- Windows/macOS: in-client upload is the preferred method.
- The upload ticket queue is unmonitored. An active support ticket ID is required to link logs.
- Admins without a ticket: open one via help.twingate.com (https://help.twingate.com) with **Open a Support Request**.

## Prerequisites
- An existing support ticket ID (for upload).
- Detailed/debug logging enabled, and the issue reproduced afterward.
- Linux: `sudo` access.

## Enabling Detailed Logs
- **macOS/Windows:** tray icon > More > Troubleshoot > confirm checkmark on **Collect Detailed Logs**.
- **iOS:** gear icon / user initials > enable **Collect Detailed Logs**.
- **Android:** Settings "burger" icon > Advanced > enable **Collect Detailed Logs**.

## Step-by-Step

**Method 1: Upload (Windows/Mac)**
1. More > Troubleshoot > Upload Logs...
2. At the Upload Diagnostic Logs prompt, click **Create Ticket**.
3. In the browser page, enter the existing ticket ID and a description.
4. Click **Upload Logs**.

**Method 2: Manual (Windows/Mac)**
- Windows: More > Troubleshoot > View Logs. Two Explorer windows open. Compress the contents and attach them to the ticket.
- Mac: More > Troubleshoot > View Logs > Finder.

**Linux**
1. Check the level: `sudo twingate config` (look at `log-level`).
2. Set debug: `sudo twingate config log-level debug`
3. Restart: `twingate stop`, then `twingate start`.
4. Reproduce the issue.
5. Generate the bundle: `sudo twingate report` (ZIP saved in the current directory).

**iOS**
- Not logged in: gear icon > Share with Developer > Save to Files > attach files to the ticket.
- Logged in: Profile image > Share with Developer > Save to Files > attach files to the ticket.

**Android/ChromeOS:** Settings "burger" icon > Advanced > **Share Logs with developer**.

## Configuration Values / Paths
- Windows logs: `%LOCALAPPDATA%\Twingate\logs\` and `%PROGRAMDATA%\Twingate\logs\`
- macOS logs: `~/Library/Group Containers/6GX8KVTR9H.com.twingate.com/Logs/` and `/private/var/log/twingate/`
- Linux fallback log (no journalctl, e.g. container/headless): `/var/log/twingated.log`
- Linux live view: `sudo journalctl -u twingate --since "1 hour ago"`
- Linux setting: `log-level` (set to `debug`)

## Gotchas
- Debug and detailed logging aren't retroactive. Logs captured before enabling won't include detail.
- Linux requires a Client restart (`twingate stop` / `twingate start`) after changing the log level.
- On Linux without `journalctl`, retrieve `/var/log/twingated.log` instead.
- The upload queue is unmonitored. Without a valid ticket ID, nobody will see the logs.

## Related Docs
- Twingate Help Center (https://help.twingate.com), for opening a support request.