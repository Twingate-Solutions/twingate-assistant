---
source: https://github.com/Twingate-Solutions/twingate-assistant
type: github
fetched: 2026-12-20
source_version: ddf0b2a388f557034291b3c522836bd873235b48
trust: official
---

# Twingate-Solutions/twingate-assistant

## Summary
A Claude Code plugin that adds Twingate ZTNA expertise to Claude Code sessions. It provides skills (auto-loaded domain knowledge) and agents (explicitly invoked orchestrators) for architecture design, deployment on AWS, Azure, GCP, or Kubernetes, IaC generation (Terraform, Pulumi), and troubleshooting.

## Key Information
- **Skills** load automatically when relevant topics come up, or explicitly via `/twingate-assistant:<skill-name>`.
- **Skills:** `twingate-onboarding`, `twingate-architect`, `twingate-connectors`, `twingate-terraform`, `twingate-pulumi`, `twingate-kubernetes`, `twingate-pam`, `twingate-identity`, `twingate-ai-agents`, `twingate-api`, `twingate-dns-security`, `twingate-troubleshoot`.
- **Agents** (invoked by name): `twingate-se`, `aws-deployer`, `azure-deployer`, `gcp-deployer`, `deployment-reviewer` (read-only plan review), `network-designer`, `pam-deployer`.
- Each skill has a `references/` directory of summarized Twingate docs. A weekly GitHub Action refreshes them from the Twingate docs site, help center, and the `Twingate`, `Twingate-Solutions`, `Twingate-Labs`, and `Twingate-Community` GitHub orgs.
- License: Apache 2.0.

## Prerequisites
- Claude Code with plugin support.
- Whatever you have for onboarding input (optional): network diagram, screenshots, firewall/VPN exports, cloud inventory, IdP group list.

## Usage / Step-by-Step
1. Add the marketplace in Claude Code:
   `/plugin marketplace add Twingate-Solutions/twingate-assistant`
2. Install the plugin:
   `/plugin install twingate-assistant@twingate-solutions`
3. Prompt Claude, for example:
   - "Help me deploy Twingate. Here's our network diagram." (runs `twingate-onboarding`, a guided multi-session rollout)
   - "Use the twingate-se agent to help me deploy Twingate to my AWS environment."
   - "Use the twingate-se agent to document my current Twingate deployment as twingate-context.md." (commit the file so future sessions reuse it)
   - "Use the twingate-troubleshoot skill. My users can't reach a resource that was working yesterday."
   - "Use the aws-deployer agent to generate Terraform for two HA connectors in us-east-1."
4. To update, re-run the `/plugin install` command.

## Configuration Values
No env vars or CLI flags are documented. Files used:
- `twingate-deployment/deployment.yaml`: onboarding progress, saved between sessions.
- `twingate-context.md`: context file for an existing deployment (template at `docs/twingate-context-template.md`).

## Gotchas
- `deployment.yaml` contains internal network details; keep it out of public repos.
- Onboarding asks a few questions at a time and requires your approval of the design before anything is built.
- Renamed in November 2026: `twingate-idfw` is now `twingate-pam`, and `idfw-deployer` is now `pam-deployer`. Update prompts or scripts that use the old names.
- Updates are not automatic on your side; re-run `/plugin install` to pull refreshed references.

## Related Docs
- `docs/MAINTAINING.md`: forking, customizing, running the pipeline against your own docs.
- `CONTRIBUTING.md`: contributing upstream.
- `docs/twingate-context-template.md`: context file template.
- `LICENSE`