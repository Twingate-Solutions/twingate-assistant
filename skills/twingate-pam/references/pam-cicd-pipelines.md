---
source: https://www.twingate.com/docs/pam-cicd-pipelines
type: docs
fetched: 2026-12-27
source_version: 39060c821b46e1198a09a0cdb09a3d97fbbf9ec037da50ea90d39bd7f71772fb
trust: official
---

# CI/CD Pipelines (Twingate Privileged Access Management)

## Summary
CI/CD jobs can deploy to private infrastructure using a Twingate Service Key instead of stored cluster credentials. The job runs a headless Twingate Client, reaches the API server only through the Connector and Gateway, and Kubernetes RBAC limits it to allowed actions. The worked example is a GitHub Actions job deploying to one Kubernetes namespace.

## Key Information
- The Gateway sends the Service Account's identity to the API server: Username = Service Key ID; Groups = Service Account name (e.g. `ci-deploy`), Service Account ID, `twingate:service-accounts`, `twingate:authenticated`.
- Bind RBAC to the Service Account **name**, not the Key ID, so bindings survive key rotation. Renaming the account requires updating RBAC subjects.
- The synced kubeconfig contains no credential (token is placeholder `void`). Contexts are named `twingate-<resource-name>`, and sync does not set the current context.
- The Gateway logs each API request, attributed to the Service Key ID.
- The pattern applies to all resource types (Kubernetes, Web Apps/HTTP APIs, SSH).

## Prerequisites
- Gateway, at least one Connector, and a Kubernetes Resource (Terraform or Kubernetes Operator).
- Client and Connectors that meet the Kubernetes requirements.
- Twingate Terraform provider 5.3.0+.
- Cluster admin access to create RBAC objects.
- A CI runner that can install the Linux Client and run it with `sudo` (GitHub-hosted `ubuntu-latest` works).

## Step-by-Step
1. **Create Service Account and Key** (Terraform): `twingate_service_account` (`name = "ci-deploy"`) and `twingate_service_account_key` (`service_account_id`, `name`). Output the key's `token` (sensitive) and store it as the GitHub secret `SERVICE_KEY`.
2. **Grant access**:
   - Terraform: add an `access_service { service_account_id = ... }` block to `twingate_kubernetes_resource`.
   - Operator: create a `TwingateResourceAccess` (apiVersion `twingate.com/v1beta`) with `resourceRef.name` and `principalId` set to the Service Account ID.
3. **Configure RBAC**: create a namespaced `Role` (e.g. configmaps, services, deployments with get/list/watch/create/update/patch) and a `RoleBinding` with a `Group` subject named after the Service Account.
4. **Pipeline steps**: `actions/checkout`, then `twingate/github-action@v1` with `service-key: ${{ secrets.SERVICE_KEY }}`, then `twingate kube config sync` and `kubectl config use-context twingate-<resource-name>`, then `kubectl apply -n <app-namespace> -f k8s/`. Helm and other kubeconfig-based tools use the selected context.

## Configuration Values
- Secret: `SERVICE_KEY`
- Action input: `service-key`
- Commands: `twingate kube config sync`, `twingate ssh config sync`, `twingate status`, `twingate resources`, `kubectl auth whoami`
- SSH: `ssh <ssh.gateway.username>@<resource-alias>` (short-lived Gateway-signed certificate, no SSH key held)

## Gotchas
- Use `principalId`, not `principalExternalRef`: Service Account names aren't unique and a name reference resolves to the first match.
- The Role grants no RBAC access, but a created Deployment can run as any ServiceAccount and mount any Secret in the namespace. Deploy to a namespace with limited ServiceAccounts/Secrets and enforce the `baseline` Pod Security Standard.
- Sync hangs or prints `not connected` / `Twingate Client: Status: Offline`: run `twingate status` and `journalctl -u twingate`.
- Sync succeeds but writes no contexts: the Service Account lacks access to the Resource (check `twingate resources`).
- `kubectl` can't connect: confirm a Connector in the Remote Network is online and that versions meet requirements.
- `Forbidden`: run `kubectl auth whoami` and check that the Groups list includes the RoleBinding subject.
- Use a separate Service Key per repository/environment so revoking one doesn't stop others.

## Revocation
- Revoke the Service Key (exposed key): only that key's jobs lose access. Issue a new key and update `SERVICE_KEY`.
- Remove the Service Account's Resource access: cuts off all its keys (e.g. during an incident).

## Related Docs
- Gateway (https://www.twingate.com/docs/gateway)
- Resource types (https://www.twingate.com/docs/pam-resource-types)
- Privileged Access for Kubernetes (https://www.twingate.com/docs/pam-kubernetes)
- CI/CD Configuration (https://www.twingate.com/docs/example-cicd-configurations)
- Audit Logs (https://www.twingate.com/docs/gateway-audit-logs)
- Privileged Access for Web Apps and HTTP APIs (https://www.twingate.com/docs/pam-web-apps)
- Privileged Access for SSH (https://www.twingate.com/docs/pam-ssh)
- Sandbox AI Agents (https://www.twingate.com/docs/pam-sandbox-ai-agents)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Create a New Service (https://www.twingate.com/docs/services#create-a-new-service)