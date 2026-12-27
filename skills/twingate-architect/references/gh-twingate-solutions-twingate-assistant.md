---
source: https://github.com/Twingate-Solutions/twingate-assistant
type: github
fetched: 2026-12-27
source_version: d77e127f62c8e3a4e41f5565239a92f12d77e841
trust: official
---

# Twingate-Solutions/twingate-assistant

## Summary
A Claude Code plugin that adds Twingate ZTNA expertise to Claude Code sessions. It provides skills (auto-loaded domain knowledge) and agents (explicitly invoked orchestrators) for architecture design, deployment on AWS, Azure, GCP, or Kubernetes, IaC generation (Terraform, Pulumi), and troubleshooting.

## Key Information
- **Skills** load automatically when relevant topics appear, or can be invoked with `/twingate-assistant:<skill-name>`.
- **Skills:** `twingate-onboarding`, `twingate-architect`, `twingate-connectors`, `twingate-terraform`, `twingate-pulumi`, `twingate-kubernetes`, `twingate-pam`, `twingate-identity`, `twingate-ai-agents`, `twingate-api`, `twingate-dns-security`, `twingate-troubleshoot`.
- **Agents** are invoked by name: `twingate-se`, `aws-deployer`, `azure-deployer`, `gcp-deployer`, `deployment-reviewer` (read-only plan review), `network-designer`, `pam-deployer`.
- `twingate-onboarding` runs a guided, multi-session rollout. It accepts diagrams, screenshots, transcripts, firewall/VPN exports, cloud inventory, or IdP group lists. It proposes a design and waits for approval before building anything.
- Each skill has a `references/` directory of summarized Twingate docs, refreshed weekly by a GitHub Action from the Twingate docs site, help center, and the public Twingate, Twingate-Solutions, Twingate-Labs, and Twingate-Community GitHub orgs.
- License: Apache 2.0.

## Prerequisites
- Claude Code with plugin support.

## Usage / Step-by-Step
1. Add the marketplace: `/plugin marketplace add Twingate-Solutions/twingate-assistant`
2. Install: `/plugin install twingate-assistant@twingate-solutions`
3. Prompt Claude Code, for example:
   - `Help me deploy Twingate. Here's our network diagram.`
   - `Use the twingate-se agent to help me deploy Twingate to my AWS environment.`
   - `Use the twingate-troubleshoot skill. My users can't reach a resource that was working yesterday.`
   - `Use the aws-deployer agent to generate Terraform for two HA connectors in us-east-1.`
4. To document an existing deployment, ask: `Use the twingate-se agent to document my current Twingate deployment as twingate-context.md.` Commit the file so future sessions pick it up.
5. To update the plugin, re-run the `/plugin install` command.

## Configuration Values
- No env vars or CLI flags are documented.
- `twingate-deployment/deployment.yaml`: saved onboarding progress, used to resume across sessions.
- `twingate-context.md`: context file describing an existing deployment. Template at `docs/twingate-context-template.md`.

## Gotchas
- `deployment.yaml` contains internal network details. Keep it out of public repos.
- Renamed in November 2026: `twingate-idfw` is now `twingate-pam`, and `idfw-deployer` is now `pam-deployer`. Update prompts or scripts that use the old names.
- Updates are not automatic on your side. Re-run `/plugin install` to pull the latest references.

## Related Docs
- `docs/twingate-context-template.md`: context file template
- `docs/MAINTAINING.md`: forking, customizing, and running the pipeline against your own docs
- `CONTRIBUTING.md`: contributing upstream
- `LICENSE`: Apache 2.0