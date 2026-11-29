---
source: https://github.com/Twingate/kubernetes-operator
type: github
fetched: 2026-11-29
source_version: 290758eec4671440a4b5bb4e96c2133f73ba9110
trust: official
---

# Twingate Kubernetes Operator

## Summary
A custom Kubernetes controller that automates and manages Twingate resources from within a Kubernetes cluster, using Kubernetes assets (CRDs) to configure Twingate. It integrates Kubernetes clusters with the Twingate Zero Trust Network. The project is open source and is installed via a Helm chart.

## Key Information
- Chart published to OCI repository `oci://ghcr.io/twingate/helmcharts/twingate-operator` (recommended install method).
- Chart source is also in `./deploy/twingate-operator` in the repo.
- Docker images are on Docker Hub (`twingate/kubernetes-operator`).
- Latest release adds the ability to set the `TwingateGateway` address explicitly (PR #1243), speeds up integration tests by 42%, and bumps the bundled gateway from 2.0.1 to 2.1.0, plus dependency updates.
- The latest release contains CRD changes.

## Prerequisites
- Kubernetes cluster (1.16+).
- Twingate account and resources (Gateways, Networks, Applications, etc.).
- A `Remote Network` for the cluster with connectors deployed (the README points to the Twingate Helm charts repo: https://github.com/Twingate/helm-charts).
- Twingate API token with `Read/Write/Provision` permissions, generated in the Twingate Admin Console.

## Usage / Step-by-Step
**Helm via OCI:**
1. Create a custom `values.yaml` (start from the default values file: https://github.com/Twingate/kubernetes-operator/blob/main/deploy/twingate-operator/values.yaml).
2. Edit the settings, specifically `twingateOperator`.
3. Deploy (add `-n [namespace]` for a specific namespace):
   `helm upgrade twop oci://ghcr.io/twingate/helmcharts/twingate-operator --install --wait -f ./values.yaml`

**Helm from a cloned repo:**
1. Clone the repository.
2. Copy `./deploy/twingate-operator/values.yaml` to `./deploy/twingate-operator/values.local.yaml`.
3. Edit `twingateOperator` in that file.
4. Run `helm upgrade twop ./deploy/twingate-operator --install --wait -f ./deploy/twingate-operator/values.local.yaml`.

## Configuration Values
- `twingateOperator` section in `values.yaml`: the primary settings to edit (the source does not list individual keys).
- Helm release name used in examples: `twop`.

## Gotchas
- With Helm v3, CRDs created by this chart are not updated by default and must be updated manually on upgrade. The latest release has CRD changes, so update the CRDs (see "Upgrading Chart" in the README).
- The API token needs `Read/Write/Provision` permissions.

## Related Docs
- Wiki (https://github.com/Twingate/kubernetes-operator/wiki)
- Getting Started (https://github.com/Twingate/kubernetes-operator/wiki/Getting-Started)
- API Reference (https://github.com/Twingate/kubernetes-operator/wiki/API-Reference)
- Helm Documentation on CRDs (https://helm.sh/docs/chart_best_practices/custom_resource_definitions)
- helm upgrade (https://helm.sh/docs/helm/helm_upgrade/)
- Twingate forum (https://forum.twingate.com/) and support tickets (https://help.twingate.com/)
- CHANGELOG (./CHANGELOG.md) and developer guide (./DEVELOPER.md) in the repo