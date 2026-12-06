---
source: https://www.twingate.com/docs/okta-configuration
type: docs
fetched: 2026-12-06
source_version: 1dbb2fb77e71d9c02f08a14df2e41f2397f13c58fc2ac30d90a9ae141ef90205
trust: official
---

# Okta Configuration

## Summary
Twingate integrates with Okta to delegate user authentication (OpenID Connect) and to synchronize users and groups (SCIM). Only users assigned to the Okta Twingate application can use Twingate and access private Resources. The integration is limited to Business and Enterprise plans.

## Key Information
- Okta handles two functions through the Okta Twingate application:
  - User authentication via OIDC
  - User and group sync via SCIM
- Supported features: Service Provider-initiated (SP-initiated) SSO via OIDC, and SCIM for user and group sync.
- When activating a Twingate account with Okta, you set up an Authentication Policy using credentials from the Okta Twingate application.
- Okta sign-in policies for Twingate Client users are configured through the Okta Twingate application.
- SCIM sync is configured separately from the OIDC/app setup.

## Prerequisites
- Twingate Business or Enterprise plan.
- Okta admin access (Okta Admin Console) and Twingate Admin Console access.
- Okta Lifecycle Management module, required for direct SCIM user/group sync from Okta to Twingate.

## Step-by-Step
1. Create and configure the Twingate application in the Okta Admin Console. See Twingate Okta Application configuration (https://www.twingate.com/docs/okta-app-configuration).
2. Complete and validate the integration configuration in the Twingate Admin Console.
3. Configure SCIM synchronization for users and groups in Okta. See SCIM synchronization (https://www.twingate.com/docs/okta-scim-configuration).

## Configuration Values
No environment variables, CLI flags, or API parameters are listed on this page. The Okta application credentials (used for the Authentication Policy in Twingate) are covered in the app configuration page.

## Gotchas
- **Without the Lifecycle Management module**, SCIM sync is unavailable. In that case:
  - Define which users have Twingate access within Okta.
  - Users appear in the Twingate Admin Console only after they log into the Twingate Client and authenticate against Okta.
  - Users must then be added to groups manually as needed.
- Users not assigned to the Okta Twingate application cannot use Twingate.
- Only SP-initiated SSO is supported (no IdP-initiated flow).

## Related Docs
- Twingate Okta Application configuration (https://www.twingate.com/docs/okta-app-configuration)
- Okta SCIM synchronization configuration (https://www.twingate.com/docs/okta-scim-configuration)
- Twingate pricing page (https://www.twingate.com/pricing)