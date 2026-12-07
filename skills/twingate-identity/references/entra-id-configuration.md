---
source: https://www.twingate.com/docs/entra-id-configuration
type: docs
fetched: 2026-12-06
source_version: 65ede186eb26aac5dd645fac18b21c674eeedfc6ff739da157c172c4f98d8218
trust: official
---

# Page Title
Entra ID (formerly Azure AD) Configuration

## Summary
Describes how to integrate Entra ID with Twingate for OpenID Connect authentication and SCIM-based user/group sync. Setup has two parts: sign in to Entra ID from the Twingate Admin Console, then configure the Twingate gallery app in Entra ID with provisioning. Available on Business and Enterprise plans only.

## Key Information
- Integration provides OIDC user authentication plus user and group sync via SCIM.
- Entra ID pushes changes to Twingate over SCIM; Twingate does not poll Entra ID.
- Provisioning runs incremental cycles continuously, sending only users and groups changed since the last cycle.
- Admin Console "Last synced" shows the last time Entra ID sent Twingate a change, not the last cycle run. An unchanged directory can show an old timestamp while provisioning works normally.
- The status indicator reflects how Twingate handled the most recent request received. It does not show whether Entra ID is still running cycles.
- Entra ID provisioning logs are the authoritative record, including entries for objects evaluated and found unchanged.
- On-demand provisioning pushes a pending change without waiting for the next cycle.

## Prerequisites
- Twingate Business or Enterprise plan.
- Access to the Azure portal and your Entra ID tenant.
- Access to the Twingate Admin Console.

## Step-by-Step
1. In the Twingate Admin Console, go to **Settings > Identity Provider > Entra ID**.
2. Get the Tenant ID: open the Azure portal (https://portal.azure.com), go to **Entra ID**, and copy **Tenant ID** from the **Tenant information** box.
3. Paste the Tenant ID into Twingate and click **Sign in with Entra ID**. Verify that you can sign in.
4. Follow Microsoft's Twingate gallery app guide (https://learn.microsoft.com/en-us/entra/identity/saas-apps/twingate-provisioning-tutorial) to:
   - Add the Twingate gallery app to your Entra ID instance.
   - Choose which users and groups sync to Twingate.
   - Enable SCIM provisioning.
5. Set **Assignment Required** to **Yes** on the enterprise application (recommended).

## Configuration Values
- **Tenant ID**: from Entra ID > Tenant information.
- **Assignment Required**: defaults to **No**; recommended **Yes**.
- User **Email** property: must be set for Help Center access.

## Gotchas
- With Assignment Required = No, any user in the Entra ID domain can log in to Twingate. A user is created at login that is not managed by Entra ID. Set it to Yes to restrict access to assigned users.
- Don't rely on "Last synced" or the status indicator to confirm provisioning is running. Check the Entra ID provisioning logs instead.
- Entra ID accounts without an email address can't sign in to the Twingate Help Center (https://help.twingate.com), which requires the synced email. Set the "Email" property on the account to sync it and enable access.

## Related Docs
- Twingate pricing page (https://www.twingate.com/pricing)
- Microsoft: Twingate provisioning tutorial (https://learn.microsoft.com/en-us/entra/identity/saas-apps/twingate-provisioning-tutorial)
- Microsoft: provisioning logs (https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-provisioning-logs)
- Microsoft: on-demand provisioning (https://learn.microsoft.com/en-us/entra/identity/app-provisioning/provision-on-demand)