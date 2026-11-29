---
source: https://help.twingate.com/articles/3556574910-potential-dns-or-resource-access-issues-on-devices-with-multiple-network-interfaces-connected
type: help
fetched: 2026-11-29
source_version: 0b5cc5077f3cd6debe460fe0244c43b4e7021b038ac295162262ac7f39f8b0a3
trust: official
---

# Page Title
Potential DNS or Resource Access Issues on Devices With Multiple Network Interfaces Connected

## Summary
Users with both wired and wireless interfaces active in the same subnet have reported problems with Twingate. On Windows this shows up as Resource accessibility failures; on Linux it shows up as system DNS resolution failures. The root cause is not identified and the issue has not been reproduced, so Twingate recommends interim fixes: driver updates, disabling traffic shapers, or using a single interface per subnet.

## Key Information
- Applies to: Windows Client and Linux Client.
- Trigger: wired and wireless interfaces connected simultaneously in the same subnet.
- Symptoms:
  - Windows: Twingate Resources not accessible.
  - Linux: system DNS resolution problems.
- Most reported success came from updating NIC drivers, especially Realtek chipset drivers.
- Traffic shaping or network optimizing software (often preinstalled on OEM images) can intercept traffic before it reaches the Twingate interface and interfere with system-defined routes.
- Twingate engineering is investigating possible Twingate-level resolutions, but no permanent fix is stated.

## Prerequisites
- Ability to update OS and network drivers.
- Permission to disable or uninstall OEM networking software.
- Ability to disconnect a network interface.

## Step-by-Step
1. **Update NIC drivers**
   - Windows: go to Windows Update > View all optional updates and install the network driver updates.
   - Linux: consider third-party sources or drivers for the NIC.
2. **Disable traffic shaping or network optimizing software** if present, such as software bundled with OEM images.
3. **Workaround if still unresolved:** disconnect either the wired or the wireless interface so only one interface per subnet is active while using Twingate.

## Configuration Values
None. No environment variables, CLI flags, or API parameters are documented on this page.

## Gotchas
- The root cause is unconfirmed, so driver updates may not fix every case.
- Realtek chipsets are specifically called out as the most commonly affected.
- OEM-installed optimizers may be present without the user knowing; check for them when troubleshooting.
- On Linux, the page gives no specific driver source, only a suggestion to explore third-party options.
- The workaround removes the simultaneous dual-interface setup, which may affect users who rely on it.

## Related Docs
No related pages or URLs are listed in the source material.