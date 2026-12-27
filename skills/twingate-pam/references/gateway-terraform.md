---
source: https://www.twingate.com/docs/gateway-terraform
type: docs
fetched: 2026-12-27
source_version: d9ed6671634f5d963ce0849bcffc6f836cea20396bdc5f3174f090cf231d9c84
trust: official
---

# Deploy the Gateway with Terraform

## Summary
The Twingate Terraform provider registers the Gateway using three resources: `twingate_x509_certificate_authority`, `twingate_ssh_certificate_authority`, and `twingate_gateway`. This page runs the Gateway as a Docker container on a VM and verifies it with an SSH Resource. The same registration also works for Kubernetes via the standalone Gateway Helm chart.

## Key Information
- Gateway uses two CAs: an X.509 CA (signs the Gateway's TLS cert, distributed to Clients) and an SSH CA (Gateway signs short-lived SSH user certs; SSH servers trust its public key).
- The local SSH CA in this guide is for testing only. In production, sign through HashiCorp Vault.
- The `tls` provider stores CA private keys unencrypted in Terraform state. Use an encrypted, access-restricted remote backend.
- CA names must be unique in your Twingate network.
- The Gateway TLS cert must list the address and alias of every served Resource as SANs (`dns_names` / `ip_addresses`). Add entries for each future Resource.
- The Gateway routes by the Resource address in the Client's token, so the config lists no SSH servers.

## Prerequisites
- Terraform with Twingate provider 5.2.0+ and an API key with Read & Write (Admin Console > Settings > API)
- Remote Network whose Connectors are all version 1.82.0+
- Linux VM with Docker, reachable from every Connector on port 8443
- SSH server reachable from the VM, with sudo access
- Twingate Client meeting the SSH Resource requirements

## Step-by-Step
1. Write `main.tf` with the `twingate` (`~> 5.2`) and `tls` (`~> 4.0`) providers. Define the X.509 CA, Gateway TLS key, cert request and locally signed cert, the ED25519 SSH CA key, the three Twingate registration resources, and the outputs (`gateway_tls_cert`, `gateway_tls_key`, `ssh_ca_private_key`, `ssh_ca_public_key`).
2. Set `terraform.tfvars`: `network`, `remote_network_name`, `gateway_address` (e.g. `10.0.1.20:8443`), `ssh_server_ip`, `ssh_server_alias`.
3. `export TWINGATE_API_TOKEN="<api key>"`, then `terraform init` and `terraform apply`.
4. Create a `gateway/` dir (mode 700). Write `tls.crt`, `tls.key`, and `ssh-ca.key` with `terraform output -raw <name>`.
5. Create `gateway/config.yaml` with `twingate.network`, `port: 8443`, `metricsPort: 9090`, `tls.certificates.files` (cert and key under `/etc/gateway/`), `ssh.gateway.username: gateway`, and `ssh.ca.local.privateKeyFile: /etc/gateway/ssh-ca.key`.
6. Copy the directory to the VM (e.g. rsync). Run `sudo chown -R 65532:65532 ~/gateway` and `chmod 600` on the two key files.
7. Start the container: `docker run -d --name twingate-gateway --restart always -p 8443:8443 -p 9090:9090 -v ~/gateway:/etc/gateway:ro twingate/gateway:latest --config /etc/gateway/config.yaml`. Check with `docker logs twingate-gateway`.
8. On the SSH server: `useradd -m gateway`, write the SSH CA public key to `/etc/ssh/twingate-ca.pub`, add `TrustedUserCAKeys /etc/ssh/twingate-ca.pub` in `/etc/ssh/sshd_config.d/twingate.conf`, run `sshd -t`, and reload ssh (`ssh` or `sshd` service name).
9. Add a `twingate_ssh_resource` (with `gateway_id`, `address`, `alias`, and `access_group`) and apply.
10. Sync the SSH config (Client menu: More > SSH Server Configuration > Auto-Sync, or `twingate ssh config sync` on Linux). Then `ssh gateway@prod-ssh.int`.

## Configuration Values
- `TWINGATE_API_TOKEN`: API key env var
- Gateway ports: 8443 (service), 9090 (Prometheus metrics)
- Container UID: 65532
- Helm chart Service: `<release>-gateway` on port 443

## Gotchas
- Private keys land in Terraform state in plaintext.
- Each new Resource needs a matching SAN on the Gateway TLS cert.
- Connectors must be able to reach `gateway_address`.
- Kubernetes: with Connectors in-cluster, use e.g. `prod-gateway.default.svc.cluster.local:443`. For external Connectors, expose via an internal LoadBalancer.

## Related Docs
- Privileged Access for SSH (https://www.twingate.com/docs/pam-ssh)
- Resource types (https://www.twingate.com/docs/pam-resource-types)
- Gateway TLS Management (https://www.twingate.com/docs/gateway-tls)
- Gateway High Availability (https://www.twingate.com/docs/gateway-high-availability)
- Audit Logs (https://www.twingate.com/docs/gateway-audit-logs)
- Gateway Monitoring (https://www.twingate.com/docs/gateway-monitoring)
- Gateway config reference (https://github.com/Twingate/gateway/blob/master/docs/config.reference.yaml)
- Gateway Kubernetes operator (https://www.twingate.com/docs/gateway-kubernetes-operator)