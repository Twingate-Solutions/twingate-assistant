---
source: https://www.twingate.com/docs/pam-guides
type: docs
fetched: 2026-12-27
source_version: aecde974c8d9b5305c9d932c85bf3cf3f65d3c9eb44b156dc58aa46ff3159003
trust: official
---

# Page Title
Privileged Access Management Guides

# Summary
Index page for end-to-end Twingate Privileged Access Management (PAM) walkthroughs. It links to two guides: sandboxing AI agents and giving CI/CD pipelines access to private infrastructure. Both use a Twingate Client in headless mode with a Service Account.

# Key Information
- **Sandbox AI agents**: Gives AI agents access to private infrastructure through a headless Twingate Client and a Service Account. The agent's environment holds no credential for the Resource and has no network path to it. The pattern applies to every resource type. The guide uses Kubernetes as its worked example.
- **CI/CD pipelines**: Gives CI/CD jobs access to private infrastructure through a headless Twingate Client and a Service Account. The pipeline needs no cluster credential or cloud CLI. The guide uses GitHub Actions deploying to Kubernetes as its worked example.
- Shared pattern: headless Client + Service Account, with access brokered by Twingate rather than by credentials or network reachability in the workload's environment.
- The page was last updated 1 day ago, per the source.

# Prerequisites
The index page does not list any. Based on the guides' descriptions, expect to need:
- A Twingate account with Resources defined (Kubernetes in the worked examples)
- A Service Account
- A host that can run the Twingate Client in headless mode (an agent environment or a CI runner)

Confirm the exact requirements in each guide.

# Step-by-Step
Not applicable. This page is an index. The steps are in the individual guides.

# Configuration Values
None on this page. The source gives no env vars, CLI flags, or API parameters.

# Gotchas
- The Kubernetes examples are illustrative. The AI agent sandboxing pattern is stated to apply to all resource types.
- The CI/CD guide is specific to GitHub Actions in its worked example. Adapt the steps for other CI systems.
- The index gives no implementation detail, so read the linked guides before building anything.

# Related Docs
- Sandbox AI Agents (https://www.twingate.com/docs/pam-sandbox-ai-agents)
- CI/CD Pipelines (https://www.twingate.com/docs/pam-cicd-pipelines)