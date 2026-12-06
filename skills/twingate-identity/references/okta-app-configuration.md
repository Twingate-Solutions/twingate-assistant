---
source: https://www.twingate.com/docs/okta-app-configuration
type: docs
fetched: 2026-12-06
source_version: da6f1b17259f1d7e5b35fd04b3fa5ef3504451a0279e46130f9ce73300ea449c
trust: official
---

# Twingate Okta Application Configuration

## Summary
This page explains how to add and activate the Twingate application from the Okta App Catalog, then finish the Okta integration in the Twingate Admin Console. It covers the subdomain format, user/group assignment, and where to find the Okta Domain, Client ID, and Client Secret.

## Key Information
- The Twingate app is added from Okta's **Browse App Catalog**.
- Users can only authenticate via Okta when starting a session from the Twingate Client on their device, so hiding the app in the Okta dashboard is recommended.
- At least the admin performing the setup must be assigned to the app so they can authenticate via Okta to complete the integration.
- Twingate prompts you to sign in with Okta during the wizard to verify the credentials.

## Prerequisites
- Okta admin access
- Twingate Admin Console access
- Your Twingate subdomain and service shard (visible in the Admin Console URL)

## Step-by-Step

**Activate the Okta app**
1. In Okta, go to **Applications** > **Browse App Catalog**.
2. Search for **Twingate** and select it.
3. Click **Add**.
4. Enter your Twingate subdomain in the **Subdomain** field.
5. Check both **Application Visibility** boxes to hide the app from users' Okta dashboards (recommended).
6. Assign the app to users or groups, including yourself.

**Complete the integration in Twingate**
1. In the Twingate Admin Console, start the Okta integration activation.
2. Enter the **Okta Domain**, **Client ID**, and **Client Secret** (see below).
3. Sign in with Okta when prompted to validate the credentials.
4. Follow the wizard to finish.

## Configuration Values
| Field | Where to find it |
|---|---|
| Subdomain (Okta app) | Admin Console URL, including the shard (e.g., `autoco.us2`) |
| Okta Domain | Global header in the upper-right corner of the Okta dashboard |
| Client ID | **Sign On** tab of the Twingate app in Okta |
| Client Secret | **Sign On** tab of the Twingate app in Okta |

## Gotchas
- The subdomain must include the service shard. Use `autoco.us2`, not `autoco`.
- With multiple Twingate admins, create a dedicated Okta group (e.g., "Admins") and assign the app to it. If you rely on a different group that includes you and later remove it from the app, you lose access and cannot sign in to Twingate.
- If you are not assigned to the Okta app, you cannot complete the Okta sign-in verification.

## Related Docs
- Okta configuration overview (https://www.twingate.com/docs/okta-configuration)
- Okta guide on finding your domain (https://developer.okta.com/docs/guides/find-your-domain/findorg/)