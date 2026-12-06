---
source: https://github.com/Twingate/kubernetes-operator
type: github
fetched: 2026-12-06
source_version: a3a9c2ffade53748d7a7f7fc23a0c884676c2bc2
trust: official
---

# Twingate Kubernetes Operator

## Summary
A custom Kubernetes controller (operator) that configures and manages Twingate resources using Kubernetes assets. It integrates Kubernetes clusters with the Twingate Zero Trust Network. The operator is installed via a Helm chart.

## Key Information
- Open-source operator; images are published on Docker Hub (`twingate/kubernetes-operator`).
- Helm chart is published to the OCI repository `oci://ghcr.io/twingate/helmcharts/twingate-operator`.
- Chart source lives in `./deploy/twingate-operator`.
- Latest release adds the ability to set the `TwingateGateway` address explicitly (PR #1243), cuts integration test runtime by 42%, and includes a bump of gateway from 2.0.1 to 2.1.0 plus many dependency updates.
- The latest release contains CRD changes, so CRDs must be updated manually.
- Docs: Wiki, Getting Started, API Reference (see Related Docs).

## Prerequisites
- Kubernetes cluster (1.16+).
- Twingate account and resources (Gateways, Networks, Applications, etc.).
- A Twingate `Remote Network` for the cluster, with connectors deployed (the Twingate Helm charts repo can be used).
- Twingate API token with `Read/Write/Provision` permissions, generated in the Twingate Admin Console.

## Usage / Step-by-Step

**Helm via OCI (recommended)**
1. Create a custom `values.yaml`, starting from the default values file in `deploy/twingate-operator/values.yaml`.
2. Edit the settings, specifically `twingateOperator`.
3. Deploy (add `-n [namespace]` for a specific namespace):
```bash
helm upgrade twop oci://ghcr.io/twingate/helmcharts/twingate-operator --install --wait -f ./values.yaml
```

**Helm from a cloned repo**
1. Clone the repository.
2. Copy the defaults: `cp ./deploy/twingate-operator/values.yaml ./deploy/twingate-operator/values.local.yaml`
3. Edit `twingateOperator` in `values.local.yaml`.
4. Deploy:
```bash
helm upgrade twop ./deploy/twingate-operator --install --wait -f ./deploy/twingate-operator/values.local.yaml
```

## Configuration Values
- `twingateOperator`: the main section of `values.yaml` to edit. The README does not list its individual keys; see the default `values.yaml`.
- Helm release name used in examples: `twop`.
- `-n [namespace]`: optional install namespace.

## Gotchas
- With Helm v3, CRDs created by the chart are not updated on upgrade. Update them manually, especially for releases with CRD changes like the latest one.
- The API token needs `Read/Write/Provision` permissions.

## Related Docs
- Wiki (https://github.com/Twingate/kubernetes-operator/wiki)
- Getting Started (https://github.com/Twingate/kubernetes-operator/wiki/Getting-Started)
- API Reference (https://github.com/Twingate/kubernetes-operator/wiki/API-Reference)
- Twingate Helm charts (https://github.com/Twingate/helm-charts)
- Helm documentation on CRDs (https://helm.sh/docs/chart_best_practices/custom_resource_definitions)
- helm upgrade (https://helm.sh/docs/helm/helm_upgrade/)
- Twingate forum (https://forum.twingate.com/)
- Twingate support (https://help.twingate.com/)
- CHANGELOG (./CHANGELOG.md) and developer guide (./DEVELOPER.md)