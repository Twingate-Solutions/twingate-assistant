---
source: https://help.twingate.com/articles/8595638268-active-directory-users-and-computer-aduc-is-slow-over-twingate
type: help
fetched: 2026-12-06
source_version: 893e92024e6e6055dd2e4fb43179a5b9c83b4ab81e1911ff01d0af75894f0ccd
trust: official
---

# Page Title
Active Directory Users and Computers (ADUC) is slow over Twingate

## Summary
ADUC (`dsa.msc`) can take tens of seconds to several minutes to open on domain-joined Windows machines while the Twingate Client is running. This is expected Windows DNS behavior, not a Client fault. Windows waits out a ~12 second timeout for each non-existent name queried through adapters the Client handles. There is no Client setting to change this, but three workarounds exist.

## Key Information
- Applies to: Twingate Client on Windows, domain-joined machines, on or off the corporate network.
- Symptoms: slow `dsa.msc` launch, slow container expansion or domain switching, and possibly slow domain logon and Group Policy processing.
- Cause: the Client uses its own DNS resolver. Queries sent directly to the physical adapter's DNS servers don't complete while the Client runs. Windows queries all adapters in parallel and waits for every server to answer or time out before reporting a name doesn't exist.
- Only failed (no-record) lookups are slow. Successful lookups return at normal speed.
- ADUC's domain controller locator queries many names that don't exist, so the timeouts add up.
- Packet captures on the affected machine will show nothing, because the queries are dropped below the capture layer. This is consistent with the cause.

## Prerequisites
- PowerShell on the affected machine, elevated for Option 3.
- Your AD domain name and a domain controller IP.

## Step-by-Step
**Confirm the cause** (Client running):
```powershell
ipconfig /flushdns
Measure-Command { Resolve-DnsName -Type SRV "_ldap._tcp.doesnotexist.example.local" -ErrorAction SilentlyContinue }
```
`TotalSeconds` ≈ 12 confirms it. Well under 1 second means another cause.

**Option 1: Connect directly to a DC** (fastest, no machine changes):
`dsa.msc /server="domain controller IP"`. Prefer an IP over a hostname. Nested or multi-domain environments may still see some delay.

**Option 2: Administrative host** (recommended for regular AD admins): run ADUC from a jumpbox on the same network as the domain. No per-machine configuration is needed.

**Option 3: NRPT rule** (most effective, leaves lasting config):
```powershell
Add-DnsClientNrptRule `
    -Namespace ".ad.example.com" `
    -NameServers "100.95.0.251","100.95.0.252","100.95.0.253","100.95.0.254" `
    -DisplayName "Twingate AD DNS"
```
Verify: `Get-DnsClientNrptPolicy -Effective`, `ipconfig /flushdns`, then rerun the test lookup against your namespace. Testing reduced the lookup from ~12s to under 1s.

Remove:
```powershell
Get-DnsClientNrptRule | Where-Object { $_.DisplayName -eq "Twingate AD DNS" } | Remove-DnsClientNrptRule -Force
ipconfig /flushdns
```

## Configuration Values
- `dsa.msc /server=<DC IP>`
- NRPT `-Namespace` (leading dot, your AD domain), `-NameServers` (100.95.0.251–254), `-DisplayName "Twingate AD DNS"`

## Gotchas
- An NRPT rule is authoritative with no fallback. If the Client is stopped, uninstalled, or disconnected, names in that namespace won't resolve at all, even on the corporate network.
- Scope the rule to your AD domain only. Never use `"."`, which affects every lookup on the machine.
- Remove the rule when the Client is removed.
- The Client has no setting to change this behavior.

## Related Docs
- Using nslookup with Manually Defined Nameserver Fails on Windows with Twingate Client Running (https://help.twingate.com/articles/4982245028-using-nslookup-with-manually-defined-nameserver-fails-on-windows-with-twingate-client-running)
- Microsoft's guidance on secure administrative hosts (https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/implementing-secure-administrative-hosts)