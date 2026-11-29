---
source: https://help.twingate.com/articles/7737674798-twingate-client-resources-stop-responding-while-the-client-shows-connected
type: help
fetched: 2026-11-29
source_version: 571383a07a28c6a68ac111fb3755918c1842984d90c0d05b904beb7776192a9c
trust: official
---

# Page Title
[Twingate Client] Resources Stop Responding While the Client Shows Connected

## Summary
Twingate Resources can stop responding while the Client still shows Connected, with no error displayed. Reconnecting the Client restores access immediately. The cause is under investigation, and Twingate is actively working on it.

## Key Information
- **Applies to:** Twingate Client and Connector; reported on macOS.
- **Symptoms:**
  - Resources hang, time out, or fail to load (web apps, git operations, internal services).
  - The Client shows Connected throughout, with no error.
  - Non-Twingate traffic (sites and apps that aren't Resources) works normally.
  - The issue doesn't clear on its own. It persists until the Client is reconnected or the device is restarted.
  - It is intermittent and usually affects individual users, not everyone at once.
- **Diagnostic hint:** If disconnecting and reconnecting the Client fixes it, this issue is the most likely cause.
- **Cause:** Under investigation. In reported cases, the affected connections pass through a Twingate Relay.

## Prerequisites
None specific. Access to the affected device's Twingate Client is needed for the workaround.

## Step-by-Step (Workaround)
1. Disconnect the Twingate Client.
2. Connect it again. A full quit of the application is not required.
3. Confirm Resource access is restored.

If the problem occurs frequently or affects many users:
1. Collect a Client log upload (see Related Docs).
2. Note the approximate time the issue started.
3. Contact Twingate Support with both.

## Configuration Values
None. No env vars, CLI flags, or API parameters are documented on this page.

## Gotchas
- The Client UI gives no indication of failure, so the Connected status can't be used to verify health.
- The issue can recur after a reconnect.
- Don't confuse it with general network problems: if non-Resource traffic works but Resources don't, suspect this issue.
- The article is still being updated, so the cause and fix may change.

## Related Docs
- Client log upload (https://help.twingate.com/articles/8458642629-twingate-client-logs)