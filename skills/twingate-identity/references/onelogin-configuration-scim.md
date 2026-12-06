---
source: https://www.twingate.com/docs/onelogin-configuration-scim
type: docs
fetched: 2026-12-06
source_version: ab598bc1b5055c8ca1b22faa70d416fed840a44465b063e704275c08bacc2c3f
trust: official
---

# Configure SCIM User & Group Sync (OneLogin)

## Summary
Explains how to sync users and groups from OneLogin to Twingate via SCIM. It covers entering the SCIM endpoint and token in the OneLogin Twingate app, verifying the username mapping, enabling provisioning, and mapping OneLogin Roles to SCIM Groups.

## Key Information
- Supported SCIM features:
  - Create users in Twingate from OneLogin
  - Update user attributes
  - Deactivate users deactivated in OneLogin or removed from the OneLogin Twingate app
  - Provision groups and group membership
- Twingate uses the **SCIM Username** field to uniquely identify synced users.
- Any user attribute can be mapped to "SCIM Group", but the **Role** attribute is recommended (OneLogin's default for group-based assignment).
- Available on Twingate **Business** and **Enterprise** plans only.

## Prerequisites
- The OneLogin Twingate application set up from OneLogin's app catalog (see the OneLogin configuration page, https://www.twingate.com/docs/onelogin-configuration).
- Twingate Business or Enterprise plan.
- Access to the Twingate Admin Console (for SCIM Endpoint and Token).

## Step-by-Step

### User sync
1. Copy the **SCIM Endpoint** and **SCIM Token** from the Twingate Admin Console.
2. In the OneLogin Twingate app, **Configuration** tab: paste them into **SCIM Base URL** and **SCIM Bearer Token**, then click **Enable**.
3. **Parameters** tab: verify the **SCIM Username** mapping. The default maps "Username" to "SCIM Username". If you don't use Username for users, map **Email** instead.
4. **Provisioning** tab: check **Enable provisioning**, set "When users are deleted in OneLogin…" to **Delete**, and click **Save**.
5. **Users** tab: **Apply to all** (top right) > **Reapply Mappings**.

### Group sync
1. **Parameters** tab > **Optional Parameters** > **Groups**: check **Include in User Provisioning** and **Save**. Status should show **Enabled**.
2. **Rules** tab > **Add Rule**: name it (e.g. "Synced groups"). Under Actions choose **Set Groups in Twingate**, For each: **role**, with value that matches: `.*` (all roles), or a specific role or regex. **Save**.
3. **Users** tab > **Apply to all** > **Reapply Mappings**.

## Configuration Values
- SCIM Base URL ← Twingate SCIM Endpoint
- SCIM Bearer Token ← Twingate SCIM Token
- SCIM Username ← Username (default) or Email
- Delete behavior: **Delete**
- Group rule action: **Set Groups in Twingate**, for each `role`, matching `.*`

## Gotchas
- If **Require admin approval** is enabled for create, delete, or update, changes stay in **Pending** state until manually approved in the Users tab. The page suggests unchecking it for all three actions if you want immediate syncing.
- You must **Reapply Mappings** after changing user or group mappings, or they won't sync.
- Using the wrong attribute for SCIM Username can break user identification in Twingate.

## Related Docs
- OneLogin configuration (Twingate application setup): https://www.twingate.com/docs/onelogin-configuration