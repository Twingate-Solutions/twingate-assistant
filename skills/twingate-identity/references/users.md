---
source: https://www.twingate.com/docs/users
type: docs
fetched: 2026-12-06
source_version: 0765b0526c2c8c33a73b6b3e4a8cfae748596e76cd15f3b49bbe602e1f4da303
trust: official
---

# Users

## Summary
Twingate users are managed either manually through the Admin Console (default social logins) or automatically via a connected Identity Provider (IdP). New users only get the "Everyone" group, so they have no Resource access unless Resources are assigned to that group or the user is added to other groups. The page also lists the admin roles and their permissions.

## Key Information
- **Default auth:** Social logins (Google, Microsoft, GitHub, LinkedIn). Invite users from the **Teams** page in the Admin Console and deactivate inactive users there.
- **With a third-party IdP:** Users are synced from the IdP and cannot be modified in the Admin Console. Creation and deactivation changes come from the IdP. Sync method and timing vary by provider.
- **Default access:** All users are placed in the "Everyone" group only. No Resource access unless Resources are added to Everyone or the user is assigned to a Group.
- **Viewing access:** A user's detail page shows accessible Resources as a list or an Access Graph. The Access Graph maps groups, Resources, paths, and policies, and can be filtered by Group, Remote Network, or Resource.
- **Billing:** You are billed for all synced users and any service accounts you create.
- **Offboarding:** Users can be disabled or deleted when access is no longer needed.

## Admin Roles
| Role | Permissions |
|---|---|
| Admin | Full read/write across the Admin Console |
| Viewer | Read-only everywhere, except the Secure DNS and Client Configuration pages (under Internet Security) and Billing |
| DevOps | Read/write in the Network tab; read-only elsewhere, except Secure DNS, Client Configuration, and Billing |
| Internet Security | Read/write in the Internet Security tab; read-only elsewhere except Billing |
| Helpdesk | Reset user MFA, verify/unverify devices, add/delete/verify/unverify serial numbers; read-only elsewhere, except Secure DNS, Client Configuration, and Billing |
| Access Reviewer | Access Requests page only |
| Billing | Billing page only (manage plan and payment details) |

## Prerequisites
- Access to the Twingate Admin Console with sufficient admin permissions.
- For IdP-managed users: a configured Identity Provider.

## Step-by-Step (inferred from the page)
1. Invite users from the Teams page (social login) or sync them from your IdP.
2. Add Resources to the Everyone group or assign users to specific Groups.
3. Verify access on the user's detail page (list or Access Graph).
4. Offboard users by disabling or deleting them (or deactivating in the IdP).

## Configuration Values
None (no env vars, CLI flags, or API params on this page).

## Gotchas
- New users cannot reach any Resource until group assignments or Resources are configured.
- With an IdP connected, manual edits to users in the Admin Console are not possible; make changes in the IdP.
- Synced users and service accounts count toward billing.
- Several admin roles are exempt from read-only limits, or restricted, on the Secure DNS, Client Configuration, and Billing pages. Check the role carefully.

## Related Docs
- Social Logins (https://www.twingate.com/docs/social-logins)
- Identity Providers (https://www.twingate.com/docs/identity-providers)
- Groups (https://www.twingate.com/docs/groups)
- Subscription Management (https://www.twingate.com/docs/subscription-management)
- Offboarding Users (https://www.twingate.com/docs/offboarding-users)
- Admins (https://www.twingate.com/docs/admins)