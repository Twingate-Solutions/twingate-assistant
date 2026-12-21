---
source: https://www.twingate.com/docs/coding-agents-use-case
type: docs
fetched: 2026-12-20
source_version: 06f29189c82115476cd06dbbcd082ac9ee9b3676d33dd7ff3a971f4af87dc989
trust: official
---

# Coding Agents Use Case

## Summary
Twingate lets coding agents reach private Resources (internal registries, staging APIs, dev databases, private Kubernetes API servers) without exposing them to the internet. Local agents use the developer's Twingate Client. Cloud and self-hosted agents run the headless Client in their sandbox, authenticating as a Service with a Service Key.

## Key Information
- **Local agents** (Claude Code, Codex CLI, Grok Build): traffic goes through the developer's Client under the developer's Security Policies. No extra setup, but the agent inherits all of the developer's access and only works while the machine is awake.
- **Cloud agents**: commands run in a vendor- or provider-hosted sandbox (VM or container). Run the headless Client there with a Service Key. Suited to unattended, parallel work.
- **Self-hosted agents**: sandbox runs on infrastructure you manage (cloud VMs, Kubernetes). Use when the Client can't run in a vendor sandbox or agents must run on machines you control.
- The agent may run in the sandbox or elsewhere (e.g., vendor servers) and send commands to the sandbox. Only commands executed in the sandbox get the Service's access. Other agent activity keeps whatever access it has where it runs.
- Some vendors lock down sandboxes so the Client can't run. In that case, route commands to a sandbox provider where you can run it.
- Benefits:
  - Access is limited to the Resources assigned to the Service.
  - Connectors make only outbound connections, so no inbound firewall ports or vendor IP allowlists.
  - Each platform can have its own expiring, individually revocable Service Key.
  - Services and keys can be managed via Terraform, Pulumi, or the Admin API.

## Prerequisites
- A Twingate account with Resources defined.
- A Service with a Service Key, and Resources assigned to it (cloud/self-hosted).
- A sandbox or machine that can store a secret and run a command at start.

## Step-by-Step (general)
1. Choose a model: local, cloud (vendor-hosted or sandbox provider), or self-hosted.
2. For cloud/self-hosted, create a Service and assign only the needed Resources.
3. Generate a Service Key (set an expiration) and store it as a secret in the platform.
4. Run the headless Client in the sandbox at start using the key.
5. Follow the platform-specific guide below.

## Gotchas
- Local agents get all of the developer's access.
- A self-hosted machine can still reach anything its own network can. For least privilege, place it on a network without direct access to your Resources.
- Some vendor sandboxes can't run the Client.
- Agent activity outside the sandbox is not covered by the Service's access.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Userspace Networking (https://www.twingate.com/docs/linux-userspace-networking)
- Route Traffic from Kubernetes (https://www.twingate.com/docs/k8s-cluster-access)
- Best Practices for Securing Access to Non-production Environments (https://www.twingate.com/docs/access-control-for-staging-environments)
- Generic sandbox guide: Access Private Resources from Coding Agent Sandboxes (https://www.twingate.com/docs/coding-agents-with-twingate)
- Local/agent guides: Claude Code (https://www.twingate.com/docs/claude-code-with-twingate), OpenAI Codex (https://www.twingate.com/docs/openai-codex-with-twingate), GitHub Copilot (https://www.twingate.com/docs/github-copilot-with-twingate)
- Vendor-hosted: Amp Orbs (https://www.twingate.com/docs/amp-with-twingate), Grok Build (https://www.twingate.com/docs/grok-build-with-twingate), Devin (https://www.twingate.com/docs/devin-with-twingate), Factory Droid (https://www.twingate.com/docs/factory-with-twingate)
- Sandbox providers: BoxLite (https://www.twingate.com/docs/boxlite-with-twingate), Daytona (https://www.twingate.com/docs/daytona-with-twingate), Depot (https://www.twingate.com/docs/depot-with-twingate), E2B (https://www.twingate.com/docs/e2b-with-twingate), Modal (https://www.twingate.com/docs/modal-with-twingate), Novita (https://www.twingate.com/docs/novita-with-twingate), RWX (https://www.twingate.com/docs/rwx-with-twingate)
- IaC/API: Terraform (https://www.twingate.com/docs/terraform-getting-started), Pulumi (https://www.twingate.com/docs/pulumi-getting-started), Admin API (https://www.twingate.com/docs/api-overview)