---
source: https://www.twingate.com/docs/two-factor-authentication
type: docs
fetched: 2026-12-27
source_version: f268166d2675627968f3ec4c43a74868abd495fd10a812c9fc3e9887edaae158
trust: official
---

# Native MFA

## Summary
Twingate offers native multi-factor authentication that works independently of your identity provider. MFA can be required at sign-in, on specific Resources, or for Admin Console access, and is configured at the policy level.

## Key Information
- MFA can be enabled in three places:
  - **Sign In Policy**: MFA at every Twingate Client sign-in. Frequency follows the Sign In Policy's authentication frequency.
  - **Resource Policies**: MFA when accessing a Resource protected by that policy. Frequency follows the Resource Policy's authentication frequency. Useful for protecting only sensitive Resources.
  - **Admin Console Security** (under Settings): MFA when admins sign in to the Admin Console.
- Example: a Resource Policy with MFA and a 24-hour authentication frequency prompts users once per day, on first access to a protected Resource.
- Supported methods:
  - **TOTP**: authenticator apps such as Google Authenticator, Authy, 1Password.
  - **Biometrics (WebAuthn)**: Touch ID, Windows Hello.
  - **Security keys (WebAuthn)**: e.g. YubiKey. Only FIDO2/CTAP2 keys are supported.
- Users who set up biometrics or a security key are also prompted to configure TOTP as a backup, so they can authenticate on new devices.

## Prerequisites
- Admin access to configure policies and Settings.
- Admin or Helpdesk role to reset a user's MFA.
- Decide whether MFA is enforced in Twingate or in your IdP (see Gotchas).

## Step-by-Step: Reset a User's MFA
1. Open the user's detail page in the Admin Console (requires Admin or Helpdesk role).
2. Select the authentication method to reset or delete.
3. The user is guided through setup again the next time they're prompted for MFA.

## Configuration Values
No env vars, CLI flags, or API parameters are documented on this page. Relevant settings:
- MFA toggle and authentication frequency on the Sign In Policy
- MFA toggle and authentication frequency on Resource Policies
- Admin Console Security (Settings)

## Gotchas
- **Avoid double MFA**: if your IdP already enforces MFA, enabling Twingate native MFA makes users complete MFA twice. Configure it in only one place.
- WebAuthn support varies by platform and browser; biometrics or security keys may not work in some environments.
- Non-FIDO2/CTAP2 security keys are not supported.
- TOTP setup is required even when users choose biometrics or security keys.

## Related Docs
- Security Policies (https://www.twingate.com/docs/security-policies)
- WebAuthn browser compatibility overview: webauthn.me/browser-support (https://webauthn.me/browser-support)