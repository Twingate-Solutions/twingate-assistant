---
source: https://www.twingate.com/docs/pam-quick-start
type: docs
fetched: 2026-12-27
source_version: a8493025b8eebd2a8d6b9fab6986519b896ce3c5e3e6812652a7b714b6008010
trust: official
---

# Privileged Access Management Quick Start

## Summary
Walks through putting a local `kind` cluster's Kubernetes API server behind the Twingate Gateway as a Kubernetes Resource, using the Twingate Kubernetes Operator and Helm. You then run `kubectl` through Twingate as your own identity, using a kubeconfig context that the Client syncs automatically. Takes about 10 minutes and needs no cloud account.

## Key Information
- The kind cluster both runs the Gateway and is the Resource it protects.
- The Helm chart installs the Operator and Gateway, and registers the API server as a Kubernetes Resource named `quick-start-cluster` (alias `quick-start-cluster.int`).
- The Gateway forwards requests with Kubernetes impersonation headers (`Impersonate-User`, `Impersonate-Group`) set to your Twingate user and Groups, so Kubernetes RBAC can authorize Twingate Groups directly.
- Request path: kubectl → Client → Connector → Gateway → API server. The `twingate-quick-start-cluster` context holds no cluster credential.

## Prerequisites
- Twingate network and admin account
- Twingate Client 2025.175 or later (macOS, Windows, Linux), signed in
- Docker, kind, Helm, kubectl

## Step-by-Step
1. **Admin Console:** Network > Remote Networks > create `pam-quick-start`. Then Settings > API > generate a key with Read, Write & Provision permissions (shown only once).
2. **Create cluster:** `kind create cluster --name pam-quick-start`
3. **Create `values.yaml`** (see Configuration Values), then install:
   `helm upgrade twop oci://ghcr.io/twingate/helmcharts/twingate-operator --install --wait -f values.yaml`
4. **Verify pods:** `kubectl get pods` shows the Operator and Gateway pods Running.
5. **Create `quick-start.yaml`** with three objects, then `kubectl apply -f quick-start.yaml`:
   - `TwingateConnector` named `quick-start-connector` (empty spec)
   - `TwingateResourceAccess` named `quick-start-access`, with resourceRef `twop-gateway-resource` and principal group `Everyone`
   - `ClusterRoleBinding` named `twingate-everyone-view`, binding ClusterRole `view` to Group `Everyone`
6. **Check grant:** `kubectl get twingateresourceaccess` should show SUCCESS `true` (may take up to a minute).
7. **Connect:** In the Client menu, More > Kubernetes Cluster Configuration > Auto-Sync. On Linux run `twingate kube config autosync on`.
8. **Test:**
   - `kubectl --context twingate-quick-start-cluster auth whoami`
   - `kubectl --context twingate-quick-start-cluster get pods -A`
9. **Clean up (in order):**
   - `kubectl delete -f quick-start.yaml`
   - `helm uninstall twop --wait`
   - `kind delete cluster --name pam-quick-start`
   - Delete the Remote Network and API key in the Admin Console.

## Configuration Values
`values.yaml`:
```yaml
twingateOperator:
  apiKey: "<api key>"
  network: "<network>"
  remoteNetworkName: "pam-quick-start"
gateway:
  enabled: true
  twingate:
    network: "<network>"
  twingateOperator:
    kubernetesResource:
      name: "quick-start-cluster"
      alias: "quick-start-cluster.int"
```
`<network>` is the subdomain of `https://<network>.twingate.com`.

## Gotchas
- The API key is displayed only once.
- The Operator creates the Resource only after the Gateway syncs to Twingate, so the access grant can take up to a minute.
- Delete the Connector and uninstall the chart before deleting the cluster, so the Operator removes the Connector, Gateway, and Resource from your network.
- Auto-Sync writes to `~/.kube/config` and keeps it updated as Resources change.
- The `view` ClusterRoleBinding gives read-only access to the Everyone group.

## Related Docs
- Resource types (https://www.twingate.com/docs/pam-resource-types)
- Architecture (https://www.twingate.com/docs/pam-architecture)
- Privileged Access for Kubernetes (https://www.twingate.com/docs/pam-kubernetes)
- Gateway (https://www.twingate.com/docs/gateway)
- Twingate Kubernetes Operator (https://github.com/Twingate/kubernetes-operator)