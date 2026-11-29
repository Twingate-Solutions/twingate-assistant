---
source: https://help.twingate.com/articles/2020664128-windows-client-system-service-is-not-running
type: help
fetched: 2026-11-29
source_version: e58ba86f845a099e89211852101dac1db12983744091432a4943584df89a3d8e
trust: official
---

# Page Title
[Windows Client] System Service Is Not Running

## Summary
The Twingate Windows Client depends on the Twingate Windows Service. If that service is stopped, the client cannot connect and shows a "Twingate Could Not Connect" error. The fix is to start the service and set it to automatic startup via `services.msc`.

## Key Information
- Applies to: Twingate Client, Windows platform.
- Symptoms:
  - The client does not connect.
  - A popup reads: "Twingate Could Not Connect. The Twingate system service is not running. To connect, restart the Twingate system service or contact your admin."
- Root cause: the Twingate Windows Service is not started or running.

## Prerequisites
- Access to the Windows machine, with rights to start services and change their properties (typically local admin).

## Step-by-Step

**Troubleshooting**
1. Press Windows Key + R, type `services.msc`, press Enter.
2. Scroll to **Twingate Service**.
3. If the status is blank or not running, go to Resolution.
4. If the service is running and set to Automatic:
   - Restart the service and confirm it starts.
   - Restart the Twingate Client application.
   - Try connecting again.
5. If the service fails to start:
   - Check that the Twingate TAP network adapter is present and not disabled.
   - Collect detailed logs (https://help.twingate.com/hc/en-us/articles/4417960077073) and open a ticket with Twingate Support.

**Resolution**
1. Press Windows Key + R, type `services.msc`, press Enter.
2. Scroll to **Twingate Service rc**.
3. Right-click it and choose **Start**.
4. Right-click it, choose **Properties**, and set **Startup Type** to **Automatic**.

## Configuration Values
- Windows service name shown in the list: `Twingate Service` (the resolution steps refer to `Twingate Service rc`)
- Startup Type: `Automatic`
- Tool: `services.msc`

## Gotchas
- The page names the service both "Twingate Service" and "Twingate Service rc"; look for either in the list.
- A service set to Automatic can still be stopped, so restart it and then restart the client app.
- If the service won't start, a missing or disabled Twingate TAP adapter is a likely cause.

## Related Docs
- Collect detailed logs (https://help.twingate.com/hc/en-us/articles/4417960077073)