---
source: https://www.twingate.com/docs/siem-guide
type: docs
fetched: 2026-12-20
source_version: 051e10e8abadc157a13162f363f2817282d7625424069a9dd88d53e08fe04a66
trust: official
---

# How to Ingest Connector Logs into a SIEM

## Summary
Twingate Connectors write events in real time to journald (part of systemd on Linux). journald has no built-in remote forwarding, so this page covers four ways to centralize Connector logs and feed a SIEM: cloud storage sync, syslog forwarding, Vector, and the Datadog agent.

## Key Information
- Connector real-time logs must be enabled for the syslog, Vector, and Datadog methods.
- **AWS S3 / Google Cloud Storage (Cloud Sync):** Twingate exports audit logs, authentication events, DNS filtering logs, and network events every five minutes. From the bucket, forward the data to your SIEM.
- **Syslog:** configure journald to forward to syslog, then have syslog forward to a central server.
- **Vector:** a free, lightweight tool that collects from sources (such as journald), transforms the logs, and sends them to sinks. Sinks include AWS CloudWatch, AWS S3, Datadog, Elasticsearch, GCP Cloud Monitoring, Honeycomb, New Relic, Prometheus, Splunk, and others.
- **Datadog:** use the Datadog agent with the Twingate integration to feed the Twingate analytics dashboard.

## Prerequisites
- Linux host running the Connector (journald/systemd)
- Real-time connection logs enabled on the Connector
- For Cloud Sync: an AWS S3 or Google Cloud Storage bucket
- For Vector: ability to install Vector on the Connector host
- For Datadog: a Datadog agent

## Step-by-Step

### Syslog
1. Enable real-time connection logs on the Connector.
2. On the Connector host, edit `/etc/systemd/journald.conf`.
3. Find `#ForwardToSyslog=yes` and uncomment it by removing the `#`.
4. Save the file.
5. Edit the syslog config (usually `/etc/syslog.conf`) to forward logs to your central syslog server.
6. Restart the Connector.

### Vector
1. Enable real-time connection logs on the Connector.
2. Install Vector on the Connector host.
3. Create a config file (e.g. `vector.toml`) defining Sources and Transforms per the Twingate Connector real-time logs doc (SIEM integration section).
4. Add the Sink configuration for your SIEM.

### Datadog
1. Enable real-time connection logs.
2. Set up the Datadog agent following Datadog's Twingate integration docs.

## Configuration Values
- `/etc/systemd/journald.conf`: `ForwardToSyslog=yes`
- `/etc/syslog.conf`: syslog forwarding target (path may vary)
- `vector.toml`: Vector sources, transforms, sinks

## Gotchas
- journald does not forward logs remotely by default.
- `ForwardToSyslog` is commented out by default and must be uncommented.
- The syslog config path may differ by distribution ("usually" `/etc/syslog.conf`).
- Cloud Sync exports are batched every five minutes, so they are not real time.
- Restart the Connector after the syslog changes.

## Related Docs
- Connector real-time logs (https://www.twingate.com/docs/connector-real-time-logs)
- Cloud Sync (https://www.twingate.com/docs/cloud-events-sync)
- Audit logs (https://www.twingate.com/docs/audit-logs)
- User activity / authentication events (https://www.twingate.com/docs/user-activity)
- DNS filtering (https://www.twingate.com/docs/dns-filtering)
- Exporting network traffic (https://www.twingate.com/docs/exporting-network-traffic)
- Vector quickstart (https://vector.dev/docs/setup/quickstart/)
- Vector sinks (https://vector.dev/docs/reference/configuration/sinks/)
- Datadog Twingate integration (https://docs.datadoghq.com/integrations/twingate/)