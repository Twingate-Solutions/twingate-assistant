---
source: https://www.twingate.com/docs/offboarding-users
type: docs
fetched: 2026-12-06
source_version: 543542de1a94c9e7922a283d8bad678f5d8bee225f749a10a2b53ddc62c95093
trust: official
---

# How to Offboard Users

## Summary
Describes how to revoke a departing user's access in Twingate in two scenarios: social logins (Microsoft, Google, LinkedIn, GitHub) and enterprise identity providers (Okta, Entra ID). Social login users are disabled or deleted in the Admin Console. IdP users are handled in the IdP, and their devices should also be blocked in Twingate for immediate revocation.

## Key Information
- **Social logins:** Manage the user directly in the Twingate Admin Console.
- **Enterprise IdP:** Make the change in the IdP; it syncs to Twingate automatically, but sync may be delayed depending on the IdP and its settings.
- **Disabled users:** Cannot sign in, account information is retained, and they still count toward billable users.
- **Deleted users:** Account information is permanently removed, and they no longer count toward billable users.
- **Blocked devices:** Cannot access any Resources until unblocked.

## Prerequisites
- Administrative access to the Twingate Admin Console.
- Administrative access to the enterprise IdP (Scenario 2).

## Step-by-Step

### Scenario 1: Social logins
1. Sign in to the Admin Console as an admin.
2. Go to the **Teams** page.
3. Find the user.
4. Choose **Disable** or **Delete**.
5. Confirm the action.

### Scenario 2: Enterprise IdP
1. Log in to the IdP.
2. For full offboarding, disable or delete the user in the IdP.
3. To remove only Twingate access, remove the user from the groups synced to Twingate.
4. For immediate revocation, sign in to the Twingate Admin Console, go to **Devices**, and block the user's device(s).

## Configuration Values
None. This process is UI-based, and the page lists no env vars, CLI flags, or API parameters.

## Gotchas
- Disabling a user does not stop billing. Delete the user if you need them to stop counting as billable.
- Deletion permanently removes account information.
- IdP sync delays can leave access active temporarily. Block devices in Twingate to close that gap.
- Blocking a device affects the device, not the user account. Block every device the user has used.
- Removing a user from synced groups only removes the access those groups grant. It does not offboard the user from the organization.

## Related Docs
No related page URLs appear in the source material.