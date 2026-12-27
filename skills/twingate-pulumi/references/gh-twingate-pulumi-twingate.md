---
source: https://github.com/Twingate/pulumi-twingate
type: github
fetched: 2026-12-27
source_version: 984c4df96bd507472c43a5d2a62c7c4d7b79f6a6
trust: official
---

# Twingate/pulumi-twingate

## Summary
A Pulumi provider for managing Twingate resources as code from Python, TypeScript/JavaScript, Go, or .NET. It is built on the Twingate Terraform provider. The latest release (v5.3.1) upgrades the underlying terraform-provider-twingate to v5.3.1.

## Key Information
- Packages: `@twingate/pulumi-twingate` (npm), `pulumi-twingate` (pip), `Twingate.Twingate` (NuGet), and a Go SDK under `github.com/pulumi/pulumi-twingate/sdk/go/...`.
- Latest release v5.3.1: upgrades the Terraform provider to v5.3.1, marks access policy `approvalMode` and `duration` as optional outputs, and adds examples for resource access and wildcard addresses.
- The previous release, v5.3.0, added examples covering `access_service` and `is_authoritative`.
- Default branch: `main`.

## Prerequisites
- A Twingate account, an API token from the Admin Console, and your network ID.
- For building from source: Go 1.24+, Node.js 22+, and the Pulumi CLI.

## Usage / Step-by-Step
Install the SDK for your language:
- Node.js: `npm install @twingate/pulumi-twingate` or `yarn add @twingate/pulumi-twingate`
- Python: `pip install pulumi-twingate`
- Go: `go get github.com/pulumi/pulumi-twingate/sdk/go/...`
- .NET: `dotnet add package Twingate.Twingate`

Build locally:
1. Run `make development` (all SDKs) or `make provider build_nodejs` (provider and Node.js SDK only).
2. Install the built plugin: `pulumi plugin install resource twingate <version> --file bin/pulumi-resource-twingate`. Use the version string your build produced; it includes `+dirty` if there are uncommitted changes.
3. Verify with `pulumi plugin ls | grep twingate`.

## Configuration Values
- `twingate:apiToken`: API access key from the Admin Console. Environment variable: `TWINGATE_API_TOKEN`.
- `twingate:network`: network ID, the first part of your `<network>.twingate.com` URL. Environment variable: `TWINGATE_NETWORK`.
- `twingate:url`: optional, defaults to `twingate.com`. Don't change it under normal circumstances.

## Gotchas
- Running `pulumi up` or `pulumi preview` with a local development build fails with "404 HTTP error fetching plugin". Install the plugin manually with `--file`, using the exact version from the error message.
- The README's example plugin version (`v4.1.0-alpha...`) is only an example. Use the version your own build generates.
- Workflows can be tested locally with `act` (for example `act pull_request -j lint`). The first run asks for a Docker image size, and "Medium" is recommended.

## Related Docs
- Pulumi registry API reference for the Twingate package (https://www.pulumi.com/registry/packages/twingate/api-docs/)
- Twingate API overview (https://docs.twingate.com/docs/api-overview)
- Pulumi CLI install guide (https://www.pulumi.com/docs/install/)
- Full changelog v5.3.0...v5.3.1 (https://github.com/Twingate/pulumi-twingate/compare/v5.3.0...v5.3.1)