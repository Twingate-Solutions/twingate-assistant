---
source: https://help.twingate.com/articles/3992697531-client-connection-fails-with-unknown-network-name
type: help
fetched: 2026-11-29
source_version: 747ab73104348e743c977e8ef09611b458958430c2424faa3a29c85bca7308d7
trust: official
---

# Client connection fails with "Unknown network name"

## Summary
On Windows, the Twingate Client can fail to connect and report "Unknown network name" when antivirus or security software (here Elastic AV) interferes with the TLS session to the Twingate controller. The fix is to allowlist the Twingate service in the AV product, then reboot.

## Key Information
- **Applies to:** Twingate Client, Windows, with antivirus software (example: Elastic AV).
- **Symptom:** the Client fails to connect and shows "Unknown network name".
- **Twingate.Service.log errors:**
  - `failed to get an access token: open_url timeout`
  - `ConnectionManager Auth failed. errorCode: 602, errorMessage: open_url timeout`
- **twingate.log errors:**
  - `ControllerServerValidator ... Failed to validate controller url`
  - `System.Net.WebException: The request was aborted: Could not create SSL/TLS secure channel.`
- **Cause:** antivirus or security software blocks or interferes with the Twingate TLS connection.
- The Windows event logs show no relevant errors.

## Prerequisites
- Windows machine with the Twingate Client installed.
- Admin access to PowerShell and to the AV/security software configuration.

## Step-by-Step
1. Verify the Twingate service is running.
2. Test an HTTPS connection from PowerShell. This uses .NET Framework, as the Twingate Windows Client does:
   `invoke-webrequest -UseBasicParsing -uri "https://<yournetwork>.twingate.com" | Select-Object StatusCode`
3. If the result is `The request was aborted: Could not create SSL/TLS secure channel` rather than a status code, something on the system is preventing the TLS session from completing.
4. Check for security, DNS, or remote access software that conflicts with Twingate (see the Known Incompatibility Overview).
5. Resolution: add the Twingate service to the allowlist in the antivirus solution (e.g. Elastic), disable Defender, and reboot.

## Configuration Values
- Test command: `invoke-webrequest -UseBasicParsing -uri "https://<network>.twingate.com"`
- Log files: `Twingate.Service.log`, `twingate.log`
- Error code: `602` (open_url timeout)

## Gotchas
- The source's example command shows `https://.twingate.com`, with the network name missing. Substitute your own network name.
- The source says to disable Defender along with allowlisting the service, but does not say whether this is permanent or only a diagnostic step. Weigh the security implications before leaving Defender disabled.
- A reboot is required after the AV change.
- Other security, DNS, or remote access software can cause the same failure.

## Related Docs
- Known Incompatibility Overview (https://help.twingate.com/hc/en-us/articles/6783892531997)