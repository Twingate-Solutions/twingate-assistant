---
source: https://help.twingate.com/articles/4104282255-connector-offline-status-flapping-offline-online-or-goes-offline-some-time-after-restart
type: help
fetched: 2026-11-29
source_version: 745e0c49092e782e931b0f36613c663a7d85a47218e9286c911642a8aee53c6b
trust: official
---

# Connector Offline—Status flapping offline/online or goes offline some time after restart

## Summary
The Twingate Connector tolerates only about 5 seconds of clock drift from the Twingate Controller. If the host clock drifts past that, token verification fails and the Connector flaps offline/online or goes offline days after a restart or container deployment. The fix is to correct clock synchronization on the host.

## Key Information
- Applies to: Twingate Connector.
- Symptoms:
  - Email alerts for the Connector flapping offline/online.
  - Connector becomes unavailable or intermittent several days after a system restart or container deployment.
- Non-debug log errors:
  - `controller_t::operator(): failed to get an access token: Invalid token`
  - `controller_t::operator(): failed to get SD: Invalid token, err code 1`
- Debug logs show `token verification failed: token expired`, `failed to fetch ANT: Invalid token`, and `scheduling the next attempt in 30 seconds`.
- The system clock may itself flap, so monitor Time Offset over time to see whether it varies.

## Prerequisites
- Access to the Connector Details view in the Admin Console.
- Ability to enable debug-level Connector logs.
- Access to the host (for containers, the container host) to fix clock sync.

## Troubleshooting Steps
1. Open **Connector Details** and check **Time Offset**. If it is 5s or more, go to Resolution.
2. Enable debug-level logs (see Twingate Connector Logs).
3. Find a log line containing `verify_token: {"typ":"DAT"`. Copy the system timestamp from the line (e.g. `Jun 26 21:39:49`) and the `iat` value (e.g. `1656279597`).
4. Convert `iat` from epoch to human-readable time (`1656279597` → June 26 21:39:57).
5. Compare the system timestamp with the `iat` time. A difference greater than 5 seconds confirms clock drift (the example shows 8 seconds).

## Resolution
- Make sure the hardware clock is synced.
- If you only use ntpd, install and run chronyd alongside it.
- For containers, apply the fix on the container host.
- If the host is managed by a cloud provider, engage their support to review host clock drift.

## Configuration Values
- Drift threshold: 5 seconds.
- Docker: use `-t` / `--timestamps` so logs include timestamps.
- Key log field: `iat` (issued-at, epoch seconds).
- Retry interval after failure: 30 seconds.

## Gotchas
- Without timestamps in the log output, you can't compare times. In Docker, add `-t` or `--timestamps`.
- Drift can be intermittent, so a single Time Offset reading may look fine.
- Fixing the container itself won't help, because containers use the host clock.

## Related Docs
- Twingate Connector Logs (https://help.twingate.com/hc/en-us/articles/4901034540189)
- Connector metadata (https://www.twingate.com/changelog/connector-metadata/)