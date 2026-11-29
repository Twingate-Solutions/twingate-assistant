---
source: https://github.com/Twingate-Solutions/twingate-assistant
type: github
fetched: 2026-11-29
source_version: fb2225e6cbc382746567d3109cef5781a66f2107
trust: official
---

# twingate-assistant

## Summary
A Claude Code plugin that adds Twingate ZTNA expertise to Claude Code sessions. It provides skills (auto-loaded topic knowledge) and agents (explicitly invoked orchestrators) for architecture design, deployment guidance, IaC generation (Terraform/Pulumi), and troubleshooting on AWS, Azure, GCP, and Kubernetes.

## Key Information
- **Skills** load automatically when relevant topics come up, or can be invoked with `/skill <name>`.
  - `twingate-onboarding`, `twingate-architect`, `twingate-connectors`, `twingate-terraform`, `twingate-pulumi`, `twingate-kubernetes`, `twingate-pam`, `twingate-identity`, `twingate-api`, `twingate-dns-security`, `twingate-troubleshoot`.
- **Agents** are invoked by name:
  - `twingate-se`: environment assessment, network design, end-to-end deployment.
  - `aws-deployer`, `azure-deployer`, `gcp-deployer`: cloud-specific connector deployment.
  - `deployment-reviewer`: read-only review of a plan before anything is built.
  - `network-designer`: plan resource strategy and security tiers before writing IaC.
  - `pam-deployer`: Twingate Gateway (SSH with short-lived certificates, identity-aware kubectl, web-app identity injection).
- Each skill has a `references/` directory of summarized Twingate docs, refreshed weekly by a GitHub Action from the Twingate docs site, help center, and public Twingate-related GitHub orgs.
- License: Apache 2.0.

## Prerequisites
- Claude Code with plugin support.

## Usage / Step-by-Step
1. Add the marketplace: `/plugin marketplace add Twingate-Solutions/twingate-assistant`
2. Install: `/plugin install twingate-assistant@twingate-solutions`
3. Prompt Claude Code, for example:
   - `Help me deploy Twingate. Here's our network diagram.` (runs `twingate-onboarding`, a guided multi-session rollout)
   - `Use the twingate-se agent to help me deploy Twingate to my AWS environment.`
   - `Use the twingate-se agent to document my current Twingate deployment as twingate-context.md.` (commit the file so future sessions skip re-asking)
   - `Use the twingate-troubleshoot skill. My users can't reach a resource that was working yesterday.`
   - `Use the aws-deployer agent to generate Terraform for two HA connectors in us-east-1.`
4. To update, re-run the `/plugin install` command.

## Configuration Values
- No env vars or CLI flags documented.
- `twingate-deployment/deployment.yaml`: onboarding progress file, used to resume across sessions.
- `twingate-context.md`: optional context file describing an existing deployment. Template at `docs/twingate-context-template.md`.

## Gotchas
- `deployment.yaml` contains internal network details; keep it out of public repos.
- Onboarding asks a few questions at a time and requires your approval of the design before building anything.
- Renamed in November 2026: `twingate-idfw` is now `twingate-pam`, and `idfw-deployer` is now `pam-deployer`. Update prompts or scripts that use the old names.

## Related Docs
- `docs/MAINTAINING.md`: forking, customizing, and running the pipeline against your own docs.
- `CONTRIBUTING.md`: contributing upstream.
- `docs/twingate-context-template.md`: context file template.
- LICENSE