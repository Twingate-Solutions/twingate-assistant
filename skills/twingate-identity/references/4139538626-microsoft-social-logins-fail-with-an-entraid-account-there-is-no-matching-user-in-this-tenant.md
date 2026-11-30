---
source: https://help.twingate.com/articles/4139538626-microsoft-social-logins-fail-with-an-entraid-account-there-is-no-matching-user-in-this-tenant
type: help
fetched: 2026-11-29
source_version: 577f2b5528c27d14c0b78ae644f0b6464f132719fc6802441941c53e5075e099
trust: official
---

# Microsoft social logins fail with an Entra ID account: "There is no matching user in this tenant"

## Summary
Microsoft social login to Twingate fails with "There is no matching user in this tenant" when the Entra ID account has no `Mail` attribute populated. Entra ID allows accounts with only a UPN (user@domain.tld) and no email. Twingate requires an email for all social logins, including Microsoft. The fix is to populate the `Mail` attribute in Entra ID.

## Key Information
- Applies to: Twingate Identity Provider - Microsoft (social) using an Entra ID account.
- Entra ID accounts, such as admin or service accounts, may have a UPN that looks like an email address without having an email inbox or a populated `Mail` attribute.
- Email is required for all social logins, but not when logging in through the tenant's configured Entra ID IdP. This difference is why the failure can seem unexpected.
- Symptom: the error "There is no matching user in this tenant" appears when signing in via Microsoft social login with an Entra ID account.

## Prerequisites
- Admin access to Entra ID to edit user attributes.
- The user has been invited to the Twingate network.

## Step-by-Step (Resolution)
1. Confirm the user was invited to the Twingate network (admin check).
2. Confirm the user is signing in to the correct Twingate network (`https://<network>.twingate.com`).
3. Confirm the login email matches the email registered with Twingate.
4. In Entra ID, check the user's `Mail` attribute. If empty, set it to the same email address used for the Twingate invitation.
5. Retry the Microsoft social login.

## Configuration Values
- Entra ID attribute: `Mail` (must be populated and match the invited Twingate email).

## Gotchas
- A UPN in email format does not mean the `Mail` attribute is set. The user may appear to have an email when the attribute is empty.
- Logging in through the configured Entra ID IdP works without an email, so the same account may succeed there and fail via social login.
- The invited Twingate email must match the `Mail` attribute value.

## Related Docs
- No related links were provided in the source.