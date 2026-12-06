---
source: https://github.com/Twingate-Community/twingate-in-a-box
type: github
fetched: 2026-12-06
source_version: 9833474df8fedcd79350f6142651a7cf5ec0c3b4
trust: community
---

# Twingate in a Box

## Summary
Twingate in a Box provides two Terraform deployments that stand up a Twingate Remote Network, Connector, and Gateway as Docker containers. The Connector gives Zero Trust access to defined Resources. The Gateway adds identity-aware access to web apps (passwordless sign-in via passed-through identity) and SSH (short-lived certificates per session, no keys to manage). A Kubernetes counterpart, "Twingate in a Cluster" (`k8s/`), is a Helm chart that adds a Connector, Gateway, and demo apps to a cluster. It is a lab tool, not a production deployment.

## Key Information
- Two Terraform roots, each with its own state:
  - `docker/`: apps run in the box from its own `docker-compose.yaml`. Terraform parses `twingate.*` labels from the compose file. Apps are at `https://<service>.box.internal`. Terraform creates a bridge network that Compose joins. Best for seeing how a Gateway works on a dev machine. Includes an SSH server to try.
  - `proxy/`: fronts apps that already run elsewhere. Uses an explicit `services` map. Apps are at `https://<name>.box.internal`. Uses the host's network namespace. Best for putting a Gateway in front of a homelab.
- Both call `modules/twingate-stack`, which owns the CA, Gateway, and Connector. The only structural difference is the module's `host_network` flag.
- No inbound ports needed. The Connector dials out.
- `k8s/` (Twingate in a Cluster): a Helm chart, published as an OCI chart at `oci://ghcr.io/twingate-community/charts/twingate-in-a-cluster`. It installs the Twingate Kubernetes Operator (https://github.com/Twingate/kubernetes-operator) and its bundled Gateway chart, then describes the Connector, apps, and access as Kubernetes objects; the operator creates the matching objects in the tenant.
  - Resources: the cluster at `k8s.cluster.internal` (`kubectl` authenticated with the Twingate identity, groups mapped to cluster roles), Grafana at `https://grafana.cluster.internal` (passwordless, groups mapped to Grafana roles), and Echo at `https://echo.cluster.internal/headers` (shows identity headers and the signed token).
  - The Gateway records `kubectl exec` sessions (keystrokes and output, with the user) to its log as asciicast.

## Prerequisites
- Terraform 1.11 or later
- Docker
- Twingate API token with Read, Write, and Provision permissions
- For the quick start: Ubuntu 22.04+ (amd64 or arm64), 2 vCPU, 4 GB RAM, 20 GB disk with all services on, and outbound internet access
- For `k8s/`: a new or spare Kubernetes cluster without the Twingate operator installed (cluster-admin `kubectl` access, outbound internet, no inbound ports; `kind` or `k3d` work locally), Helm 3.8 or later, the Twingate Client, and a Remote Network named `Twingate in a Cluster` created in the Admin Console

## Usage / Step-by-Step
**Quick start (Ubuntu VM, deploys `docker/`):** the README provides an `install.sh` that is fetched from raw.githubusercontent.com and run with `sudo`, with `TG_API_TOKEN` and `TG_NETWORK` set. Review the script in the repo (`install.sh` on `main`) before running it, and follow the README's command there. The script installs Docker and Terraform if missing, places the box in `/opt/twingate-in-a-box`, creates the tenant resources, and prints app URLs and the box CA with trust commands.

**Manual:** `cd` into `docker/` or `proxy/` and follow that directory's README.

**Cloud-init:** the README shows a `runcmd` entry that runs the same installer at VM creation. Progress is logged to `/var/log/twingate-in-a-box-install.log`.

**Add or remove services:** re-run the installer with a different `TG_SERVICES`. A re-run without it keeps the current set and picks up additions to `/opt/twingate-in-a-box/docker/docker-compose.yaml`.

**Uninstall:** `sudo bash /opt/twingate-in-a-box/install.sh --uninstall`. This removes containers, the Remote Network, Resources, and other tenant objects. Docker and Terraform stay installed.

**Kubernetes (`k8s/`):**
1. Set `TG_API_TOKEN` and `TG_NETWORK` (the `<network>` in `https://<network>.us1.twingate.com`), then run `helm install twingate-in-a-cluster` with the OCI chart, `-n twingate-in-a-cluster --create-namespace`, and `--set` for `operator.twingateOperator.apiKey`, `operator.twingateOperator.network`, and `operator.gateway.twingate.network`. The network name is given twice and must match. Add `--version <version>` to pin a release. To install from a clone, run `helm dependency build k8s` and use `./k8s`.
2. Check pods and Twingate objects in the `twingate-in-a-cluster` namespace; the Connector `tiac-connector` should show Connected.
3. Unless installed with `--set tls=false`, extract the CA from the `twingate-in-a-cluster-gateway-tls` secret and trust it (macOS, Linux, and Windows commands are in the README), then restart the browser.
4. In the Twingate Client, use **Sync Kubernetes Configuration** and switch to the `twingate-twingate-in-a-cluster` context. Try `kubectl auth whoami` and allowed and denied commands.
5. Open Echo and Grafana (Grafana signs you in as Viewer).
6. Add yourself to **Twingate in a Cluster Admins**, reconnect, and the denied commands succeed and Grafana role becomes Admin.
7. As an admin, run `kubectl exec -it deploy/grafana -- bash`, then list and play back recorded sessions from the Gateway log with `jq`, and load the `.cast` file in the Admin Console session player. Recordings live only in the Gateway log and are lost when the pod is replaced (e.g. `helm upgrade`); concurrent sessions can mix. Steps 6–7 need Grafana.

**Kubernetes uninstall:** switch to the admin context, run `helm uninstall twingate-in-a-cluster -n twingate-in-a-cluster` (do this before deleting a throwaway cluster, or tenant objects are left behind). The Remote Network must be deleted by hand. On a kept cluster, also delete the namespace and Twingate CRDs, then untrust the CA.

## Configuration Values
- `TG_API_TOKEN`: Twingate API token (prompted if omitted)
- `TG_NETWORK`: Twingate network name (prompted if omitted)
- `TG_SERVICES`: comma-separated list; unset means all. Echo is always on.
  - `openwebui`: sign-in from a trusted `X-Twingate-User` header (~1 GB RAM)
  - `grafana`: sign-in from the Gateway's signed token, groups mapped to roles, plus Prometheus dashboards
  - `uptimekuma`: app with its own login, behind a friendly name
  - `ssh`: keyless SSH with session recording
  - `ittools`: app with no authentication, reachable only via Twingate
- Module flag: `host_network` (in `modules/twingate-stack`)
- Helm values (`k8s/`, set with `--set`; change later via `helm upgrade` with the same flags):
  - `operator.twingateOperator.apiKey` (required), `operator.twingateOperator.network` (required), `operator.gateway.twingate.network` (required)
  - `operator.twingateOperator.remoteNetworkName`: default `Twingate in a Cluster`
  - `apps.grafana`: default `true`; installs Grafana and Prometheus
  - `tls`: default `true`; `false` serves web apps over http with no CA to trust
  - `adminGroup`: default `Twingate in a Cluster Admins`; gets `cluster-admin` and the Grafana Admin role

## Gotchas
- Terraform state holds the CA private key, Gateway private key, and Connector tokens in plaintext. `.gitignore` covers state and `terraform.tfvars`; never commit them.
- HTTPS requires trusting the box CA, which is not name-constrained, so its key holder could sign for any domain. Remove the CA when finished.
- Cloud-init user data is readable via the instance metadata service and often in the cloud console. Use a lab-tenant token or revoke it afterward.
- Omitting `openwebui` reduces resource needs.
- `k8s/`: use a new or spare cluster. Every tenant user gets read-only access to the `twingate-in-a-cluster` namespace, and admin group members get `cluster-admin` on the whole cluster. Clusters with the Twingate Operator already installed fail installation.
- `k8s/` troubleshooting: an object with no ID usually means a token without Provision permission or a missing Remote Network (check the operator logs); a Resource missing in the Client needs a reconnect; Firefox uses its own trust store (import the CA or set `security.enterprise_roots.enabled` to `true`); a hung `helm uninstall` can be diagnosed from the `twingate-in-a-cluster-teardown` Job logs, and stuck `Terminating` objects need their finalizers cleared after deleting them in the Admin Console.
- `k8s/` is for trying Twingate out; to run the operator long term, install it directly and follow its upgrade guide.

## Related Docs
- `docker/README.md` (CA install/removal commands)
- `proxy/README.md`
- `k8s/README.md` (Twingate in a Cluster)
- `modules/twingate-stack`
- Twingate Kubernetes Operator (https://github.com/Twingate/kubernetes-operator)
- Support: GitHub issues; the Twingate Subreddit for account issues