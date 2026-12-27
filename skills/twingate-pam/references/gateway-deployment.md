---
source: https://www.twingate.com/docs/gateway-deployment
type: docs
fetched: 2026-12-27
source_version: cff5081aec37036246f96bd9ce7623a215fcc58cc4b0d230bbcdafa93a4a9936
trust: official
---

# Gateway Deployment

## Summary
This page describes how to manage the Twingate Gateway as infrastructure as code, so the Gateway, its certificate authority, and its Resources are created, changed, and removed through a reviewed workflow. There are two methods, chosen by where the Gateway runs: the Kubernetes Operator or Terraform.

## Key Information
- **Kubernetes Operator** (recommended if you run Kubernetes clusters):
  - Installs the Gateway into an existing cluster using Helm.
  - Can also deploy Connectors in the cluster.
  - Existing Connectors, such as those on VMs managed with Terraform, can keep running where they are.
  - Docs: Kubernetes Operator (https://www.twingate.com/docs/gateway-kubernetes-operator)
- **Terraform** (recommended if you don't run Kubernetes):
  - Runs the Gateway as a Docker container on a VM in any cloud.
  - The Gateway and its Resources are managed by the Twingate Terraform provider.
  - Docs: Terraform (https://www.twingate.com/docs/gateway-terraform)
- The Gateway, its certificate authority, and its Resources are all managed as code under either method.

## Prerequisites
- Read the Gateway overview sections before deploying:
  - Gateways and Remote Networks (https://www.twingate.com/docs/gateway#gateways-and-remote-networks)
  - Location and network access (https://www.twingate.com/docs/gateway#location-and-network-access)
- For the Operator path: an existing Kubernetes cluster and Helm.
- For the Terraform path: a VM in any cloud with Docker, and the Twingate Terraform provider.

## Step-by-Step
This page is a decision guide only; it contains no deployment steps. Pick a method:
1. Running Kubernetes? Follow the Kubernetes Operator guide.
2. Not running Kubernetes? Follow the Terraform guide.

## Configuration Values
None on this page. See the method-specific pages for Helm values, provider settings, and container configuration.

## Gotchas
- Choose the method based on where the Gateway runs, not on where your existing Connectors run. Connectors on Terraform-managed VMs do not need to move when you adopt the Operator.
- Review the Gateway overview on Remote Networks and network access placement before deploying, since location affects what the Gateway can reach.

## Related Docs
- Kubernetes Operator (https://www.twingate.com/docs/gateway-kubernetes-operator)
- Terraform (https://www.twingate.com/docs/gateway-terraform)
- Gateway overview: Gateways and Remote Networks (https://www.twingate.com/docs/gateway#gateways-and-remote-networks)
- Gateway overview: Location and network access (https://www.twingate.com/docs/gateway#location-and-network-access)