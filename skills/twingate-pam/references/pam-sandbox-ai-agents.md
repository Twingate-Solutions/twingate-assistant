---
source: https://www.twingate.com/docs/pam-sandbox-ai-agents
type: docs
fetched: 2026-12-27
source_version: a3958d4db17e8b5f8083344ecb3445ca4494d7e3b4d4ea7020ea79d9de99418a
trust: official
---

# Page Title
Sandbox AI Agents (Twingate PAM)

## Summary
Describes how to give AI agents access to private infrastructure through the Twingate Gateway without handing them Resource credentials or direct network access. The example uses Kubernetes with two agents: a read-only agent and an elevated agent that can delete pods and scale deployments. Authorization is enforced outside the agent's environment via Service Accounts and Kubernetes RBAC.

## Key Information
- The agent host runs a Twingate Client in headless mode with a Service Key. The Gateway authenticates to the Resource for the agent.
- The Gateway injects the identity: Username = Service Key ID; Groups = Service Account name, Service Account ID, `twingate:service-accounts`, `twingate:authenticated` (plus Kubernetes' `system:authenticated`).
- Bind RBAC to the Service Account name (Group subject), not the Service Key, so key rotation doesn't change access.
- The Gateway logs each request on your infrastructure, attributed to the Service Key ID.
- The pattern applies to all PAM resource types.

## Prerequisites
- Gateway, at least one Connector (1.82.0+), and a Kubernetes Resource managed by Terraform or the Kubernetes Operator
- Kubernetes API server with no public endpoint (Kubernetes 1.31+, `kubectl`)
- Twingate Client 2025.175+ in headless mode on each agent host
- Twingate Terraform provider 5.3.0+
- Cluster admin access to create RBAC objects

## Step-by-Step
1. **Isolate the agent host:** no alternate route to the API server (VPC, peering, VPN), no cloud identity with cluster permissions, no leftover kubeconfigs or cloud CLI credentials.
2. **Create Service Accounts and keys** (Terraform `twingate_service_account`, `twingate_service_account_key`): `agent-readonly`, `agent-platform`. The key's `token` is the Service Key JSON.
3. **Grant access to the cluster:** Terraform `access_service` block on `twingate_kubernetes_resource`, or Operator `TwingateResourceAccess` CRs using `principalId`.
4. **Configure RBAC:** ClusterRole `agent-reader` (get/list/watch on pods, pods/log, services, namespaces, deployments, replicasets) and ClusterRole `agent-operator` (read plus delete pods, get/patch/update `deployments/scale`). Bind `agent-readonly` via ClusterRoleBinding and `agent-platform` via per-namespace RoleBinding.
5. **Configure agent hosts:**
   - `sudo twingate setup --headless /path/to/service_key.json`
   - `sudo twingate start`
   - `twingate status`
   - As the agent user: `twingate kube config sync`, then `kubectl config use-context <context>`
6. **Verify:** `kubectl auth whoami`, `kubectl auth can-i --list`, and `--dry-run=server` delete tests. Out-of-namespace deletes, creating a cluster-admin binding, and `can-i create clusterrolebindings` should all fail or return `no`.

## Configuration Values
- Operator CR: `TwingateResourceAccess` (`twingate.com/v1beta`) with `spec.resourceRef.name` and `spec.principalId`
- Terraform: `access_service { service_account_id = ... }`
- Gateway audit output: `stderr` (default), `stdout`, or file

## Gotchas
- The Gateway only controls traffic through Twingate; other network or cloud IAM paths must be closed separately.
- Never grant `bind` or `escalate` verbs on `rbac.authorization.k8s.io`. They would allow privilege escalation.
- Renaming a Service Account changes which RBAC binding applies. Use names not already used as RBAC subjects.
- Bindings on `twingate:authenticated` or `twingate:service-accounts` apply to agents too.
- Use `principalId`, not `principalExternalRef`; Service Account names aren't unique.
- `kube config sync` doesn't set the current context; otherwise `kubectl` falls back to `localhost:8080`. The kubeconfig token is the placeholder `void`.
- The read-only ClusterRoleBinding can read Gateway pod logs, which may contain audit events and session recordings. Write logs to files or use RoleBindings in other namespaces.
- Secure Service Keys (secrets manager, file permissions, rotation). Anyone holding the key gets the agent's access.
- Revoking a Service Key is permanent and affects all Resources for that key. Removing the Service Account's Resource access cuts all its keys off from that cluster only.

## Related Docs
- Gateway (https://www.twingate.com/docs/gateway)
- Resource types (https://www.twingate.com/docs/pam-resource-types)
- Create a Kubernetes Resource (https://www.twingate.com/docs/pam-kubernetes#create-a-kubernetes-resource)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- How Service Accounts Work (https://www.twingate.com/docs/service-accounts-guide)
- Export Audit Logs (https://www.twingate.com/docs/gateway-audit-logs-export)
- CI/CD Pipelines (https://www.twingate.com/docs/pam-cicd-pipelines)