---
source: https://github.com/Twingate/terraform-provider-twingate
type: github
fetched: 2026-12-06
source_version: 0a5d0317c4fb65ac6d288447e293eca6d253e948
trust: official
---

# Twingate Terraform Provider (Twingate/terraform-provider-twingate)

## Summary
This repo contains the Terraform provider for managing Twingate resources (networks, resources, access policies, and related objects) as infrastructure as code. Note that the repo metadata description mentions a Kubernetes controller exposing CRDs, but the README and release notes describe a Terraform provider; this summary follows the README. The latest release is v5.3.0.

## Key Information
- Written in Go; built as a Terraform provider plugin.
- Latest release v5.3.0 refactors the access service for PAM resources (PR #1047). The Kubernetes, SSH and web app resources now support `access_service` blocks (service account access), `is_authoritative` and related access settings. A new `twingate_resource_access` resource grants a single Group access to a Resource (`twingate_resource`, `twingate_kubernetes_resource`, `twingate_ssh_resource` or `twingate_web_app_resource`).
- `twingate_resource_access`: requires `resource_id` and `group_id` (changing either replaces the access). Optional `security_policy_id` and `access_policy` block. The ID format is `<resource_id>:<group_id>`. The target Resource should set `is_authoritative = false` and must not declare the same Group in its own `access_group` block. Import is supported with `terraform import`.
- `access_service` takes a `service_account_id`. `is_authoritative` defaults to `true`; if `false`, assignments made outside Terraform are ignored.
- The release also fixes the denied domains list (PR #1037), updates the Terraform test matrix, bumps the Go toolchain to 1.26.11, pins CI actions to commit SHAs and adds govulncheck, and includes many Dependabot dependency bumps.
- Documentation updates add DigitalOcean and GCE Gateway self-signed HTTPS examples and restrict public access in the DO self-signed SSH example.
- The previous release, v5.2.0, added `tls_mode` to the web app resource, for both `upstream` and `downstream`.
- Default branch: `main`.
- Documentation in `docs/` is auto-generated from `templates/`.
- Contributions are released under the project's open source license (see `LICENSE`).

## Prerequisites
- Bash
- Go 1.26 (to build the provider)
- Terraform 1.14.x
- For acceptance tests: a real Twingate network and an API token with Read, Write & Provision permissions

## Usage / Step-by-Step
1. Build the provider: `make build`
2. Run unit tests: `make test`
3. Run acceptance tests (after setting the environment variables below): `make testacc`
4. Install the provider locally for testing: `make install`
5. Update docs: edit files in `templates/`, then run `make docs`

## Configuration Values
Environment variables for acceptance tests:
- `TWINGATE_URL`: Twingate domain, e.g. `twingate.com`
- `TWINGATE_NETWORK`: your network slug (from `<slug>.twingate.com`)
- `TWINGATE_API_TOKEN`: API token with Read, Write & Provision permissions

## Gotchas
- Do not edit files in `docs/` by hand; they are overwritten by `make docs`.
- Acceptance tests run against a real Twingate network, so use a non-production network and a dedicated token.
- The repo description (Kubernetes controller/CRDs) does not match the README content; verify you are using the intended project.
- Go and Terraform version requirements are specific (Go 1.26, Terraform 1.14.x); mismatched versions may cause build or test problems.
- Mixing `twingate_resource_access` with an authoritative Resource (`is_authoritative = true`) or duplicating the Group in `access_group` conflicts.

## Related Docs
- Full changelog for v5.3.0: https://github.com/Twingate/terraform-provider-twingate/compare/v5.2.0...v5.3.0
- PAM access service PR: https://github.com/Twingate/terraform-provider-twingate/pull/1047
- Go install: https://golang.org/doc/install
- Terraform downloads: https://www.terraform.io/downloads.html