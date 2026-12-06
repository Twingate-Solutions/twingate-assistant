---
source: https://github.com/Twingate-Solutions/twingate-assistant
type: github
fetched: 2026-12-06
source_version: 0baeeb57e9b0b50b948d02275aa62e8fe1fac2fd
trust: official
---

# twingate-assistant

## Summary
A Claude Code plugin that adds Twingate ZTNA expertise to Claude Code sessions. It provides skills (auto-loaded domain knowledge) and agents (explicitly invoked workflows) for architecture design, deployment playbooks, IaC generation (Terraform, Pulumi), and troubleshooting on AWS, Azure, GCP, and Kubernetes.

## Key Information
- **Skills** load automatically when relevant topics appear, or via `/skill <name>`. Available: `twingate-onboarding`, `twingate-architect`, `twingate-connectors`, `twingate-terraform`, `twingate-pulumi`, `twingate-kubernetes`, `twingate-pam`, `twingate-identity`, `twingate-api`, `twingate-dns-security`, `twingate-troubleshoot`.
- **Agents** are invoked by name: `twingate-se`, `aws-deployer`, `azure-deployer`, `gcp-deployer`, `deployment-reviewer` (read-only plan review), `network-designer`, `pam-deployer`.
- `twingate-onboarding` runs a guided multi-session rollout. It accepts diagrams, screenshots, transcripts, firewall/VPN exports, cloud inventory, or IdP group lists, and asks for approval before building anything. It can output a task list or perform the build via API, Python, or Terraform.
- Each skill has a `references/` directory of summarized Twingate docs, refreshed weekly by a GitHub Action from the Twingate docs site, help center, and the public Twingate, Twingate-Solutions, Twingate-Labs, and Twingate-Community GitHub orgs.
- License: Apache 2.0.

## Prerequisites
- Claude Code.

## Usage / Step-by-Step
1. Add the marketplace: `/plugin marketplace add Twingate-Solutions/twingate-assistant`
2. Install: `/plugin install twingate-assistant@twingate-solutions`
3. Start a session and prompt, for example:
   - `Help me deploy Twingate. Here's our network diagram.`
   - `Use the twingate-se agent to help me deploy Twingate to my AWS environment.`
   - `Use the twingate-troubleshoot skill. My users can't reach a resource that was working yesterday.`
   - `Use the aws-deployer agent to generate Terraform for two HA connectors in us-east-1.`
4. For an existing deployment, ask the `twingate-se` agent to document it as `twingate-context.md` and commit the file so future sessions skip re-asking.
5. To update, re-run the `/plugin install` command.

## Configuration Values
No env vars or CLI flags documented. Files used:
- `twingate-deployment/deployment.yaml` — onboarding progress state.
- `twingate-context.md` — existing-deployment context file (template at `docs/twingate-context-template.md`).

## Gotchas
- `twingate-deployment/deployment.yaml` contains internal network details; keep it out of public repos.
- Renamed in November 2026: `twingate-idfw` skill is now `twingate-pam`, and `idfw-deployer` agent is now `pam-deployer`. Update prompts or scripts using the old names.
- Agents must be invoked explicitly by name; only skills auto-activate.

## Related Docs
- `docs/MAINTAINING.md` — forking, customizing, running the pipeline against your own docs
- `CONTRIBUTING.md` — contributing upstream
- `docs/twingate-context-template.md` — context file template
- LICENSE