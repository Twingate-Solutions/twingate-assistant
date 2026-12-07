---
source: https://help.twingate.com/articles/7737674798-twingate-client-resources-stop-responding-while-the-client-shows-connected
type: help
fetched: 2026-12-06
source_version: e26daffa2f14d7a0d85babfa936768e72ed757618179942e3beb60894345922a
trust: official
---

# Page Title
[Twingate Client] Resources Stop Responding While the Client Shows Connected

## Summary
Twingate Resources can stop responding while the Client still shows Connected, with no error displayed. Reconnecting the Client restores access immediately. The cause is under investigation, and Twingate has said it will update the article as it learns more.

## Key Information
- **Applies to:** Client and Connector components. Reported on macOS.
- **Symptoms:**
  - Resources hang, time out, or fail to load. This can affect web apps, git operations, and internal services.
  - The Client shows Connected the whole time.
  - Sites and apps that are not Twingate Resources keep working normally.
  - The problem does not clear on its own. It lasts until the Client is reconnected or the device is restarted.
  - It is intermittent and usually affects individual users, not everyone at once.
- **Diagnostic hint:** If disconnecting and reconnecting the Client fixes it, this issue is the most likely cause.
- **Cause:** Unknown and under investigation. In reported cases, the affected connections pass through a Twingate Relay.

## Prerequisites
None stated.

## Step-by-Step (Workaround)
1. Disconnect the Twingate Client.
2. Connect it again. A full quit of the application is not required.
3. Access to Resources is restored once the Client reconnects.

If the issue is frequent or affects many users:
1. Collect a Client log upload.
2. Note the approximate time the issue started.
3. Contact Twingate Support with both.

## Configuration Values
None. The page lists no env vars, CLI flags, or API parameters.

## Gotchas
- The Client UI gives no indication of the failure, so "Connected" does not mean Resources are reachable.
- The issue can recur after a reconnect.
- Non-Resource traffic still works, which can make the problem look like an app or network fault.
- There is no permanent fix yet. The reconnect is only a workaround.

## Related Docs
- Twingate Client logs (https://help.twingate.com/articles/8458642629-twingate-client-logs): how to upload Client logs for Support.