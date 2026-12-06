---
source: https://www.twingate.com/docs/subscription-management
type: docs
fetched: 2026-12-06
source_version: 594f50d81cfc1fd9d0b72092bde03d3b6b3bbeb307be40035548368e4b124bed
trust: official
---

# Subscription Management

## Summary
Explains how Twingate licensing and billing work, and how to change, downgrade, or check a subscription in the Admin Console. Billing is monthly or annual depending on the purchased plan. Enterprise and invoice customers may have different arrangements.

## Key Information
- **Who can manage billing:** Admin users and users with the dedicated **Billing** role. The Billing role grants access to the Billing page only.
- **License count** = total Users + Service Accounts. This includes:
  - Users synced from an IdP
  - Users added manually by email
  - Admin users
  - Pending and Disabled users
  - Service Accounts, regardless of how many Service Keys they have or whether the keys are active
- **Monthly customers:** billed at each renewal based on the total count on the last day of the previous billing cycle. Example: 100 users plus 40 users and 10 Service Accounts added = 150 licenses billed on the next billing date.
- **Annual customers:**
  - Renewal is billed on the count at the end of the previous cycle.
  - Mid-cycle additions incur a prorated charge at the start of each calendar month.
  - Reductions apply at the start of the next billing cycle. Example: removing 50 of 100 users mid-term means 50 licenses are charged at the next renewal.
- **Invoice customers:** contact your account manager.
- **Charge timing:** the billing platform runs transactions at midnight UTC, so charges may appear at month end depending on your timezone.
- **Invoices:** sent to the email in your billing address. Past invoices can be downloaded as PDFs.

## Prerequisites
- Admin or Billing role in the Twingate Admin Console.
- Starter, Business, or Teams plan for self-service plan changes.

## Step-by-Step

**Change plan or billing frequency, or downgrade (Starter/Business/Teams):**
1. Sign into the Admin Console.
2. Go to **Settings** > **Manage Plan**.
3. Click your subscription, then **Edit Subscription**.
4. Choose the plan, then click **Update Subscription**.

**Verify or cancel a scheduled downgrade:**
1. Go to **Settings** > **Manage Plan** > your subscription.
2. Click **View scheduled changes**. You can cancel the downgrade here.

**Change invoice email:** Settings > Manage Plan > Billing & Shipping Addresses, then update the email.

**Download past invoices:** Settings > Manage Plan > Billing History.

## Configuration Values
None (no env vars, CLI flags, or API parameters). Contacts: billing@twingate.com for billing questions, sales@twingate.com for Enterprise plan changes.

## Gotchas
- Downgrades, including Annual to Monthly, take effect only on the next billing date.
- Disabled and pending users and all Service Accounts still count toward licenses.
- Enterprise customers must contact sales (email or the **Talk to Sales** link on the Billing page) to change plans.
- Twingate Home promo codes are redeemed in the billing tab under your current plan.

## Related Docs
- Admins (https://www.twingate.com/docs/admins): roles, including Billing
- Users (https://www.twingate.com/docs/users): managing users in IdP and non-IdP environments
- Upgrading to Twingate Home (https://www.twingate.com/docs/upgrade-starter-to-home)
- How to Cancel Your Subscription (https://www.twingate.com/docs/subscription-cancellation)