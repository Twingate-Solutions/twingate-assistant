---
source: https://www.twingate.com/docs/coding-agents-use-case
type: docs
fetched: 2026-12-14
source_version: c0654388a560768d068e8fa17eaa2fbe9133fd3fcd4f38ba976071b14fe01531
trust: official
---

# Coding Agents Use Case

## Summary
Twingate lets coding agents reach private Resources (internal package registries, staging APIs, dev databases, self-hosted Git, internal MCP servers, private Kubernetes API servers) without exposing them to the internet. How the agent connects depends on where it runs: locally it uses the developer's Twingate Client; cloud and self-hosted agents use the headless Client authenticated as a Service.

## Key Information
- **Example uses:** running the app against staging and E2E tests before a PR; schema reads, migrations and integration tests on PostgreSQL, MySQL, MongoDB; installing from internal registries and cloning from self-hosted Git; calling internal MCP servers, LLM gateways, ticketing/docs systems; `kubectl` against a non-public dev cluster.
- **Local agents** (Claude Code, Codex CLI, and Grok Build, formerly Cursor): traffic goes through the developer's Client under the developer's Security Policies. No extra setup, but the agent inherits all of the developer's access and only works while the machine is awake.
- **Cloud agents:** run in a hosted sandbox (VM or container). Run the headless Client there with a Service Key; the agent can access only Resources assigned to that Service. Suited to unattended, parallel work.
  - Devin and Grok Build (formerly Cursor) cloud agents host the sandbox and let you run the Client in it.
  - The Client isn't yet supported in Anthropic-hosted Claude Code cloud environments, Codex cloud, or Copilot's default cloud sandboxes. Each platform's guide gives another route.
  - Platforms that lock down sandboxes block the Client. If the platform can send commands to a sandbox provider (e.g., Depot, Daytona), run the Client there instead.
- **Self-hosted agents:** sandbox runs on infrastructure you manage (cloud VMs, Kubernetes). Examples: Devin Outposts, Grok Build self-hosted machines, Claude Code self-hosted environments. The machine can still reach anything its own network can reach, so put it on a network without direct access to your Resources. Headless Client setup is the same as in cloud; you maintain the infrastructure.
- **Benefits:**
  - Agents only reach Resources assigned to their Service (e.g., specific hostnames and ports); the sandbox gets no address on your private network.
  - Connectors make outbound connections only, so no inbound firewall ports or agent-platform IP allowlists.
  - One Service Key per agent platform, with an expiration date; revoke one without affecting others.
  - Works alongside employees' existing remote access setup.
  - Services and keys can be managed via Terraform, Pulumi, or the Admin API.

## Prerequisites
- A Twingate account with Resources defined for what the agent needs.
- For cloud/self-hosted agents: a Service, Service Key, and Resources assigned to that Service.
- A sandbox where the headless Client can run.

## Configuration Values
None specified on this page; see the platform-specific guides.

## Gotchas
- Local agents inherit the developer's full access.
- Some agent platforms prevent the Client from running in their sandboxes; use a sandbox provider or self-hosting instead.
- Self-hosting means you run and maintain the infrastructure.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Userspace Networking (https://www.twingate.com/docs/linux-userspace-networking)
- Route Traffic from Kubernetes (https://www.twingate.com/docs/k8s-cluster-access)
- Best Practices for Securing Access to Non-production Environments (https://www.twingate.com/docs/access-control-for-staging-environments)
- Coding Agent Sandboxes guide (https://www.twingate.com/docs/coding-agents-with-twingate)
- Platform guides: Amp Orbs (https://www.twingate.com/docs/amp-with-twingate), Claude Code (https://www.twingate.com/docs/claude-code-with-twingate), OpenAI Codex (https://www.twingate.com/docs/openai-codex-with-twingate), GitHub Copilot (https://www.twingate.com/docs/github-copilot-with-twingate), Grok Build (https://www.twingate.com/docs/grok-build-with-twingate), BoxLite (https://www.twingate.com/docs/boxlite-with-twingate), Novita (https://www.twingate.com/docs/novita-with-twingate), Devin (https://www.twingate.com/docs/devin-with-twingate), Factory Droid (https://www.twingate.com/docs/factory-with-twingate), Daytona (https://www.twingate.com/docs/daytona-with-twingate), Depot (https://www.twingate.com/docs/depot-with-twingate), E2B (https://www.twingate.com/docs/e2b-with-twingate), Modal (https://www.twingate.com/docs/modal-with-twingate), RWX (https://www.twingate.com/docs/rwx-with-twingate)
- Terraform (https://www.twingate.com/docs/terraform-getting-started), Pulumi (https://www.twingate.com/docs/pulumi-getting-started), Admin API (https://www.twingate.com/docs/api-overview)