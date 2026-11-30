---
source: https://help.twingate.com/articles/9784439823-windows-checking-the-client-service
type: help
fetched: 2026-11-29
source_version: 9773c85404bcd0e13cf0deaeed3773ffb4fa15d57903c032dc81bea61a17668a
trust: official
---

# [Windows] Checking the Client Service

## Summary
The Windows Twingate Client depends on a local Windows service, which also enables Start Before Logon (SBL). The service must be enabled and running for the Client to work. This page explains how to verify its status and what to do if it is missing.

## Key Information
- Service name: `Twingate Service`
- Required state: **Running**
- The service exists because the Windows Client supports Start Before Logon (https://twingate.com/docs/windows-sbl/).
- If the service cannot be found in the list, reinstall the Twingate Client.
- Additional troubleshooting sources: Windows Event Viewer and the Twingate Client logs (https://help.twingate.com/hc/en-us/articles/4417960077073-Twingate-Client-Logs/).

## Prerequisites
- Windows machine with the Twingate Client installed
- Access to open the Services console (`services.msc`)

## Step-by-Step
1. Open a CMD window and run `services.msc` (or open the Services list another way).
2. Scroll the list to find **Twingate Service**.
3. Check that its status is **Running**. If it is not, start the service.
4. If the service does not appear, reinstall the Twingate Client.
5. After reinstalling, if problems persist, review Event Viewer and the Twingate Client logs.

## Configuration Values
- Command: `services.msc` (opens the Windows Services console)
- Service: `Twingate Service`, expected status `Running`

## Gotchas
- A stopped or disabled service will cause the Client to malfunction, including SBL functionality.
- A missing service entry indicates a broken or incomplete installation, so starting it is not an option; reinstall instead.
- Page was last updated about 8 months before the scrape, so verify against current docs if behavior differs.

## Related Docs
- Start Before Logon (https://twingate.com/docs/windows-sbl/)
- Twingate Client Logs (https://help.twingate.com/hc/en-us/articles/4417960077073-Twingate-Client-Logs/)
- Troubleshooting guide (https://help.twingate.com/hc/en-us/articles/9370365449757)