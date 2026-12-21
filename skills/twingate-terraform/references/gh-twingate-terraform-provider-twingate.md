---
source: https://github.com/Twingate/terraform-provider-twingate
type: github
fetched: 2026-12-20
source_version: cdee859d573eb0ff8e439353e9c9f29c17f6db20
trust: official
---

# Twingate Terraform Provider (Twingate/terraform-provider-twingate)

## Summary
This is the Terraform provider for managing Twingate resources (networks, access policy, and related objects) as infrastructure as code. The repository metadata describes it as a Kubernetes controller exposing Twingate objects as CRDs, but the README and release notes describe a Terraform provider written in Go. Latest release is v5.3.1.

## Key Information
- Language: Go (README requires Go 1.26; v5.3.1 release built with the Go 1.26.12 toolchain).
- Default branch: `main`.
- Latest release (v5.3.1) highlights:
  - Client-side address validation removed from PAM resources.
  - Access code refactored to reuse shared helpers; `twingate_resource_access` added with duplicate-grant validation.
  - Dependency bumps (Go modules, golangci-lint v2.16.0, GitHub Actions) and Go toolchain bump to go1.26.12.
- Previous release (v5.3.0) highlights:
  - Access service added to PAM resources.
  - Fix for the denied domains list.
  - Updated Terraform test matrix.
  - New documentation examples: DigitalOcean self-signed SSH (public access restricted), DigitalOcean Gateway self-signed HTTPS, and GCE Gateway self-signed HTTPS.
  - CI changes: actions pinned to commit SHAs, `govulncheck` added, broken pre-commit config removed.
  - Many dependency bumps.
- Unreleased changes on `main`: the `twingate_web_app_resource` `address` attribute docs now state that wildcard FQDNs such as `*.example.com` are accepted (in addition to IP or FQDN); the release workflow's GPG import action was bumped to v7.1.0.
- Documentation in `docs/` is auto-generated; edit files in `templates/` instead.
- Contributions are released under the project's open source license (see `LICENSE`).

## Prerequisites
- Bash
- Go 1.26 (to build the provider plugin)
- Terraform 1.14.x
- For acceptance tests: a real Twingate network and an API token with Read, Write & Provision permissions

## Usage / Step-by-Step
1. Build the provider: `make build`
2. Run unit tests: `make test`
3. Set the acceptance test environment variables (see below), then run `make testacc`
4. Install the provider locally for testing: `make install`
5. Update documentation: edit files in `templates/`, then run `make docs`

## Configuration Values
Environment variables for acceptance tests:
- `TWINGATE_URL`: Twingate domain, e.g. `twingate.com`
- `TWINGATE_NETWORK`: your network slug (the `<slug>` in `<slug>.twingate.com`)
- `TWINGATE_API_TOKEN`: API token with Read, Write & Provision permissions

## Gotchas
- The repository description (Kubernetes controller/CRDs) does not match the README content, which describes a Terraform provider. Treat the README as authoritative for build and test steps.
- Do not edit files in `docs/` by hand; they are overwritten by `make docs`.
- Acceptance tests (`make testacc`) run against a real Twingate network, so use a test network and a suitably scoped token.

## Related Docs
- Release v5.3.1 changelog: https://github.com/Twingate/terraform-provider-twingate/compare/v5.3.0...v5.3.1
- Release v5.3.0 changelog: https://github.com/Twingate/terraform-provider-twingate/compare/v5.2.0...v5.3.0
- Terraform downloads (https://www.terraform.io/downloads.html)
- Go install guide (https://golang.org/doc/install)