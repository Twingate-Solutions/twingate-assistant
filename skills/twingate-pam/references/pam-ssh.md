---
source: https://www.twingate.com/docs/pam-ssh
type: docs
fetched: 2026-12-27
source_version: 1a184bf09d1dfb75fb64bfc782b579e8417543feaa2a9e26d9905ee1f393321f
trust: official
---

# Privileged Access for SSH

## Summary
An SSH Resource is an SSH server reached through the Twingate Gateway. Users and Service Accounts connect with standard `ssh`, and the Gateway authenticates to the server with a short-lived SSH certificate. This removes SSH key distribution and bastion hosts, and attributes every session, command, and port forward to a Twingate identity.

## Key Information
- Gateway runs two SSH connections (client→Gateway, Gateway→server). An SSH CA establishes trust on each.
- Gateway host certificate: valid 24h by default, re-signed automatically. The Client writes the CA public key to `~/.ssh/known_hosts` as a `@cert-authority *` line.
- Gateway user certificate: 5 min default, issued for `ssh.gateway.username`, allows PTY, port forwarding, user rc. Open sessions survive certificate expiry.
- Revoking access or expiring a JIT grant closes open SSH sessions.
- Interactive shell sessions are recorded. Remote command output, file transfers, and port-forwarded traffic are not recorded, but each gets an audit log entry.
- CA options: **Vault** (`ssh.ca.vault`, production) or **Local** (`ssh.ca.local`, testing only; unencrypted key, no server host cert verification, trust-on-first-use in memory).

## Prerequisites
- Connector 1.82.0+ on every Connector in the Remote Network
- Client: macOS 2026.85+, Windows 2026.90+, Linux 2026.22+ (no iOS/Android)
- Gateway with SSH enabled (`ssh.enabled: true` in Helm chart, or `ssh` section in config file) and an SSH CA
- Twingate Terraform provider 5.2.0+ (Kubernetes Operator does not support SSH Resources)
- OpenSSH server on each target (Windows Server with OpenSSH supported)

## Step-by-Step
1. **Configure CA** in `ssh.ca`. Register the `gatewayHostCA` public key with Twingate via `twingate_ssh_certificate_authority`, referenced by `ssh_ca_id` on `twingate_gateway`.
2. **Server setup**: create the account named in `ssh.gateway.username` (e.g. `sudo useradd -m gateway`). Write the `gatewayUserCA` public key to `/etc/ssh/twingate-ca.pub`. Add `TrustedUserCAKeys /etc/ssh/twingate-ca.pub` to `/etc/ssh/sshd_config.d/twingate.conf`. Run `sudo sshd -t` and reload ssh (or sshd).
3. **Vault only**: sign each server host key on the `upstreamHostCA` mount with the Resource address host as principal. Add `HostCertificate /etc/ssh/ssh_host_ed25519_key-cert.pub` to the config, reload, and re-sign before expiry.
4. **Create the Resource** with `twingate_ssh_resource` (`name`, `address`, `alias`, `remote_network_id`, `gateway_id`, `access_group`). Optional `access_policy` for access requests or usage-based auto-lock. Add address and alias to the Gateway TLS certificate.
5. **Sync SSH config**: macOS/Windows use More > SSH Server Configuration > Auto-Sync. Linux: `twingate ssh config autosync on` (or `twingate ssh config sync` for one-time).
6. **Connect**: `ssh gateway@prod-ssh.int` (also sftp, rsync, `ssh -L`/`-R`).

## Configuration Values
- `ssh.enabled`, `ssh.gateway.username`
- `ssh.gateway.hostCertificate.ttl`, `ssh.gateway.userCertificate.ttl`
- `ssh.ca.vault.address`, `auth.appRole.roleID`/`secretIDFile`; Helm: `ssh.ca.vault.auth.appRole.roleId`, `secretIdSecretName`; `VAULT_TOKEN` env var. GCP/AWS auth only in config file.
- Vault mounts/roles: `gatewayHostCA`, `gatewayUserCA`, `upstreamHostCA` (no role)
- Vault roles: `gateway-user` needs `permit-pty`, `permit-port-forwarding`, `permit-user-rc`; `max_ttl` ≥ Gateway cert TTL.

## Gotchas
- One OS account per Gateway; use two Gateways and two Resources for two accounts.
- Agent forwarding (`-A`) and X11 forwarding (`-X`) are unsupported.
- Gateway rejects Vault certs with mismatched principals, excess TTL, or unrequested extensions.
- Local CA: restart the Gateway after rebuilding a server or rotating host keys (host key mismatch).
- Server clock lagging >30s rejects local CA certs.
- Without sync, `ssh` prompts to confirm the host key.
- Troubleshoot server rejections with `journalctl -u ssh`; check `TrustedUserCAKeys`, account existence, `AuthorizedPrincipalsFile`.

## Related Docs
- Gateway (https://www.twingate.com/docs/gateway)
- Just-in-time access requests (https://www.twingate.com/docs/jit-access-requests)
- Two enforcement layers (https://www.twingate.com/docs/pam-concepts#two-enforcement-layers)
- Gateway TLS Management (https://www.twingate.com/docs/gateway-tls)
- Gateway audit logs (https://www.twingate.com/docs/gateway-audit-logs)
- Session Recordings (https://www.twingate.com/docs/gateway-session-recordings)
- Deploy the Gateway with Terraform (https://www.twingate.com/docs/gateway-terraform)
- Gateway config reference (https://github.com/Twingate/gateway/blob/master/docs/config.reference.yaml)
- Terraform Vault guide (https://registry.terraform.io/providers/Twingate/twingate/latest/docs/guides/gce-gateway-ssh-vault-guide)
- Usage-based auto-lock (https://www.twingate.com/docs/usage-based-auto-lock)
- CI/CD Pipelines (https://www.twingate.com/docs/pam-cicd-pipelines)
- Sandbox AI Agents (https://www.twingate.com/docs/pam-sandbox-ai-agents)