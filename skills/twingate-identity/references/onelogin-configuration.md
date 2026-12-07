---
source: https://www.twingate.com/docs/onelogin-configuration
type: docs
fetched: 2026-12-06
source_version: 4e1f614e9a2da7c76a97f54495449a6c51ad0f0dddb89b53078001de6e768fbc
trust: official
---

# OneLogin Configuration

## Summary
Twingate integrates with OneLogin to delegate user authentication (OpenID Connect) and to synchronize users and groups (SCIM). Setup involves creating the Twingate app in the OneLogin Admin Console, then entering its credentials in the Twingate Admin Console. Available on Business and Enterprise plans only.

## Key Information
- Delegated functions: authentication via OIDC; user and group sync via SCIM.
- Supported: Service Provider-initiated (SP-initiated) SSO via OIDC, plus SCIM.
- Only users assigned to the OneLogin Twingate application can use Twingate and access private resources.
- Security policies for Twingate Client users are controlled through the OneLogin Twingate application.
- Activation requires setting up an Authentication Policy with the OneLogin app credentials.

## Prerequisites
- Twingate Business or Enterprise plan.
- OneLogin Unlimited Plan for SCIM user sync (see OneLogin's documentation: https://onelogin.service-now.com/kb_view_customer.do?sysparm_article=KB0010298).
- Admin access to both the OneLogin Admin Console and Twingate Admin Console.

## Step-by-Step
**In OneLogin**
1. Go to **Applications** > **Add App** (top right).
2. Search for "Twingate" and select the app.
3. Recommended: disable the **Visible in portal** toggle (users can only authenticate from the Twingate Client). Click **Save**.
4. Assign access to the app via OneLogin roles.

**In Twingate Admin Console**
1. Start the OneLogin integration activation.
2. Enter the OneLogin Subdomain, Client ID, and Client Secret.
3. Sign in with OneLogin when prompted to validate credentials.
4. Complete the wizard.

**Then:** configure SCIM for user and group sync.

## Configuration Values
- **OneLogin Subdomain**: found in the OneLogin Admin Dashboard URL, or under **Settings > Branding** in the **Brand** section.
- **Client ID / Client Secret**: copy from the **SSO** tab of the Twingate app in OneLogin.
- **SCIM Base URL** (workaround only): `https://twingate.com` in the app's **Configuration** tab.

## Gotchas
- Saving the app may fail with "SCIM Base URL cannot be blank" (known OneLogin UI issue). Fix: open the **Configuration** tab, enter `https://twingate.com`, and click **Save**. Real SCIM setup comes later.
- Access is granted via roles. All users are in the "Default" role, which is handy for quick testing. Better to create a dedicated role (e.g. "Admins") that you belong to and assign it to the app. Otherwise, removing the Default role later could lock you out of Twingate.
- Users cannot start sessions from the OneLogin portal. Authentication must start from the Twingate Client.

## Related Docs
- Configure SCIM for user & group sync (https://www.twingate.com/docs/onelogin-configuration-scim)
- Twingate pricing page (https://www.twingate.com/pricing)