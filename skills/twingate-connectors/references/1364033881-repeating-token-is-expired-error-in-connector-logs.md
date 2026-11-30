---
source: https://help.twingate.com/articles/1364033881-repeating-token-is-expired-error-in-connector-logs
type: help
fetched: 2026-11-29
source_version: f91c21a62e9c83248d1e70494400552983453e31b8e7540e06940ee2b1419837
trust: official
---

# Repeating 'Token is expired' Error in Connector Logs

## Summary
The Twingate Connector may log a 403 "Token is expired." error from the Access Manager service. This is expected behavior: the connector automatically requests a new token when the current one expires, so no manual action is needed.

## Key Information
- Applies to: Twingate Connector.
- The error appears in connector logs as a PubNub-related response (`parsing response for transaction type #4 returned error 36`) with `{"error":true,"status":403,"service":"Access Manager","message":"Token is expired."}`.
- Also logged: `pbcc_parse_subscribe_v2_response ... AccessDenied: response from server`.
- Cause: a token used by the connector expires naturally; the connector then regenerates it automatically.
- This does not indicate a failure.
- With detailed logging disabled, this may be one of the few messages visible, which can make it look like a problem.

## Prerequisites
None. No action is required.

## Step-by-Step
1. Confirm the log message matches the "Token is expired." 403 from "Access Manager".
2. Take no action; the connector obtains a new token on its own.

## Configuration Values
None specified in the source.

## Gotchas
- Don't treat this message as an outage indicator on its own. Judge connector health by other signals (for example, whether the connector shows as online and resources remain reachable).
- The message may recur repeatedly; repetition is part of normal token renewal.
- The source does not describe a threshold at which repetition becomes a real problem. If connectivity issues occur alongside these logs, investigate those separately.

## Related Docs
No related pages or URLs are listed in the source material.