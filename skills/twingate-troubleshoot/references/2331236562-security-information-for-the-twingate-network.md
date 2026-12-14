---
source: https://help.twingate.com/articles/2331236562-security-information-for-the-twingate-network
type: help
fetched: 2026-12-14
source_version: 1dc80d9946026bfefaaf11f5e9b68b4a0228e9e7b3bb99f35bfa2c73ebcdb6ad
trust: official
---

# Security Posture & Practices

## Summary
This page points to Twingate's Trust Center for information-security details and lists the TLS versions and cipher suites supported on the Twingate network. It is mainly useful for answering customer compliance and regulatory audit questions about encryption. The cipher list may change in line with NIST guidelines.

## Key Information
- Supported TLS versions: **1.2 and 1.3**.
- The Trust Center covers: People Security, Data Protection & Access Control, Vendor Management, Infrastructure Security, Product Security, and Product Architecture.
- Trust Center: (https://www.twingate.com/docs/trust-center)
- For questions not answered by the Trust Center or this article, contact your Twingate Customer Success Manager.
- Page last updated "2 months ago" (relative to the scrape date).

## Prerequisites
None. This is a reference page.

## Step-by-Step
Not applicable.

## Configuration Values
Supported cipher suites (all ECDHE-based):
- `TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256`
- `TLS_ECDHE_RSA_WITH_CHACHA20_POLY1305_SHA256`
- `TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256`
- `TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256`
- `TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384`
- `TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384`

## Gotchas
- The cipher list reflects the "current revision" and will likely change with NIST guidance. Verify against the live page before citing it in audit documents.
- Only TLS 1.2 and 1.3 are supported. Older protocol versions (TLS 1.1 and earlier) are not listed, so clients or middleboxes that require them will not be compatible.
- The page doesn't say which Twingate components (Client, Connector, Controller, Relay) each cipher applies to. Don't assume more specific scope than the page states.

## Related Docs
- Twingate Trust Center (https://www.twingate.com/docs/trust-center)
- Your Twingate Customer Success Manager, for security questions not covered above