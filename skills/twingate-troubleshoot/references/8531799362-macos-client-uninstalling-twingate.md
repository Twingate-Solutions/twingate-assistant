---
source: https://help.twingate.com/articles/8531799362-macos-client-uninstalling-twingate
type: help
fetched: 2026-12-20
source_version: 23238cbb7173e95afb498768f13daf9d915190aeab3d616df28077ebc69a0dae
trust: official
---

# [macOS Client] Uninstalling Twingate

## Summary
Uninstalling the Twingate macOS Client means quitting the app and moving it to the Bin (Trash). For the Standalone Client, this also removes the bundled System Extension, and you confirm a prompt during removal.

## Key Information
- Removal is done by quitting the app, then dragging it to the Bin.
- Alternative: right-click the app and choose **Move to Bin**.
- The Standalone Client includes a System Extension. Uninstalling it removes the extension too.
- When prompted during Standalone Client removal, click **Continue**.
- The page was last updated about 3 months before it was scraped.

## Prerequisites
- Twingate macOS Client installed.
- The application must be quit before removal.

## Step-by-Step
1. Quit the Twingate application.
2. Do one of the following:
   - Drag the Twingate app to the Bin, or
   - Right-click the app and select **Move to Bin**.
3. If you are removing the Standalone Client, click **Continue** when prompted to remove the System Extension.

## Configuration Values
None. No environment variables, CLI flags, or API parameters are documented on this page.

## Gotchas
- The System Extension is only removed automatically with the Standalone Client. Skipping or dismissing the prompt may leave it in place.
- Quit the app first. Removing it while it is running is not covered by the documentation.
- The page does not document cleanup of leftover configuration or data files, or removal of the device from the Twingate Admin Console. Check Twingate's other docs for these.

## Related Docs
- No related links appear in the source material.