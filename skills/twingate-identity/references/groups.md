---
source: https://www.twingate.com/docs/groups
type: docs
fetched: 2026-12-06
source_version: f9619fac10e6f4682a12a95d3acbf7412dd22b35b26c2bbfb7fe68c7d2c31fe9
trust: official
---

# Groups

## Summary
Groups are how Twingate authorizes users to access Resources. A group is a set of Users plus a set of Resources those users may access. Groups can be built-in, custom (manual or API-managed), or synced from an IdP.

## Key Information
- Users can belong to multiple Groups.
- To access a Resource, a user must:
  - Be a member of a Group that includes the Resource.
  - Successfully authenticate against the Resource's Security Policy (can require IdP re-authentication or additional controls such as [2FA](https://www.twingate.com/docs/two-factor-authentication-security-policies)).
- Per-Resource access within a Group can optionally be limited by:
  - **Expiration time** ([ephemeral access](https://www.twingate.com/docs/ephemeral-access-to-resources)): the Group's access is completely revoked.
  - **Usage-based auto-lock** ([docs](https://www.twingate.com/docs/usage-based-auto-lock)): the Group's access is temporarily locked until an admin unlocks it.
- **Group types:**
  - **Everyone** (built-in): automatically includes all users. Suited to company-wide Resources (e.g., a metrics dashboard) or shared infrastructure like [domain controllers](https://www.twingate.com/docs/using-active-directory-with-twingate).
  - **Custom**: created and managed manually in the Admin Console, and not modified by automated processes. They can also be managed through the [Admin API](https://www.twingate.com/docs/api-overview).
  - **Synced**: automatically synchronized from your [configured IdP](https://www.twingate.com/docs/identity-providers). Resources and access policies can be set on them in Twingate, but membership is controlled in the IdP and reflected in Twingate.

## Prerequisites
- For synced groups: a configured IdP integration.
- For custom groups: Admin Console access (or Admin API access).

## IdP Sync Differences
- **Entra ID** ([config](https://www.twingate.com/docs/entra-id-configuration)), **Okta** ([SCIM config](https://www.twingate.com/docs/okta-scim-configuration)), and **OneLogin** ([SCIM config](https://www.twingate.com/docs/onelogin-configuration-scim)): support scoping which users and groups sync via SCIM.
- **Google Workspace** ([config](https://www.twingate.com/docs/google-workspace-configuration)): no native granular sync scoping. Use [Selective Sync](https://www.twingate.com/docs/google-workspace-configuration#selective-sync) to limit which users, groups, and OUs are synchronized.

## Configuration Values
None specified on this page.

## Gotchas
- Anything assigned to **Everyone** is authorized for all users, so avoid assigning sensitive Resources to it.
- Synced group membership can't be managed in Twingate. Change it in the IdP.
- Expiration revokes access fully; auto-lock only suspends it until an admin unlocks it.
- Group membership alone is not enough. The Security Policy must also be satisfied.

## Related Docs
- [Users](https://www.twingate.com/docs/users)
- [Resources](https://www.twingate.com/docs/resources)
- [Ephemeral access](https://www.twingate.com/docs/ephemeral-access-to-resources)
- [Usage-based auto-lock](https://www.twingate.com/docs/usage-based-auto-lock)
- [Admin API overview](https://www.twingate.com/docs/api-overview)
- [Identity providers](https://www.twingate.com/docs/identity-providers)