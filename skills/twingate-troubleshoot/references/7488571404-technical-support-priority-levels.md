---
source: https://help.twingate.com/articles/7488571404-technical-support-priority-levels
type: help
fetched: 2026-12-14
source_version: 894b60cba7ba31b164f606e609c20a8f693b907da797542e148753803f8130ee
trust: official
---

# Technical Support Priority Levels

## Summary
Defines the four priority levels (P1-P4) that Twingate Technical Support uses to classify issues. Customers should pick the level that matches the impact of their issue when opening a support request.

## Key Information
- Priority levels, from most to least severe:
  - **P1 (Urgent):** Core or mission-critical services are critically affected (not responding to requests or serving content) for a large number of users, with no workaround. Example: most users cannot authenticate to sign in and access Resources.
  - **P2 (High):** Services are responding and functional, but performance is degraded and/or an incident potentially has severe impact on multiple users. Example: a Connector or Remote Network has an issue, and multiple users cannot access Resources as a result.
  - **P3 (Normal):** Non-critical issue with no significant impact on Service performance, though the experience of specific users may be affected. Example: some users have an issue with the Twingate Client or with accessing a Resource.
  - **P4 (Low):** Non-impacting; informational.
- Twingate asks that the priority be aligned accurately to the reported issue.

## Prerequisites
- An issue to report to Technical Support (see the "Engaging Technical Support" article).

## Step-by-Step
1. Assess how many users are affected and whether a workaround exists.
2. Match the issue to the closest level, P1 to P4, using the definitions above.
3. Reference that priority level when engaging Technical Support.

## Configuration Values
None. This is a classification reference with no env vars, CLI flags, or API parameters.

## Gotchas
- P1 requires both broad impact (a large number of users) and no workaround. A degraded but functioning service is P2 at most.
- Issues limited to specific users (for example, a Client problem) are P3, not P2.
- Over- or under-stating priority works against accurate triage; the page asks for proper alignment.
- The page was last updated 8 months before the scrape, so verify the current definitions on the source page.

## Related Docs
- Engaging Technical Support (https://help.twingate.com/hc/en-us/articles/5696151174045)