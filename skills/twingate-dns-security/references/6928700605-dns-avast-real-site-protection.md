---
source: https://help.twingate.com/articles/6928700605-dns-avast-real-site-protection
type: help
fetched: 2026-11-29
source_version: 317027dfba6621477d71cabbd88c9123a069c0dbc9de9b5012394b5fb15f9596
trust: official
---

# DNS: Avast: Real Site Protection

## Summary
Avast Premium Security's Real Site feature is incompatible with the Twingate Client because both depend on controlling DNS resolution. With both active, the Client cannot reach protected Resources by FQDN. Disabling Real Site Protection resolves the conflict.

## Key Information
- Applies to the Twingate **Client** and the third-party **Avast: Real Site Protection**.
- Real Site is part of Avast Premium Security. It protects against DNS hijacking by encrypting the connection between the browser and Avast's own DNS server.
- Conflict cause: both products try to use the same system DNS functionality.
- Symptom: Twingate Client cannot access protected Resources by FQDN when both are configured.
- Avast itself is generally fine to use alongside Twingate. Only the Real Site setting needs to be turned off.
- Last updated 8 months ago (per the page).

## Prerequisites
- Twingate Client installed.
- Avast Premium Security installed, with access to its settings.

## Step-by-Step
1. Open Avast Premium Security settings.
2. Locate the **Real Site** protection setting.
3. Disable Real Site.
4. Verify the Twingate Client can reach Resources by FQDN.

The source does not give exact menu paths for Avast, so consult Avast's documentation for where the setting lives in your version.

## Configuration Values
- None. No environment variables, CLI flags, or API parameters are specified in the source.

## Gotchas
- Leaving Real Site enabled breaks FQDN-based Resource access, though the Twingate Client may otherwise appear connected.
- Only Real Site needs disabling. There is no need to uninstall Avast.
- Troubleshooting FQDN access failures on machines running Avast should include checking this setting first.
- Because the page describes the incompatibility as current ("at this time"), re-check for updates before assuming it still applies.

## Related Docs
- No related page links appear in the source material.