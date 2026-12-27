---
source: https://github.com/Twingate/terraform-provider-twingate
type: github
fetched: 2026-12-27
source_version: b7aabe8686eea0134aefa88b17217e5a698bfc6b
trust: official
---

# Twingate Terraform Provider (Twingate/terraform-provider-twingate)

## Summary
This is the Terraform provider for managing Twingate resources (networks, access policy, and related objects) as infrastructure as code. The repository metadata describes it as a Kubernetes controller exposing Twingate objects as CRDs, but the README and release notes describe a Terraform provider written in Go. Latest release is v5.4.0.

## Key Information
- Language: Go (README requires Go 1.26; v5.3.1 release built with the Go 1.26.12 toolchain).
- Default branch: `main`.
- Latest release (v5.4.0) highlights:
  - Added the `twingate_postgresql_resource` resource for Privileged Access Management. It gives access to a PostgreSQL database through a Gateway. Each entry in `auths` sets exactly one of `password`, `aws_iam` or `gcp_iam`, with at least one entry required and no two entries using the same database user. It also has optional `downstream` and `upstream` settings (default port 5432; upstream `tls_mode` defaults to `VERIFY_FULL`, and must be `VERIFY_FULL` when every auth uses `aws_iam` or `gcp_iam`), an optional `database` (default `postgres`), and access blocks (`access_group`, `access_policy`, `access_service`).
  - `twingate_resource_access` docs now list `twingate_postgresql_resource` among the Resource types it can grant access to.
  - Dependency bumps (Go modules, including `github.com/huandu/xstrings` 1.6.11).
- Previous release (v5.3.1) highlights:
  - Client-side address validation removed from PAM resources.
  - Access code refactored to reuse shared helpers; `twingate_resource_access` added with duplicate-grant validation.
  - Dependency bumps (Go modules, golangci-lint v2.16.0, GitHub Actions) and Go toolchain bump to go1.26.12.
- Earlier release (v5.3.0) highlights:
  - Access service added to PAM resources.
  - Fix for the denied domains list.
  - Updated Terraform test matrix.
  - New documentation examples: DigitalOcean self-signed SSH (public access restricted), DigitalOcean Gateway self-signed HTTPS, and GCE Gateway self-signed HTTPS.
  - CI changes: actions pinned to commit SHAs, `govulncheck` added, broken pre-commit config removed.
  - Many dependency bumps.
- Unreleased changes on `main` (as of the v5.3.1 summary, may now be released): the `twingate_web_app_resource` `address` attribute docs state that wildcard FQDNs such as `*.example.com` are accepted (in addition to IP or FQDN); the release workflow's GPG import action was bumped to v7.1.0.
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
- Release v5.4.0 changelog: https://github.com/Twingate/terraform-provider-twingate/compare/v5.3.1...v5.4.0
- Release v5.3.1 changelog: https://github.com/Twingate/terraform-provider-twingate/compare/v5.3.0...v5.3.1
- Release v5.3.0 changelog: https://github.com/Twingate/terraform-provider-twingate/compare/v5.2.0...v5.3.0
- Terraform downloads (https://www.terraform.io/downloads.html)
- Go install guide (https://golang.org/doc/install)