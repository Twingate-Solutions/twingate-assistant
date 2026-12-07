---
source: https://www.twingate.com/docs/coding-agents-use-case
type: docs
fetched: 2026-12-06
source_version: 1588a09b559faeabe037520cc6336a2401c5bae475e74e28612009515e8602d2
trust: official
---

# Coding Agents Use Case

## Summary
Twingate lets coding agents reach private Resources (internal package registries, staging APIs, dev databases, private Kubernetes API servers) without exposing them to the internet. How the agent connects depends on where it runs its commands: locally it uses the developer's Twingate Client, while cloud and self-hosted agents use the headless Client authenticated as a Service.

## Key Information
- **Example uses:** verify fixes against staging before opening a PR; read schemas, run migrations and integration tests on PostgreSQL, MySQL, or MongoDB; install from internal registries; clone from self-hosted Git; call internal MCP servers, LLM gateways, and ticketing/docs systems; run `kubectl` against non-public dev clusters.
- **Local agents** (Claude Code, Codex CLI, Cursor): traffic goes through the developer's Client under the developer's Security Policies. No extra setup, but the agent inherits all of the developer's access and only works while the machine is awake.
- **Cloud agents:** run in a VM or container sandbox hosted by someone else. Run the headless Client in the sandbox with a Service Key. Suited to unattended, parallel work.
  - Devin and Cursor cloud agents host sandboxes that let you run the Client.
  - Some platforms lock down sandboxes so the Client can't run. If the platform can send commands to a sandbox provider (e.g., Depot, Daytona), run the Client there.
- **Self-hosted agents:** sandbox runs on infrastructure you manage (cloud VMs, Kubernetes). Examples: Devin Outposts, Cursor self-hosted machines. Headless Client setup is the same as in cloud sandboxes, but you maintain the infrastructure.
- **Service:** a Twingate account for automated processes; authenticates with a Service Key rather than a user sign-in.

## Benefits
- Agent can only access Resources assigned to its Service (e.g., specific hostnames and ports); the sandbox gets no address on your private network.
- Connectors are outbound-only: no inbound firewall ports and no allowlisting of agent platform IPs.
- Per-platform Service Keys with expiration dates; revoke one without affecting others.
- Doesn't change employees' existing remote access setup.
- Manage Services and Keys via Terraform, Pulumi, or the Admin API.

## Prerequisites
- A Twingate network with Resources defined and a Connector deployed.
- For cloud/self-hosted agents: a Service with assigned Resources and a Service Key.
- A sandbox where the headless Client can run.

## Gotchas
- Local agents inherit the developer's full access, so scope carefully.
- Some agent platforms block the Client in their sandboxes; use a sandbox provider or self-hosting instead.
- Self-hosting means you run and maintain the infrastructure.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Userspace Networking (https://www.twingate.com/docs/linux-userspace-networking)
- Route Traffic from Kubernetes (https://www.twingate.com/docs/k8s-cluster-access)
- Best Practices for Securing Access to Non-production Environments (https://www.twingate.com/docs/access-control-for-staging-environments)
- Cursor Cloud Agents (https://www.twingate.com/docs/cursor-with-twingate)
- Devin Sessions (https://www.twingate.com/docs/devin-with-twingate)
- Factory Droid Sessions (https://www.twingate.com/docs/factory-with-twingate)
- Daytona Sandboxes (https://www.twingate.com/docs/daytona-with-twingate)
- Depot Managed Agents (https://www.twingate.com/docs/depot-with-twingate)
- E2B Sandboxes (https://www.twingate.com/docs/e2b-with-twingate)
- Modal Sandboxes (https://www.twingate.com/docs/modal-with-twingate)
- RWX Sandboxes (https://www.twingate.com/docs/rwx-with-twingate)
- Coding Agent Sandboxes (https://www.twingate.com/docs/coding-agents-with-twingate)
- Terraform (https://www.twingate.com/docs/terraform-getting-started), Pulumi (https://www.twingate.com/docs/pulumi-getting-started), Admin API (https://www.twingate.com/docs/api-overview)