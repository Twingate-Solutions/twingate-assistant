---
source: https://help.twingate.com/articles/5428888738-updating-an-existing-user-s-email-address
type: help
fetched: 2026-11-29
source_version: cb61b00219d3cf4e90363df0d67b4b2431fe6d9f6f44b3300b428f61aa710097
trust: official
---

# Updating an Existing User's Email Address

## Summary
Twingate does not support changing the email address of an existing user account. The email is tied directly to the Identity Provider (IdP) that controls access to Twingate, and Twingate support cannot modify it on the back end. The workaround is to create a new user with the new email address and have the person log in with that account.

## Key Information
- The email address of a Twingate user is bound to the Identity Provider used for authentication.
- Users cannot edit their own email on an existing account.
- Twingate support cannot change it on the back end either.
- Recommended solution: add the new email as a new user and have the person log in with it instead of the original account.
- Page was last updated about 8 months before the scrape.

## Prerequisites
- Admin access to the Twingate Admin Console to add users (implied by the workaround, not stated in the source).
- The new email address must be valid in the organization's Identity Provider (implied, since the email is IdP-linked).

## Step-by-Step (Workaround)
1. Add the new email address as a new user in Twingate.
2. Have the person start logging in with the new account instead of the old one.

The source gives no further detail, such as how to migrate group memberships, resource access, or devices, or how to remove the old account.

## Configuration Values
None. The source lists no env vars, CLI flags, or API parameters.

## Gotchas
- An in-place email edit is not possible, so do not expect a support ticket to resolve it.
- The new account is a separate user. The source does not say whether group memberships, resource permissions, or device associations carry over, so verify and reassign access as needed.
- The old account is not addressed in the source. Review whether it should be deactivated or removed.

## Related Docs
No related pages or URLs are listed in the source material.