---
source: https://help.twingate.com/articles/9450787885-macos-client-twingate-menu-bar-icon-not-visible
type: help
fetched: 2026-12-20
source_version: a30403e646582bdbd8f1ddbd186c1a61ef87340ec234a472fb9becc91d862fa5
trust: official
---

# [macOS Client] Twingate Icon Not Visible in Menu bar

## Summary
On MacBooks with a camera notch, menu bar icons that run into the notch get truncated. The Twingate Client icon can be hidden even though the Twingate process is running. The fix is to free up menu bar space or use a display without a notch.

## Key Information
- **Applies to:** Twingate Client on macOS, on MacBooks with a camera notch in the top menu bar.
- **Cause:** Many menu bar app icons approach the notch and the overflow is truncated (hidden).
- **Symptom:** After launching the Twingate Client, no icon appears in the menu bar. Activity Monitor shows the Twingate process is running.
- **Resolution:** The page says macOS 27 introduces native menu bar expansion to handle the notch. For earlier macOS versions, use one of the workarounds below.

## Prerequisites
- A notched MacBook (the page's example is a MacBook Pro M1 Pro).
- Twingate Client installed and running (verify in Activity Monitor).

## Step-by-Step (Workarounds for earlier macOS versions)
1. **Use an external monitor** without a notch. All menu bar icons, including Twingate, should display.
2. **Use a third-party menu bar manager** that collapses and expands icons. Twingate does not endorse any specific app; use is at your discretion.
3. **Quit other menu bar apps** until the Twingate icon appears.
4. Once the icon is visible, hold **Command** and click-drag icons to reorder them.

## Configuration Values
None. No env vars, CLI flags, or API parameters are involved.

## Gotchas
- The icon being absent does not mean Twingate failed to start. Check Activity Monitor first.
- Reordering icons with Command+drag only works once the Twingate icon is visible.
- Third-party menu bar tools are not endorsed or supported by Twingate.
- Reinstalling the client is not described as a fix for this issue.

## Related Docs
No related pages are linked in the source.