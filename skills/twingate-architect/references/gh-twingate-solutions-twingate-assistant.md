---
source: https://github.com/Twingate-Solutions/twingate-assistant
type: github
fetched: 2026-12-14
source_version: d4f336b0181653b47785eecb0f034b7af01d29c7
trust: official
---

# twingate-assistant

## Summary
A Claude Code plugin that gives Claude Code Twingate ZTNA expertise: architecture design, deployment playbooks, IaC generation (Terraform, Pulumi), and troubleshooting. It adds skills that load automatically on relevant topics and agents invoked by name for end-to-end workflows on AWS, Azure, GCP, or Kubernetes.

## Key Information
- Skills: `twingate-onboarding`, `twingate-architect`, `twingate-connectors`, `twingate-terraform`, `twingate-pulumi`, `twingate-kubernetes`, `twingate-pam`, `twingate-identity`, `twingate-api`, `twingate-dns-security`, `twingate-troubleshoot`.
- Agents: `twingate-se`, `aws-deployer`, `azure-deployer`, `gcp-deployer`, `deployment-reviewer` (read-only plan review), `network-designer`, `pam-deployer`.
- `twingate-onboarding` runs a guided, multi-session rollout. It accepts diagrams, screenshots, transcripts, firewall/VPN exports, cloud inventory, or IdP group lists. It proposes a design and waits for approval before building anything.
- Each skill has a `references/` directory of summarized Twingate docs, refreshed weekly by a GitHub Action from the Twingate docs site, help center, and the public Twingate, Twingate-Solutions, Twingate-Labs, and Twingate-Community GitHub orgs.
- License: Apache 2.0.

## Prerequisites
- Claude Code with plugin support.

## Usage / Step-by-Step
1. Add the marketplace: `/plugin marketplace add Twingate-Solutions/twingate-assistant`
2. Install: `/plugin install twingate-assistant@twingate-solutions`
3. Start a session and prompt, for example:
   - `Help me deploy Twingate. Here's our network diagram.`
   - `Use the twingate-se agent to help me deploy Twingate to my AWS environment.`
   - `Use the twingate-troubleshoot skill. My users can't reach a resource that was working yesterday.`
   - `Use the aws-deployer agent to generate Terraform for two HA connectors in us-east-1.`
4. For an existing deployment, ask the `twingate-se` agent to document it as `twingate-context.md` and commit the file so future sessions pick it up. A template is at `docs/twingate-context-template.md`.
5. To update, re-run the `/plugin install` command.

## Configuration Values
No environment variables or CLI flags are documented. Files used:
- `twingate-deployment/deployment.yaml`: onboarding progress, so work can resume in later sessions.
- `twingate-context.md`: context file for an existing deployment.

## Gotchas
- `deployment.yaml` contains internal network details; keep it out of public repos.
- Renamed in November 2026: the `twingate-idfw` skill is now `twingate-pam`, and the `idfw-deployer` agent is now `pam-deployer`. Update prompts or scripts that use the old names.
- Skills can also be invoked explicitly with `/skill <name>`.
- Agents are not auto-invoked; call them by name.

## Related Docs
- `docs/MAINTAINING.md`: forking, customizing, running the pipeline against your own docs.
- `CONTRIBUTING.md`: contributing upstream.
- `docs/twingate-context-template.md`: context file template.
- `LICENSE`.