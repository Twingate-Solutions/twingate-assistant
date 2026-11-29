---
source: https://help.twingate.com/articles/8458642629-twingate-client-logs
type: help
fetched: 2026-11-29
source_version: cb605021e0a79fe214f8eedc1388ec4cf0c3284aa3d68eeb746bf357f153e543
trust: official
---

# Twingate Client Logs

## Summary
Explains how to collect Twingate Client logs on Android, iOS, Linux, macOS, and Windows for support cases. Windows and macOS can upload logs directly from the Client (preferred) or collect them manually. Linux uses the `twingate` CLI, and mobile uses in-app share options.

## Key Information
- Enable detailed/debug logging **before** reproducing the issue. It is not retroactive, so reproduce the issue again after enabling it.
- Windows/macOS upload is the preferred method: **More > Troubleshoot > Upload Logs...**
- The upload page feeds an unmonitored ticket queue, so you need an active support ticket ID.
- Linux runs as a systemd service. Logs are readable via `journalctl`.

## Prerequisites
- An existing support request ID (admins without one can open a request at help.twingate.com (https://help.twingate.com) with the **Open a Support Request** button).
- Detailed logging enabled (see below).

## Step-by-Step

**Enable detailed logs**
- macOS/Windows: tray icon > **More > Troubleshoot**, confirm a checkmark next to **Collect Detailed Logs**.
- iOS: gear icon / user initials > enable **Collect Detailed Logs**.
- Android: burger icon (top left) > **Advanced** > enable **Collect Detailed Logs**.

**Windows/macOS upload**
1. **More > Troubleshoot > Upload Logs...**
2. Click **Create Ticket** at the Upload Diagnostic Logs prompt.
3. In the browser, enter the ticket ID in **Existing Support Request ID**, add a description, and click **Upload Logs**.

**Manual retrieval (Windows/macOS)**
- Use **More > Troubleshoot > View Logs** (on Mac, choose Finder).
- Compress the logs and attach them to the support request.

**Linux**
1. `sudo twingate config` and check `log-level`.
2. If it is not `debug`: `sudo twingate config log-level debug`
3. Restart: `twingate stop`, then `twingate start`.
4. Reproduce the issue.
5. `sudo twingate report` creates a ZIP in the current working directory. Send it to support.

**iOS**
- Not logged in: gear icon > **Share with Developer > Save to Files**, then attach each file to the ticket.
- Logged in: profile image > **Share with Developer > Save to Files**, then attach each file to the ticket.

**Android/ChromeOS**
- Burger icon > **Advanced** > **Share Logs with developer**.

## Configuration Values
- Linux config key: `log-level` (set to `debug`)
- Windows log paths: `%LOCALAPPDATA%\Twingate\logs\` and `%PROGRAMDATA%\Twingate\logs\`
- macOS App Store: `~/Library/Group Containers/group.com.twingate/Logs/`
- macOS standalone: `~/Library/Group Containers/6GX8KVTR9H.com.twingate.com/Logs/` and `/private/var/log/twingate/`
- Linux without journalctl (container/headless): `/var/log/twingated.log`
- Live Linux review: `sudo journalctl -u twingate --since "1 hour ago"`

## Gotchas
- Logs captured before detailed/debug logging was enabled will lack the needed detail.
- On Linux, the Client must be restarted for the log level change to take effect.
- On Linux, `sudo twingate report` writes the ZIP to the current directory.
- Uploads without a valid ticket ID go to an unmonitored queue.

## Related Docs
- None linked in the source beyond help.twingate.com (https://help.twingate.com).