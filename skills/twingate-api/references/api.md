---
source: https://www.twingate.com/docs/api
type: docs
fetched: 2026-12-20
source_version: faea69a3047182e89ceaeec8027b9d99c2b22a6f8e4f207be0876aa4b2685a75
trust: official
---

# Page Title
Twingate GraphQL API Reference (https://www.twingate.com/docs/api)

## Summary
Schema reference for Twingate's GraphQL API, listing queries and mutations with arguments, example requests, and example responses. Every call goes to a per-tenant endpoint and requires an API token in a header. The source was truncated partway through the mutations list, so later mutations are not covered here.

## Key Information
- **Endpoint:** `https://<network name>.twingate.com/api/graphql/`
- **Auth header:** `X-API-KEY: <YOUR_TOKEN_HERE>` (token from the admin console, required on all calls).
- **Queries (single):** accessRequest, certificateAuthority, connector, device, devicePosture, dnsFilteringProfile, gateway, group, remoteNetwork (by id or name), resource, securityPolicy (by id or name), serviceAccount, serviceAccountKey (by id or name), user.
- **Queries (lists):** accessRequests, certificateAuthorities, connectors, devices, dnsFilteringProfiles, gateways, groups, remoteNetworks, resources, securityPolicies, serialNumbers, serviceAccounts, users. Also eventsSyncOidcProviderUrl.
- **Pagination:** list queries take `before`, `after`, `first`, `last` and usually a `filter`. They return `pageInfo`, `edges`, and `totalCount`. certificateAuthorities and gateways take no filter.
- **Mutations seen:**
  - Access requests: accessRequestApprove, accessRequestReject.
  - Connectors: connectorCreate, connectorUpdate, connectorDelete, connectorGenerateTokens.
  - Devices: deviceArchive, deviceUnarchive, deviceBlock, deviceUnblock, deviceUpdate (`isTrusted`).
  - DNS filtering profiles: dnsFilteringProfileCreate, dnsFilteringProfileUpdate, dnsFilteringProfileDelete.
  - Gateways: gatewayCreate, gatewayUpdate, gatewayDelete.
  - Groups: groupCreate, groupUpdate, groupDelete.
  - Resources: resourceCreate, resourceUpdate, resourceDelete, kubernetesResourceCreate, kubernetesResourceUpdate, resourceAccessAdd, resourceAccessRemove, resourceAccessSet.
  - Remote networks: remoteNetworkCreate, remoteNetworkUpdate, remoteNetworkDelete.
  - Other: securityPolicyUpdate, serialNumbersCreate, serialNumbersDelete, serviceAccountCreate, serviceAccountDelete, serviceAccountKeyCreate (truncated after this).
- **Mutation responses** return `ok`, `error`, and usually `entity`. Delete mutations return only `ok` and `error`.

## Prerequisites
- A Twingate network name for the endpoint URL.
- An API token generated in the admin console.

## Step-by-Step
1. POST a GraphQL query or mutation to the endpoint with the `X-API-KEY` header.
2. Pass variables as JSON (IDs are opaque base64-like strings).
3. For lists, page with `first`/`after`, using `pageInfo` cursors.
4. For mutations, check `ok` and `error` in the response.

## Configuration Values
- `X-API-KEY` header.
- `resourceCreate`: `address`, `name`, `remoteNetworkId` required. Optional: `groupIds`, `protocols`, `securityPolicyId`, `routingMode`, `approvalMode` (default MANUAL), `isVisible`, `isBrowserShortcutEnabled`, `tags`, `alias`.
- `remoteNetworkCreate`: `name` required. Defaults are `location=OTHER`, `networkType=REGULAR`, `isActive=true`.
- `gatewayCreate`: `address`, `remoteNetworkId`, `x509CAId` required. `sshCAId` optional.
- `connectorCreate`: `remoteNetworkId` required. `hasStatusNotificationsEnabled` defaults to true.
- `serviceAccountKeyCreate`: `expirationTime` is an integer from 0 to 365 days.

## Gotchas
- **Update semantics for `resourceUpdate`:**
  - Unspecified `securityPolicyId`, `tags`, or `alias` leaves the existing value unchanged.
  - An explicit null resets the policy to the default, removes the tags, or clears the alias.
- **`resourceAccessAdd`:** reconfigures an existing access edge rather than failing.
- **`resourceAccessSet`:** removes all existing access first.
- **`groupUpdate`:** `userIds` and `resourceIds` replace the full set. Use `added*` and `removed*` for incremental changes.
- **`securityPolicyUpdate`:** groups omitted from `groupIds` revert to the default resource policy.
- **`gatewayUpdate`:** a null `sshCAId` unassigns the SSH CA.
- **DNS filtering queries:** return None when DNS filtering is not enabled.
- **Truncation:** the source cuts off mid-`serviceAccountKeyCreate`, so remaining mutations are undocumented here.

## Related Docs
- Getting started with the API guide (https://twingate.com/docs/getting-started-with-the-api)
- Twingate Support (https://www.twingate.com/support)
- Terms of Service (https://www.twingate.com/terms)