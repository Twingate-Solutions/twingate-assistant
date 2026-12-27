---
source: https://www.twingate.com/docs/gateway-session-recordings
type: docs
fetched: 2026-12-27
source_version: 06e493528dd773ddc37be5ce858298fab8998c0593999c86997ccf63ca0a6853
trust: official
---

# Gateway Session Recordings

## Summary
The Twingate Gateway records interactive sessions (`kubectl exec`, SSH shells) in asciicast v2 format as structured JSON log lines. Recordings stay in your environment and are never uploaded to Twingate. You can ship them to S3 or GCS with Vector and rebuild them for replay.

## Key Information
- Each log line has `category: session_recording`. A recording is split into segments, one segment per log line.
- Segments carry the audit log schema fields (except `event` and `error`) plus:
  - `asciicast`: the header line followed by the segment's events
  - `asciicast_sequence_num`: starts at 1 per recording
  - `asciicast_final`: `true` on the last segment
- Recording ID:
  - Kubernetes: `http.id`
  - SSH: `conn_id` + `ssh.channel.id`
- Every segment repeats the same asciicast header, and event times count from session start. Segments concatenate without timestamp rewriting.
- Recordings go to `stderr` by default.
- Replay options: `asciinema play`, the Twingate session player (https://www.twingate.com/sessionplayer), or an embedded asciinema-player (https://docs.asciinema.org/manual/player/). The Twingate player does not store recordings.

## Prerequisites
- A deployed Gateway (https://www.twingate.com/docs/gateway)
- Vector, as a sidecar or on the host (VM), set up per Export Audit Logs (https://www.twingate.com/docs/gateway-audit-logs-export#add-the-sidecar-to-the-gateway)
- Recordings written to `/var/log/gateway/sessions.log` (see Write logs to files (https://www.twingate.com/docs/gateway-audit-logs-export#write-logs-to-files))
- S3: IAM role with `s3:PutObject` on `arn:aws:s3:::<bucket>/recordings/*`
- GCS: service account with `roles/storage.objectCreator` on the bucket

## Step-by-Step
1. Write recordings to `/var/log/gateway/sessions.log`.
2. Add to Vector `config.yaml`: a `file` source (`max_line_bytes: 1048576`) and a `remap` transform with `drop_on_error: true`. The transform parses the JSON line and emits `message` (the asciicast), `user` (sanitized username), `recording_id`, and `seq`.
3. Add a sink (`aws_s3` or `gcp_cloud_storage`) with:
   - `key_prefix: "recordings/{{ user }}/{{ recording_id }}/{{ seq }}"`
   - `filename_time_format: ""`
   - `filename_append_uuid: false`
   - `filename_extension: cast`
   - `compression: none`
   - `encoding.codec: text`
   - `batch.max_events: 1`
4. Bind cloud credentials:
   - EKS: Pod Identity, or the `eks.amazonaws.com/role-arn` annotation under `serviceAccount.annotations`
   - GKE: Workload Identity Federation plus the `iam.gke.io/gcp-service-account` annotation
   - VM: instance profile or attached service account
5. Rebuild a session: take the first segment whole, then append each later segment minus its first line, in sequence order (`sort -V`). Replay the result with `asciinema play session.cast`.

## Configuration Values
```yaml
log:
  sessionRecording:
    segment:
      maxDuration: 5m
      maxSize: "64KiB"
```
- The default `maxSize` is 64KiB (65,536 bytes) and the maximum is 256KiB (262,144 bytes).
- Accepted units: bytes or `B`; decimal `KB`/`K`; binary `KiB`/`Ki`.
- Set under `gateway:` in the Kubernetes Operator chart Helm values.
- Object key layout: `recordings/<username>/<recording id>/<sequence number>.cast`. The SSH recording ID is `<conn_id>-<ssh.channel.id>`.

## Gotchas
- Vector discards lines over its 100 KiB default, so raise `max_line_bytes`. Log lines are larger than `maxSize` because of re-escaping and the audit fields.
- Stored objects omit `asciicast_final`. Running or interrupted sessions rebuild from the segments stored so far.
- Kubernetes recording requires WebSocket streaming. Sessions that fall back to SPDY are not recorded (https://www.twingate.com/docs/pam-kubernetes#sessions-over-spdy-are-not-recorded).
- SSH records interactive shells only. Remote commands, file transfer, and port forwarding are not recorded.
- One connection can carry several recordings, so use the recording ID, not `conn_id` alone, for Kubernetes.

## Related Docs
- Gateway (https://www.twingate.com/docs/gateway)
- Gateway audit logs schema (https://www.twingate.com/docs/gateway-audit-logs#audit-log-schema)
- Export Audit Logs (https://www.twingate.com/docs/gateway-audit-logs-export#configure-vector)
- Twingate session player (https://www.twingate.com/sessionplayer)