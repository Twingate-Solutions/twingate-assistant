---
source: https://www.twingate.com/docs/gateway-audit-logs-export
type: docs
fetched: 2026-12-27
source_version: 478846ab8c6a62ad0ab4e332a8777efea379b5714923cf9903afc14cbb0a287f
trust: official
---

# Export Gateway Audit Logs

## Summary
The Twingate Gateway writes each audit event as one JSON line. This page explains how to send audit logs and session recordings to dedicated files, then ship audit logs to Splunk and Amazon S3 with a log shipper (Vector in the example), either as a Kubernetes native sidecar or on a VM.

## Key Information
- Three log types: `log.system`, `log.audit`, `log.sessionRecording`. Each has its own `output` setting; all default to `stderr`.
- On Kubernetes, write audit logs and session recordings to files, not stdout/stderr. Anything on stdout/stderr is readable via `kubectl logs` by anyone with `pods/log` access (the built-in `view` ClusterRole grants this) and flows into the cluster log pipeline. Session recordings can contain secrets.
- Keep `log.system` on `stderr` for operating the Gateway.
- Each log type needs its own file path. The Gateway won't start if two outputs share a path.
- Default rotation: 100 MiB per file, 3 backups.
- The Gateway root filesystem is read-only, so log directories must be on a writable volume (`emptyDir` on Kubernetes, host directory on a VM).
- Other shippers (Fluent Bit, OpenTelemetry Collector) work the same way and support Elastic, Microsoft Sentinel, Datadog, etc.

## Prerequisites
- Kubernetes 1.29+ (native sidecar containers).
- Splunk HEC token and an index.
- S3 bucket plus IAM role with `s3:PutObject` on `arn:aws:s3:::<bucket>/gateway-audit/*`. On EKS, bind the role to the Gateway service account via EKS Pod Identity. The role applies to the whole pod, so grant nothing else.

## Step-by-Step (Kubernetes)
1. Write the Vector `config.yaml`: a `file` source on `/var/log/gateway/audit.log`, a `remap` transform that parses JSON (`. = object!(parse_json!(.message))`), and sinks `splunk_hec_logs` (port 8088, index `twingate`, sourcetype `twingate:gateway:audit`) and `aws_s3` (key prefix `gateway-audit/date=%F/`, gzip, newline-delimited JSON). Replace `<splunk host>`, `<bucket>`, `<region>`. Remove sinks you don't need.
2. Create the ConfigMap and Secret in the Gateway namespace:
   `kubectl create configmap gateway-log-shipper --from-file=config.yaml`
   `kubectl create secret generic gateway-log-shipper --from-literal=SPLUNK_HEC_TOKEN=<token>`
3. Add Helm values (under `gateway:` for the Kubernetes Operator chart): set both log file paths; add volumes `gateway-logs` (emptyDir, `sizeLimit: 1Gi`), `log-shipper-data`, `log-shipper-config`; mount `gateway-logs` at `/var/log/gateway`; add an `initContainers` entry for Vector (image `timberio/vector:0.61.0-distroless-libc`, `restartPolicy: Always`, args `--config /etc/vector/config.yaml`, `envFrom` the secret, runs as UID 1000, read-only root filesystem, all capabilities dropped).
4. Apply with `helm upgrade`.

## Step-by-Step (VM / Docker)
1. `sudo mkdir -p /var/log/gateway && sudo chown 65532:65532 /var/log/gateway`
2. Set the two file paths in the Gateway `config.yaml` and add `-v /var/log/gateway:/var/log/gateway` to `docker run`.
3. Install Vector on the VM, run as root or UID 65532, use the same `config.yaml`, set `SPLUNK_HEC_TOKEN` in its environment. S3 auth uses the VM instance profile.

## Configuration Values
- `log.audit.output.file.path`, `log.sessionRecording.output.file.path`
- `rotation.maxSize`, `rotation.maxBackupFiles`, `rotation.maxBackupAge`, `rotation.compression` (under `file`)
- `SPLUNK_HEC_TOKEN` (env var)

## Gotchas
- `sizeLimit` must exceed the total rotation limits of all files on the volume, or the kubelet evicts the pod if the shipper falls behind.
- Vector must run as UID 1000 on Kubernetes (the chart's Gateway user) because files are created with mode `0640`. The raw image user is 65532 (`nonroot`).
- Both `emptyDir` volumes are lost on pod deletion, including read position and unsent events.
- `restartPolicy: Always` makes Vector a native sidecar that starts first and stops last, so final events are sent.
- To store session recordings too, add the recordings source/transform/sink to the same config.

## Related Docs
- Audit Logs (https://www.twingate.com/docs/gateway-audit-logs)
- Session Recordings (https://www.twingate.com/docs/gateway-session-recordings)
- Store recordings in object storage (https://www.twingate.com/docs/gateway-session-recordings#store-recordings-in-object-storage)
- Deploy the Gateway with the Kubernetes Operator (https://www.twingate.com/docs/gateway-kubernetes-operator)
- Deploy the Gateway with Terraform (https://www.twingate.com/docs/gateway-terraform)
- Monitoring (https://www.twingate.com/docs/gateway-monitoring)
- Vector installation (https://vector.dev/docs/setup/installation/)