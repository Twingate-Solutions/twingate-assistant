---
source: https://www.twingate.com/docs/admins
type: docs
fetched: 2026-12-06
source_version: e9273d2e69093daaa5b3ec640feed9d78d7f0d96318cf361a0a2f5559cf64744
trust: official
---

# Page Title
Admins (Twingate Docs) — https://www.twingate.com/docs/admins

## Summary
The user who creates a Twingate network is the only admin by default. Additional admins can be assigned one of several roles in the Admin Console, each with different read and write permissions. Admins count toward the license like any other user.

## Key Information
- Roles and permissions:
  - **Admin**: write and read for the entire Admin Console.
  - **Viewer**: no write access. Reads all pages except Internet Security > Secure DNS, Internet Security > Client Configuration, and Settings > Billing.
  - **DevOps**: writes to the Network tab only. Same read restrictions as Viewer.
  - **Internet Security**: writes to the Internet Security tab only. Reads all pages except Settings > Billing.
  - **Helpdesk**: can reset user MFA, verify/unverify devices, verify/unverify serial numbers, and add/delete serial numbers. Same read restrictions as Viewer.
  - **Access Reviewer**: reads and writes the Access Requests page only.
  - **Billing**: reads and writes the Settings > Billing page only.
- Admins with a limited role see a badge next to the Twingate logo. Hovering over it shows the role's permissions.
- If a limited-role admin tries to change a setting their role doesn't permit, the Admin Console blocks the change and shows an error message.

## Prerequisites
- Existing Twingate network with Admin Console access.
- Admin-level permissions to assign roles.

## Step-by-Step: Assign a Role
1. Open the Admin Console and go to the **Users** tab.
2. Click the user's name.
3. Select **Manage Role**.
4. Choose the desired role.

## Accessing the Admin Console
- Sign in at `https://your-subdomain.twingate.com`, replacing `your-subdomain` with your network's subdomain.
- Use the configured email address and the identity provider or supported social identity for your network.

## Configuration Values
- No env vars, CLI flags, or API parameters are given on this page.

## Gotchas
- Admin users consume licenses.
- The **Billing** role is only available on tenants with a self-serve Billing page. It is not offered for tenants billed via invoice, MSP portal tenants, or MSP subtenants.
- Viewer, DevOps, and Helpdesk cannot read Secure DNS, Client Configuration, or Billing pages. Internet Security can read Secure DNS and Client Configuration but not Billing.
- DevOps and Internet Security write access is limited to a single tab each.

## Related Docs
- No related pages are linked in the source material.