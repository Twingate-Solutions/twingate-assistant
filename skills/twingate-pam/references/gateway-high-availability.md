---
source: https://www.twingate.com/docs/gateway-high-availability
type: docs
fetched: 2026-12-27
source_version: 0d4dae56212e9287890018b537eadd9953f2adcc3184def637b17939c32ffe96
trust: official
---

# Gateway High Availability

## Summary
Twingate registers each Gateway with a single Gateway address that every Connector dials. To run multiple Gateway instances, point that address at something that spreads TCP connections across them: the Gateway's Kubernetes Service, or a TCP load balancer in front of VMs.

## Key Information
- Instances share no state. Each authenticates every connection independently using the Client's token, so any instance can accept any new connection.
- Sessions stick to the instance that accepted them. On stop, an instance closes its listener and ends open sessions within 30 seconds. Users must reconnect (`kubectl exec`, `psql`, SSH), and the load balancer routes them to a remaining instance.
- Each instance writes its own audit logs and session recordings, and exposes its own metrics. Export and scrape from every instance.
- Every instance needs the same TLS configuration (same static cert/key, or the same on-demand issuer). With on-demand certs, each instance signs and caches its own cert per SNI, so the issuer gets one request per SNI per instance.
- For SSH Resources, every instance needs the same SSH CA.

## Prerequisites
- A registered Gateway (Twingate registers one X.509 CA, plus one SSH CA if serving SSH Resources).
- Kubernetes: the Twingate Kubernetes Operator chart (or standalone Gateway chart).
- VMs: Gateway deployed per the Terraform guide, with identical `config.yaml` and TLS cert/key.

## Step-by-Step

### Kubernetes
1. The chart creates a Service on port 443 that acts as the load balancer. `service.type` is `ClusterIP` (default, for in-cluster Connectors) or `LoadBalancer` (for external Connectors).
2. Merge into the `gateway:` key of `values.yaml` (drop the `gateway:` prefix for the standalone chart):
   ```yaml
   gateway:
     replicaCount: 2
     pdb:
       create: true
       maxUnavailable: 1
   ```
3. Optionally set `affinity` (standard Pod affinity spec) to spread replicas across nodes/zones.
4. Upgrade:
   ```
   helm upgrade twop oci://ghcr.io/twingate/helmcharts/twingate-operator \
     --install --wait -f values.yaml
   ```

### VMs
1. Run each VM as in the Terraform deployment guide, using the same `config.yaml` and TLS cert/key.
2. Put the VMs in a multi-zone instance group (GCP managed instance group, AWS Auto Scaling group) so failed VMs are replaced.
3. Place a TCP load balancer on port 8443 in front. It must pass TCP through without terminating TLS. Options: GCP internal passthrough Network Load Balancer, AWS internal Network Load Balancer (TCP listener), or HAProxy in TCP mode.
4. Set the `twingate_gateway` resource address: `gateway_address = "10.0.1.10:8443"`.

## Configuration Values
- `service.type`: `ClusterIP` | `LoadBalancer`
- `gateway.replicaCount`, `gateway.pdb.create`, `gateway.pdb.maxUnavailable`, `affinity`
- Health check: HTTPS `GET /healthz` on the Gateway `port` from `config.yaml`, no cert verification; returns `200 OK`.
- HAProxy settings: `mode tcp`, `balance leastconn`, `option redispatch`, `timeout connect 5s`, `timeout client 1h`, `timeout server 1h`, `option httpchk GET /healthz`, `http-check expect status 200`, and per-server `check check-ssl verify none`.

## Gotchas
- Do not terminate TLS at the load balancer; the Gateway terminates TLS and authenticates inside the session.
- Do not add the load balancer address to the Gateway certificate. Clients use the Resource address or alias as SNI.
- The health probe connects by IP without SNI, so the served cert may not match; skip verification.
- HAProxy idle timeouts close long sessions. Set `timeout client`/`timeout server` above your longest idle SSH or `kubectl exec` time.
- A single HAProxy host is a single point of failure. Run at least two behind a floating IP (e.g., keepalived).

## Related Docs
- Gateway Monitoring (https://www.twingate.com/docs/gateway-monitoring)
- Export Audit Logs (https://www.twingate.com/docs/gateway-audit-logs-export)
- Session Recordings (https://www.twingate.com/docs/gateway-session-recordings)
- Gateway TLS, on-demand certificates (https://www.twingate.com/docs/gateway-tls#on-demand-certificates)
- Kubernetes Operator (https://www.twingate.com/docs/gateway-kubernetes-operator)
- Deploy the Gateway with Terraform (https://www.twingate.com/docs/gateway-terraform#run-the-gateway-on-the-vm)