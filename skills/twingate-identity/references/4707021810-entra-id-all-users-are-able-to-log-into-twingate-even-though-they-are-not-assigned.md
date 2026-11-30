---
source: https://help.twingate.com/articles/4707021810-entra-id-all-users-are-able-to-log-into-twingate-even-though-they-are-not-assigned
type: help
fetched: 2026-11-29
source_version: 5479b91db7b72abd56e3a6f835a360089123e178e7b4d902eaf220d7baffd798
trust: official
---

# Page Title
[Entra ID] All users are able to log into Twingate even though they are not assigned

## Summary
Any user in an Entra ID tenant can log in to Twingate when the Twingate enterprise application does not require assignment. These users are not part of a synced group, and can end up "stuck" in Twingate with no obvious way to remove them. The fix is to require assignment in Entra ID and re-run provisioning scoped to assigned users and groups only.

## Key Information
- Cause: the Entra ID enterprise application setting **Assignment required** is set to **No**.
- With it set to No, any user in the tenant can log in to Twingate. This is true even if the user is not in a synced group, or if provisioning (Entra's name for syncing) was never set up.
- Users who get in this way are not removed by normal sync, so they persist in Twingate.
- Last updated 8 months ago, per the source page.

## Prerequisites
- Admin access to the Twingate enterprise application in Entra ID.
- Provisioning configured for the Twingate application (needed to run the provisioning task).

## Step-by-Step
**Fix the root cause and remove unwanted users**
1. In Entra ID, open the Twingate enterprise application.
2. Set **Assignment required** to **Yes**.
3. In Provisioning, set **Scope** to **Sync only assigned users/groups**.
4. Run a Provisioning task to remove the unwanted users.

**Remove users who were added manually through this path**
1. Assign those users to the Twingate enterprise application.
2. Remove them from the application again. This triggers their removal from Twingate.

## Configuration Values
- Entra ID setting: `Assignment required` = `Yes`
- Entra ID Provisioning > Scope: `Sync only assigned users/groups`

## Gotchas
- Setting `Assignment required` to Yes alone may not remove existing unwanted users. A Provisioning task with the correct scope is also needed.
- Users who were added via the open-login path must be assigned and then unassigned to trigger removal.
- Not being in a synced group does not prevent login while `Assignment required` is No.

## Related Docs
No related page links are given in the source material.