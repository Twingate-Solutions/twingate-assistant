---
source: https://www.twingate.com/docs/identity-providers
type: docs
fetched: 2026-12-20
source_version: 0f44b959aaf7075e7714203f5cee1ae607ecdf7b0f6e6c139d319f098000271c
trust: official
---

# Identity Providers

## Summary
Twingate supports Google Workspace on all plans and additional IdPs (Entra ID, Okta, OneLogin, JumpCloud, Keycloak) on Business and Enterprise plans. Multiple IdPs, including multiple instances of the same one, can be connected to one account. Social-login users can be added manually by an admin.

## Key Information
- Supported IdPs: Entra ID (formerly Azure AD), Google Workspace, Okta, OneLogin, JumpCloud, Keycloak.
- Users can be auto-added/synced from one or more IdP directories.
- Social login users (Google, Microsoft, GitHub, LinkedIn) can be added manually, useful for contractors or external parties.
- IdPs can be renamed for easier tracking. View each user's source on the Teams page by filtering by Source.
- Twingate recommends its native Universal 2FA regardless of IdP. It allows 2FA per Resource with no application configuration.

## Prerequisites
- Business or Enterprise plan for any IdP other than Google Workspace.
- Admin access to the Admin Console (Settings > Identity Provider).

## Step-by-Step

**Connect first IdP:** If social login is enabled, you are prompted to keep or remove social login users. Removing them is recommended for a smoother transition.

**Add another IdP:** Activation is additive. It creates a new Admin user (for the account you sign in with during setup) in the Everyone Group. Existing users keep their roles, Groups, and devices. The new IdP becomes an additional sign-in option. Setup asks you to confirm the changes are not reversible. To reverse, disconnect the new IdP.

**Migrate between IdPs:**
1. Connect and activate the new IdP.
2. Assign Admin role to at least one more user from the new IdP.
3. Grant the new IdP's users access to needed Resources.
4. Disconnect the old IdP (its users and synced groups are removed).

**Disconnect an IdP:** Use the options section of the configured IdP on the Identity Provider page. If this would remove all admins, you must enter the email of a new admin, who must be able to log in via a supported social login (Google, Microsoft, GitHub, LinkedIn). Then re-authenticate to the Admin Console with that email.

## Gotchas
- Disconnecting an IdP removes all its users and synced groups.
- Users are not moved or merged between IdPs, even with matching emails. A person in two IdPs appears as two users, and access doesn't carry over.
- At least one admin must remain on the account when removing an IdP.
- For enterprise IdP offboarding, manage the user in the IdP and ensure the change syncs to Twingate.

## Related Docs
- Entra ID configuration (https://www.twingate.com/docs/entra-id-configuration)
- Google Workspace configuration (https://www.twingate.com/docs/google-workspace-configuration)
- Okta configuration (https://www.twingate.com/docs/okta-configuration)
- OneLogin configuration (https://www.twingate.com/docs/onelogin-configuration)
- JumpCloud configuration (https://www.twingate.com/docs/jumpcloud-configuration)
- Keycloak configuration (https://www.twingate.com/docs/keycloak-configuration)
- Offboarding Users (https://www.twingate.com/docs/offboarding-users#scenario-2-offboarding-users-with-enterprise-identity-providers)
- Two-Factor Authentication (https://www.twingate.com/docs/two-factor-authentication)
- Pricing (https://www.twingate.com/pricing)