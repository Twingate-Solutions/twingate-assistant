---
source: https://www.twingate.com/docs/dns-filtering
type: docs
fetched: 2026-12-20
source_version: bec1ab5e4fa87fe347cc41016894bbde8c1ae06111dd571f528029c20d0bc5cf
trust: official
---

# DNS Filtering Overview

## Summary
Twingate DNS filtering is a native feature that intercepts and filters DNS traffic (via DNS-over-HTTPS) for users running the macOS, Windows, or Linux Client. Admins control access through ranked DNS filtering profiles that block security threats, content categories, ads/trackers, and specific domains. It is an add-on for Business and Enterprise plans.

## Key Information
- Available only on macOS, Windows, and Linux Clients. Mobile is not supported.
- Works at the DNS layer, so it blocks all traffic types (HTTPS, SSH, etc.) to blocked domains.
- No config changes are needed beyond running the Twingate Client.
- Block pages show only for HTTP sites. For HTTPS, a blocked domain behaves like a nonexistent one. HTTPS block pages require the Twingate Browser Extension (early access, contact your account manager).
- Profiles: each has rules and any number of Groups. Profiles are ranked, and higher-ranked profiles take priority. A default profile with the Everyone Group is created automatically.
- Users in no Group assigned to a profile are not filtered.
- Rule types:
  - **Allowlist/denylist**: the allowlist overrides all other rules. TLDs can be denylisted (e.g. `.zip`).
  - **Security categories**: threat intelligence feeds, Google Safe Browsing, DNS rebinding, IDN homograph, typosquatting, DGA, newly registered domains (last 30 days), parked domains. All are on by default except newly registered domains.
  - **Content categories**: gambling, dating, adult, piracy, social media (excludes messaging apps), games, streaming, Force Safe Search, YouTube safe mode.
  - **Privacy protection**: block disguised third-party trackers, affiliate and tracking links, ads and trackers.

## Prerequisites
- Business or Enterprise plan with the DNS filtering add-on.
- Twingate Client on macOS, Windows, or Linux.
- Admin Console access.

## Step-by-Step: Enable
1. Go to **Internet Security > Secure DNS** in the Admin Console.
2. If Secure DNS is disabled, enable it and choose **Twingate DNS Filtering**.
3. If already enabled, change the DoH resolver to **Twingate DNS Filtering**.
4. Click a profile name (or **Manage > Edit Filtering Rules**) to set rules. Use **Security Categories**, **Content Restrictions**, and **Privacy Protection** to configure categories.

## Configuration Values
- Max 10 DNS filtering profiles.
- Synced log event: `event_type: "dns_filtering"`, with fields `time`, `domain`, `root`, `device` (id, name, model), `connection` (client_ip, protocol), `status` (`default`, `blocked`, `allowed`), and `reasons` (id such as `category:social-networks`, plus name).
- Logs can sync to AWS S3 or Google Cloud Storage via Cloud Sync.

## Gotchas
- A Group can be assigned to only one profile, and cannot be both assigned to a profile and an Exception Group. Exception Groups take precedence, so those users get no filtering.
- Recommended: create a default profile ranked last with the Everyone Group.
- By default, filtering runs only while a user is signed in. To run it always, configure Internet Security Client Configuration. Signed-out devices in that setup use the lowest-ranked profile.
- Blocking ads, trackers, and tracking links can break sites and email unsubscribe links.
- To unblock a domain, add it to the allowlist.
- Check blocked domains in "Recent DNS Activity" on the Secure DNS page.

## Related Docs
- Clients (https://www.twingate.com/docs/clients)
- DNS Security / DoH (https://www.twingate.com/docs/dns-security#dns-over-https)
- Exception Groups (https://www.twingate.com/docs/dns-security#exception-groups)
- Internet Security Client Configuration (https://www.twingate.com/docs/internet-security-client-configuration)
- Filtering Analytics (https://www.twingate.com/docs/filtering-analytics)
- AI Usage Overview (https://www.twingate.com/docs/ai-services)
- Cloud Sync (https://www.twingate.com/docs/cloud-events-sync)