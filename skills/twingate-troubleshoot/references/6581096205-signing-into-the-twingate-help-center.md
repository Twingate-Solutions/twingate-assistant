---
source: https://help.twingate.com/articles/6581096205-signing-into-the-twingate-help-center
type: help
fetched: 2026-12-14
source_version: efc02ddba9b89cb5e9556abf9ce239b952f8f5a9bfd0954433f992d68f346990
trust: official
---

# Page Title
Accessing the Twingate Customer Portal (source article: "Signing into the Twingate Help Center")

## Summary
Twingate admins with Technical Support Entitlement can sign into the Twingate Customer Portal through SSO from the Twingate admin console to create or view support requests. The first login (or a login after an email change) requires a one-time email verification.

## Key Information
- Authentication to the Customer Portal is via SSO from the Twingate admin console.
- Access to the portal to open a request does not guarantee email technical support. Email support is only provided to accounts with Technical Support Entitlement.
- If the admin console Help menu shows **Community** instead of **Support**, the account lacks Technical Support Entitlement. The user is directed to the Reddit community support page.
- Email verification is needed once, and again if your email address changes.
- After verification, clicking **Support** in the admin console logs you in directly.

## Prerequisites
- Twingate Admin role.
- Technical Support Entitlement (see Twingate's Technical Support Entitlement article: https://help.twingate.com/hc/en-us/articles/22661857661341).
- Access to the inbox of your Twingate account email.

## Step-by-Step
1. In the Twingate admin console, click **Help**, then **Support**.
2. If prompted to verify your email address, click **Send Email**.
3. Open the email from Twingate and click **Verify email**.
4. The browser confirms successful verification. Click **Go to Twingate Help Center**.
5. You land in the Twingate Help Center. From now on, **Support** in the admin console signs you directly into the Customer Portal.

## Configuration Values
None (no env vars, CLI flags, or API parameters).

## Gotchas
- **Community** in place of **Support** means no entitlement; you won't reach the Customer Portal via this path.
- Being able to log in or create a request doesn't mean you're eligible for email support.
- Changing your email address triggers re-verification.
- Verification is only prompted on the first login attempt; if no prompt appears, you were likely already verified.

## Related Docs
- Technical Support Entitlement: https://help.twingate.com/hc/en-us/articles/22661857661341