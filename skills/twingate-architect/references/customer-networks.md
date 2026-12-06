---
source: https://www.twingate.com/docs/customer-networks
type: docs
fetched: 2026-12-06
source_version: a7aab29e6ce40403876a79d2ae830191070c19db48439575cf63d33cef64e14a
trust: official
---

# Customer Networks

## Summary
Customer Networks are the per-customer Twingate networks that an MSP manages from the MSP Portal. This page lists the information collected when creating one, the status and plan details shown in the MSP Portal, and FAQs on URLs, licensing, trials, and deletion.

## Key Information
- **Fields collected for a new Customer Network:**
  - Customer Network Name: visible in the Admin Console and in each user's Client.
  - Customer Network URL
  - Admin: the email of the initial administrator.
  - Business Legal Name
  - Business Address
  - Business URL
  - Point of Contact
- **MSP Portal shows:** name, URL, number of Users and Service Accounts, billing plan, and status.
- **Statuses:**
  - **POC:** within the initial 14-day free trial.
  - **Active:** on an active subscription. All networks move to Active automatically after the trial.
  - **Non-renewing:** scheduled for deletion at the end of the billing cycle.
- **Licensing:** usage = Users + Service Accounts, minus admins.

## Prerequisites
- An MSP Portal with access to the Customer Networks tab.
- A unique Twingate URL (subdomain) for each new network.

## Step-by-Step

**Cancel a trial:**
1. Click the ellipses at the end of the network's row.
2. Click "Delete Network".
3. The network is deleted immediately and you are not charged for its users.

**Delete a paid/active network:**
1. Click the ellipses at the end of the network's row.
2. Click "Delete Network".
3. You and your end customers keep access until the end of the billing cycle. The network is then deleted and billing for its users stops.

## Configuration Values
- No env vars, CLI flags, or API parameters are listed on this page.
- Naming recommendation: `yourcompanymsp` for the MSP Portal and `yourcompany` for the Customer Network.

## Gotchas
- Twingate URLs must be unique across MSP Portals, Customer Networks, and standalone Networks. You cannot reuse the MSP Portal's URL for your own company's Customer Network.
- A Customer Network cannot be converted to a standalone Twingate Network because it is inherently linked to the MSP Portal.
- Deleting a trial network is immediate. Deleting a paid network takes effect at the end of the billing cycle.
- Twingate does not give refunds for deleted Customer Networks.
- End users receive no notification of deletion. Only a banner at the bottom of the network's Admin Console indicates a scheduled deletion.
- Deleted Customer Networks do not appear on the Customer Networks tab.

## Related Docs
- MSP Billing page (https://www.twingate.com/docs/msp-billing): covers license usage and edits to license counts.