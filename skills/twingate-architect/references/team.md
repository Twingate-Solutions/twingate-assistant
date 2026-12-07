---
source: https://www.twingate.com/docs/team
type: docs
fetched: 2026-12-06
source_version: fee9f907be67a921467722948df7d39db968541305c1d1f1213238c31f27ca1b
trust: official
---

# Page Title
Team (Twingate Docs) – https://www.twingate.com/docs/team

## Summary
Overview page for managing a Twingate network's Users, Groups, and Identity Providers. It explains how these three elements relate to controlling access to Resources. It mainly points to more detailed pages for each topic.

## Key Information
- **Users**: Access to Resources is granted to Users. Users can be added manually or synchronized automatically from an Identity Provider (IdP).
- **Groups**: Group membership determines which Resources a User can access. Every User in a Group is entitled to all Resources assigned to that Group.
- **Identity Providers**: Twingate integrates with several IdPs to handle user authentication. Most integrations also sync users and group membership from the source IdP.
- Access model: Users → Groups → Resources.

## Prerequisites
None stated on this page.

## Step-by-Step
Not applicable. This is a landing page with no procedures.

## Configuration Values
None listed on this page.

## Gotchas
- The page doesn't say which IdP integrations support user and group sync. It says only "most" do, so check the specific IdP guide.
- Because access is granted through Group membership, changes to a Group affect every User in it. Review Resource assignments before editing a Group.
- Manually added Users and IdP-synced Users are both supported. The page doesn't describe how they interact, so consult the Users docs.

## Related Docs
- Users (https://www.twingate.com/docs/users)
- Groups (https://www.twingate.com/docs/groups)
- Identity Providers / configuration guides (https://www.twingate.com/docs/identity-providers)
- Resources (https://www.twingate.com/docs/resources)