---
source: https://help.twingate.com/articles/3391673762-reset-totp-two-factor-authentication-2fa
type: help
fetched: 2026-11-29
source_version: 5d682c18420b50c785e9640c56206708bd86e2288725ae97cc3044ce369e1b8c
trust: official
---

# Reset TOTP/Two-Factor Authentication (2FA)

## Summary
A Twingate Admin can reset 2FA for a user who has lost access to their authenticator app. After the reset, the user is prompted to configure 2FA again the next time they access a 2FA-protected resource. Without a reset, the user cannot reach those resources.

## Key Information
- Applies to the Twingate component: Two-Factor Authentication (2FA).
- The reset is done in the Admin Console, per user.
- Once reset, the user re-enrolls 2FA when they next try to access a 2FA-protected resource.
- The page was last updated 8 months before the scrape.

## Prerequisites
- Permissions: Twingate Admin.
- Access to the Twingate Admin Console in a browser (the tenant URL is `https://<tenant>.twingate.com`).

## Step-by-Step
1. Open the Twingate Admin Console in a browser.
2. Go to **Team** > **Users**.
3. Find the affected user and click their username.
4. On the left side of the user account, find the reset option. Hover the cursor over it for the Reset icon to appear.
5. Click it, review the confirmation prompt, and click **Reset**.
6. Tell the user they must set up 2FA again. They will be prompted to configure it when they next access a 2FA-protected resource.

## Configuration Values
None. This is a UI-only procedure, with no env vars, CLI flags, or API parameters in the source.

## Gotchas
- The Reset icon only appears when you hover over the option, so it's easy to miss.
- The reset doesn't notify the user, so tell them yourself.
- The user must re-enroll an authenticator app, and they can't reach 2FA-protected resources until they do.

## Related Docs
- Two Factor Authentication (https://www.twingate.com/docs/two-factor-authentication-security-policies): user-side configuration details for 2FA.