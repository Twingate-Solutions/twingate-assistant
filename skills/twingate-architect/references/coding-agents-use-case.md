---
source: https://www.twingate.com/docs/coding-agents-use-case
type: docs
fetched: 2026-11-29
source_version: 18cc221185e3ef93c3f0e548fb2bfc4907fbb4862fe56c4f579d0f9e8ea7ac27
trust: official
---

# Coding Agents Use Case

## Summary
Twingate lets coding agents reach private Resources (internal registries, staging APIs, dev databases, non-public Kubernetes API servers) without exposing them to the internet. The connection method depends on where the agent runs its commands: local agents use the developer's Twingate Client, while cloud and self-hosted agents use the headless Client authenticated as a Service.

## Key Information
- **Example use cases:** run the app against staging and run end-to-end tests before a PR; read schemas, run migrations and integration tests on PostgreSQL, MySQL, or MongoDB; install from internal package registries and clone from self-hosted Git; call internal MCP servers, LLM gateways, and ticketing/docs systems; run `kubectl` against a private dev cluster.
- **Local agents** (Claude Code, Codex CLI, Cursor): traffic goes through the developer's Twingate Client under the developer's Security Policies. No extra setup. The agent inherits all of the developer's access and only works while the machine is awake.
- **Cloud agents:** run in a hosted sandbox (VM or container). Run the headless Client in the sandbox with a Service Key. The agent can reach only the Resources assigned to that Service.
  - Devin and Cursor cloud agents host the sandbox and let you run the Client in it.
  - Some platforms lock down sandboxes so the Client can't run. If the platform can send commands to a sandbox provider (e.g., Depot, Daytona), run the Client there.
- **Self-hosted agents:** the sandbox runs on infrastructure you manage (cloud VMs, Kubernetes). Examples: Devin Outposts, Cursor self-hosted machines. Headless Client setup is the same as in a cloud sandbox, but you maintain the infrastructure.
- **Service:** a Twingate account for automated processes; authenticates with a Service Key rather than user sign-in.

## Benefits
- Least-privilege access: only the Resources assigned to the Service (e.g., specific hostnames and ports); the sandbox gets no address on your private network.
- Connectors make outbound connections only: no inbound firewall ports and no allowlisting of agent platform IPs.
- Per-platform Service Keys with expiration dates; revoke one key without affecting others.
- Coexists with employees' existing remote access setup.
- Services and keys can be managed via Terraform, Pulumi, or the Admin API.

## Prerequisites
- A Twingate account with Resources defined and a Connector deployed.
- For cloud/self-hosted agents: a Service, a Service Key, and the Resources assigned to that Service.
- A sandbox where the headless Client can run.

## Gotchas
- Local agents get all of the developer's access, so scope matters.
- Some agent platforms' sandboxes prevent the Client from running; use a sandbox provider or self-hosting instead.
- Self-hosting means you run and maintain the infrastructure.

## Related Docs
- Access Private Resources from Cursor Cloud Agents (https://www.twingate.com/docs/cursor-with-twingate)
- Access Private Resources from Devin Sessions (https://www.twingate.com/docs/devin-with-twingate)
- Access Private Resources from Daytona Sandboxes (https://www.twingate.com/docs/daytona-with-twingate)
- Access Private Resources from E2B Sandboxes (https://www.twingate.com/docs/e2b-with-twingate)
- Access Private Resources from RWX Sandboxes (https://www.twingate.com/docs/rwx-with-twingate)
- Access Private Resources from Coding Agent Sandboxes (https://www.twingate.com/docs/coding-agents-with-twingate)
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Userspace Networking (https://www.twingate.com/docs/linux-userspace-networking)
- Route Traffic from Kubernetes (https://www.twingate.com/docs/k8s-cluster-access)
- Best Practices for Securing Access to Non-production Environments (https://www.twingate.com/docs/access-control-for-staging-environments)
- Terraform (https://www.twingate.com/docs/terraform-getting-started), Pulumi (https://www.twingate.com/docs/pulumi-getting-started), Admin API (https://www.twingate.com/docs/api-overview)