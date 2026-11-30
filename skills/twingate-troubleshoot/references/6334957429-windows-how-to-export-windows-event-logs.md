---
source: https://help.twingate.com/articles/6334957429-windows-how-to-export-windows-event-logs
type: help
fetched: 2026-11-29
source_version: 274be30124f32525153fe702618bb58302b9a236315206aacfc68b2124505e0f
trust: official
---

# Page Title
[Windows] How To Export Windows Event Logs

## Summary
Describes how to export the Windows Application and System event logs using Event Viewer. These logs help troubleshoot issues that prevent the Twingate Client from starting or running as expected. Last updated 8 months before the page was scraped.

## Key Information
- Applies to the Windows platform.
- Logs are exported as `.evtx` (Event files) via Event Viewer.
- Two logs are exported: **Application** and **System**.
- Exported files can be large; zipping them is recommended before sending (e.g., to support).

## Prerequisites
- Access to the Event Viewer application and the underlying event logs.
- Some environments restrict this access through IT or Security teams, so you may need their approval or assistance.

## Step-by-Step
1. Press the Windows key, type `Event`, and select the **Event Viewer** app.
2. Double-click **Windows Logs** to expand it.
3. Highlight the **Application** log.
4. In the **Actions** pane on the right, select **Save All Events As...**
5. In the Save As dialog, enter a file name and confirm **Event files (*.evtx)** is selected under *Save as type*.
6. Highlight the **System** log and repeat steps 4 and 5.
7. Optionally zip/compress the exported files for easier transfer.

## Configuration Values
- None (no env vars, CLI flags, or API parameters).
- Save as type: `Event files (*.evtx)`.

## Gotchas
- Event Viewer access may be blocked by organizational policy.
- Both the Application and System logs should be exported; the process must be repeated for System.
- Large log files may be difficult to send without compression.

## Related Docs
- No related pages or URLs are listed in the source material.