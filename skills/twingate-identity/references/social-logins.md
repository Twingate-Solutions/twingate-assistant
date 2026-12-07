---
source: https://www.twingate.com/docs/social-logins
type: docs
fetched: 2026-12-06
source_version: 8c6b4fd22db9ba5da92a48ba2bcec994587e1ac9fa10e8b13fddf1c6fcda64d0
trust: official
---

# Social Logins

## Summary
Twingate supports social identities (Google, Microsoft, LinkedIn, GitHub) for sign-in when no third-party Identity Provider is available. Admins invite and manage social-login users from the Team page in the Admin Console.

## Key Information
- Four supported providers: Google, Microsoft, LinkedIn, GitHub.
- Users may sign in with any account from these providers, provided the account's email matches the user's email in Twingate.
- Invitees must accept the invite via email before first sign-in. The invite email contains a link to download the Client and log in.
- User menu (three dots on the user's record) options:
  - **Edit**: update the display name.
  - **Manage Role**: change the user's role.
  - **Disable**: temporarily block login without removing the user.
  - **Remove**: delete the user completely.

## Prerequisites
- Access to the Twingate Admin Console with permission to manage users on the Team page.
- The invitee's email address must match the email on their social account.

## Step-by-Step: Invite a User
1. In the Admin Console, go to the Team page and open the Users tab.
2. Click **Add User**.
3. Enter the user's email address.
4. Click **Send Invite Email**.
5. The user accepts the invite from their email, downloads the Client, and logs in with a supported social account.

## Step-by-Step: Manage a User
1. On the Team page, click the three dots at the right of the user's record.
2. Choose Edit, Manage Role, Disable, or Remove.

## Configuration Values
None. No env vars, CLI flags, or API parameters are described on this page.

## Gotchas
- **Disabled users are still billed.** Use Remove to stop being billed for a user.
- The social account's email must match the Twingate user email, or login will not work.
- Users cannot sign in until they accept the email invite.

## Related Docs
- Admins guide (https://www.twingate.com/docs/admins): roles and role assignment.
- Offboarding Users, social logins scenario (https://www.twingate.com/docs/offboarding-users#scenario-1-offboarding-users-with-social-logins): how to offboard social-login users.