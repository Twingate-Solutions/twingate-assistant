---
source: https://help.twingate.com/articles/2009351280-macos-crowdstrike-device-verification-not-working-even-though-data-zta-is-present
type: help
fetched: 2026-11-29
source_version: b3624972f83820788b41634427a2d0605b03e34d490c794ab766c85a9622b833
trust: official
---

# [macOS] Crowdstrike Device Verification not working even though data.zta is present

## Summary
On macOS, Twingate's CrowdStrike device verification can fail even when `data.zta` exists and is populated. The usual cause is wrong ownership or permissions on the CrowdStrike directories or the file. The Twingate client must be able to read `data.zta`, which requires `root:wheel` ownership.

## Key Information
- The CrowdStrike directories and `data.zta` must be owned by user `root` and group `wheel`.
- Twingate has seen cases where the group was `admin` instead of `wheel`. This blocks the client from reading and verifying the file, so the device fails verification.
- Resetting ownership and permissions with the commands below fixes it.
- Last updated 8 months before the page was scraped.

## Prerequisites
- `data.zta` already exists and is populated. The page refers to a separate article, "Crowdstrike is not detected" (https://help.twingate.com/hc/en-us/articles/7689887858205-Crowdstrike-is-not-detected), for confirming this.
- Terminal access on the Mac with `sudo` privileges.

## Step-by-Step
Run in Terminal:

```
sudo chown root:wheel /Library/Application\ Support/CrowdStrike
sudo chmod 755 /Library/Application\ Support/CrowdStrike
sudo chown root:wheel /Library/Application\ Support/CrowdStrike/ZeroTrustAssessment
sudo chmod 744 /Library/Application\ Support/CrowdStrike/ZeroTrustAssessment
sudo chown root:wheel /Library/Application\ Support/CrowdStrike/ZeroTrustAssessment/data.zta
sudo chmod 644 /Library/Application\ Support/CrowdStrike/ZeroTrustAssessment/data.zta
```

## Configuration Values
| Path | Owner:Group | Mode |
|---|---|---|
| `/Library/Application Support/CrowdStrike` | root:wheel | 755 |
| `/Library/Application Support/CrowdStrike/ZeroTrustAssessment` | root:wheel | 744 |
| `/Library/Application Support/CrowdStrike/ZeroTrustAssessment/data.zta` | root:wheel | 644 |

## Gotchas
- Escape the space in `Application Support` with a backslash, or quote the path.
- The `ZeroTrustAssessment` directory is mode 744, per the source. Only the owner has execute/search permission on it, so non-root users can't traverse into it. The page doesn't explain how the client reads the file under this mode, so use the values as published.
- Check the group first (`ls -l`). A `root:admin` mismatch is the known failure pattern.
- The page does not say whether the Twingate client needs a restart or re-check after the permissions change.

## Related Docs
- Crowdstrike is not detected (https://help.twingate.com/hc/en-us/articles/7689887858205-Crowdstrike-is-not-detected)