---
source: https://www.twingate.com/docs/k8s
type: docs
fetched: 2026-12-27
source_version: 761262ed1bbc3010b8a5ba0faf1126da50de7cde7ae97d68fa92f80809778027
trust: official
---

# Kubernetes Overview

**Source:** https://www.twingate.com/docs/k8s

## Summary
This page is an index for Twingate's Kubernetes (K8s) documentation. It recommends the Twingate Kubernetes Operator for deploying Twingate and managing access on K8s. It also points to Privileged Access Management (PAM) for Kubernetes and to guides on cluster access, service access, and Helm.

## Key Information
- Twingate features can secure K8s clusters and services, and manage access within existing K8s workflows.
- **Recommended approach:** the Twingate Kubernetes Operator (https://github.com/Twingate/kubernetes-operator). It lets you define Twingate components and access authorizations in your K8s deployment, so cluster configuration and access are managed in one place.
- Operator usage instructions live in the GitHub wiki: Getting Started (https://github.com/Twingate/kubernetes-operator/wiki/Getting-Started).
- **Privileged Access for Kubernetes:** PAM routes requests to the cluster's API server through the Gateway. The Gateway forwards each request with the user's Twingate identity, so Kubernetes RBAC authorizes Twingate users and Groups.

## Prerequisites
None stated on this page. Check the linked guides for specific requirements.

## Step-by-Step
Not applicable. For the Operator, follow the Getting Started wiki.

## Configuration Values
None listed on this page.

## Gotchas
- This page is only an overview. Implementation details (CRDs, Helm values, RBAC setup) are in the linked guides and the Operator repo.
- With PAM for Kubernetes, authorization is enforced by Kubernetes RBAC against Twingate identities, so RBAC bindings must reference Twingate users and Groups.

## Related Docs
- Twingate Kubernetes Operator (https://github.com/Twingate/kubernetes-operator)
- Operator Quick Start Guide (https://github.com/Twingate/kubernetes-operator/wiki/Getting-Started)
- Privileged Access for Kubernetes (https://www.twingate.com/docs/pam-kubernetes)
- How to Securely Manage Kubernetes using kubectl (https://www.twingate.com/docs/k8s-kubectl)
- How to Route Traffic from a Kubernetes Cluster Using the Twingate Client (https://www.twingate.com/docs/k8s-cluster-access)
- How to Securely Access Private Resources in a Kubernetes Cluster (https://www.twingate.com/docs/k8s-private-services)
- How to Securely Access Publicly Exposed Resources in a Kubernetes Cluster (https://www.twingate.com/docs/k8s-public-services)
- Helm Chart (https://www.twingate.com/docs/k8s-helm-chart)