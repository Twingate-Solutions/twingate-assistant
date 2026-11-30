---
source: https://help.twingate.com/articles/1422554451-connector-offline-too-many-open-files-in-logs
type: help
fetched: 2026-11-29
source_version: ab66443e74d8dc2ac28a54d0b9918cf6efa2ac2b40ed952c290cc0bb531d6b95
trust: official
---

# Page Title
Connector Offline—"too many open files" in logs

## Summary
A Twingate Connector on a Linux host can go offline when it exhausts the default file descriptor limit (`ulimit -n` = 1024). Each client tunnel consumes 8 file descriptors, so the default supports at most about 128 active clients. The fix is to raise the limit or add more Connectors.

## Key Information
- Applies to the Twingate Connector component.
- Default Linux `ulimit` is 1024, and it covers open sockets to Twingate Resources.
- Each Client tunnel uses 8 transports (8 file descriptors).
- 1024 / 8 = 128 active clients maximum on default settings.
- If the number of connected users multiplied by the resources they connect to exceeds the limit, the Connector can go down.

## Prerequisites
- Shell access to the Connector's underlying host to change `ulimit`.
- Ability to deploy additional Connectors, if choosing that option.

## Step-by-Step
1. Confirm the symptoms (below).
2. Option 1, raise the limit on the host: `ulimit -n 2048`. Choose the new value carefully.
3. Option 2, add Connectors so load is balanced. This matters most when all Connectors are hitting the limit from too many active resource connections.

## Configuration Values
- `ulimit -n <value>`: the open file descriptor limit (default 1024; example raised value 2048).
- `nofile`: the ECS ulimit parameter (see Gotchas).

## Symptoms
- The Connector stops sending `/heartbeat` metrics.
- The Connector goes offline and logs `too many open files`, for example:
  `[ERROR] [connector] Failed to submit analytics events: Unexpected error: error sending request for url (https://analytics.twingate.com/v1/track): error trying to connect: dns error: Too many open files (os error 24)`

## Gotchas
- A `ulimit -n` command run in a shell applies only to that session and its child processes. The source does not describe persisting the change, so verify persistence for your init system or container runtime.
- AWS ECS Fargate: you cannot modify `nofile`, because Fargate overrides it. Per AWS docs, the default `nofile` soft limit is 1024 and the hard limit is 65535. On Fargate, scale by adding Connectors instead.
- Don't raise the limit arbitrarily. The source warns to be mindful of the value you choose.

## Related Docs
- AWS ECS API reference, Ulimit (https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_Ulimit.html)