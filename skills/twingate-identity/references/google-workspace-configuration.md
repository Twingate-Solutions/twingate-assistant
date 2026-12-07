---
source: https://www.twingate.com/docs/google-workspace-configuration
type: docs
fetched: 2026-12-06
source_version: da4ede4ba5728d2c8a4d71c2f2dfe93e56e2b8961fced1e6250cf0990b963de1
trust: official
---

# Google Workspace Configuration

## Summary
Twingate integrates with Google Workspace to sync users, delegate authentication to Google, and optionally sync groups and OUs. Sync uses the Google Workspace Directory API, authorized via OAuth by an admin from Settings > Identity Provider in the Twingate Admin Console.

## Key Information
- Twingate needs read permission on Google Workspace groups even if Group Sync is disabled (disabled by default).
- Authentication is delegated to Google. A user's email must match a configured Google Workspace domain, or they cannot authenticate. This also applies to Admin Console admins.
- Multiple domains in the same Google Workspace account are supported. Add them via Settings > Identity Provider > "+ Add Domain". Only domains already configured and authorized in Google Workspace can be added.
- User changes sync in real time via webhooks. Groups and OUs are polled (the Directory API has no real-time sync for them):
  - Starter: every 24 hours
  - Teams, Business, Enterprise: every 2 hours
- "Manually Sync Now("⋯" action menu) starts a sync immediately, but it can still take several minutes.
- Inactive Google users are synced but marked inactive in Twingate and cannot sign in.
- Synced data: first and last names, email addresses, avatars, and group membership (if Group Sync is on).

## Prerequisites
- Google Workspace admin with one of these roles: Super Admin, Groups Admin, User Management Admin, Help Desk Admin, or a custom admin role with "Users: Read" and "Groups: Read" under Admin API.
- Domains already authorized in Google Workspace (for multi-domain).
- Third-party app access to Google Workspace Admin not blocked (see Gotchas).

## Step-by-Step
1. In the Twingate Admin Console, go to Settings > Identity Provider and enable the Google Workspace integration, then sign in to your Google Workspace domain.
2. Configure the Twingate application in the Google Workspace Admin Console and enable user and group sync.
3. (Optional) Enable group and/or OU sync from the "⋯" action menu.
4. (Optional) Enable Selective Sync: in the "Selective Sync" panel click "Manage Selection", pick groups/OUs, and save. It applies on the next sync.

## Configuration Values
- Selective Sync: syncs selected groups, their children, and all users in synced groups. Unselected groups/OUs and users outside synced groups are not synced.
- Disable Selective Sync by deselecting all groups in "Manage Selection"; everything then syncs.
- Behavior when Group/OU sync is disabled:
  - Selective Sync off: groups/OUs with Resource access convert to Twingate Groups; those without access are deleted.
  - Selective Sync on: all synced groups/OUs are deleted, even those with Resource access.

## Gotchas
- Include at least one group containing your own account in Selective Sync. If you omit yourself, have another admin add you or contact the Help Center (https://help.twingate.com).
- Deselecting groups/OUs in Selective Sync deletes them even if they grant Resource access.
- An authorization error usually means third-party access is restricted. Check Security > API Controls > Manage Google Services for "Google Workspace Admin" marked Restricted. Fixes:
  - Change Google Workspace Admin to Unrestricted, or
  - In Security > API Controls > Manage Third-Party App Access, find Twingate, click "Change access", select "Trusted: Can access all Google services", and click "Change".
- Group and OU changes are not real-time; expect up to 2 or 24 hours of delay depending on plan.

## Related Docs
- Google Workspace domain documentation (https://support.google.com/a/answer/7502379)
- Custom admin roles (https://support.google.com/a/answer/1219251)
- Google administrator roles (https://support.google.com/a/answer/2405986)
- Twingate Groups (https://www.twingate.com/docs/groups)
- Twingate Help Center (https://help.twingate.com)