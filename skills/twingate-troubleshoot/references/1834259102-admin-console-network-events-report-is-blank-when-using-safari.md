---
source: https://help.twingate.com/articles/1834259102-admin-console-network-events-report-is-blank-when-using-safari
type: help
fetched: 2026-12-06
source_version: 8741a3aac739df3af6bcebf346390cb00c47f3275d8196490ab034764f50dfee
trust: official
---

# Page Title
Admin Console: Network Events Report is blank (Safari)

## Summary
Downloading a Network Events report from the Twingate Admin Console in Safari on macOS produces an uncompressed file with only the CSV header row and no data. Other browsers return a proper gzipped report. No fix exists; the workaround is to use a different browser.

## Key Information
- Applies to: Twingate Admin Console, macOS platform.
- Safari download: file has no extension and contains only the CSV header line.
- Non-Safari browsers (e.g., Chrome): file is gzipped (.gzip), has an extension, and contains the events.
- If a .gzip file from a non-Safari browser is also blank, the report may not have been successfully generated yet.

## Prerequisites
- Access to the Twingate Admin Console.
- A generated network analytics (Network Events) report available for download.

## Step-by-Step (Workaround)
1. Generate the network analytics report in the Admin Console.
2. Download it using a browser other than Safari (Chrome confirmed to work).
3. If the file is still blank, wait and retry the download. The source says "Wait X minutes" without specifying a duration.

## Configuration Values
- None. No env vars, CLI flags, or API parameters are given.

## Gotchas
- There is currently no resolution for the Safari issue.
- Safari's output lacks a file extension and is not compressed, so it looks like a plain CSV with headers only.
- A blank file in other browsers likely means generation is incomplete, not a browser problem.
- The wait time in the source is a placeholder ("X minutes"), so no exact value is documented.

## Related Docs
- None linked in the source material.