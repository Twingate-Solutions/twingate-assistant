---
source: https://www.twingate.com/docs/gateway-monitoring
type: docs
fetched: 2026-12-27
source_version: a60c4a7037510d29a426d3b054fc070dec351572ab513d624f32c25591abf5cf
trust: official
---

# Gateway Monitoring

## Summary
The Twingate Gateway exposes Prometheus metrics at `/metrics` on port 9090 by default. This page covers scraping metrics (Kubernetes and VM), alerting rules, the Grafana dashboard, and a metrics reference.

## Key Information
- Metrics port: change with `containerPorts.metrics` (Kubernetes Helm values) or `metricsPort` (VM Gateway config).
- With the Kubernetes Operator chart, place the Gateway Helm values under the `gateway:` key.
- Kubernetes scraping uses the Prometheus Operator via `PodMonitor` or `ServiceMonitor`.
- VM scraping uses a Prometheus `static_configs` target.
- The Helm chart can create a `PrometheusRule` and a Grafana dashboard `ConfigMap`.
- Metric families:
  - **Core** (all deployments): TCP connections, client authentication, recorded session duration.
  - **Kubernetes/Web App**: HTTP request and API server metrics, labeled by `resource_type` (`kubernetes`, `web_app`) and `type` (`http`, `websocket`, `spdy`, `unknown`).
  - **PostgreSQL**: `twingate_gateway_db_*` metrics, labeled by `outcome` and `auth_type` (`password`, `aws_iam`, `gcp_iam`).
  - **Runtime/scrape**: `go_*`, `process_*`, `promhttp_metric_handler_*`.

## Prerequisites
- Prometheus (Prometheus Operator for the Kubernetes monitor/rule CRDs).
- Grafana (with the dashboard sidecar for Kubernetes).

## Steps

**Scrape (Kubernetes)** – in Gateway Helm values, enable one of:
```yaml
metrics:
  podMonitor:
    enabled: true
    additionalLabels:
      release: prometheus
```
or
```yaml
metrics:
  serviceMonitor:
    enabled: true
    additionalLabels:
      release: prometheus
```
Verify under Prometheus **Status > Targets**.

**Scrape (VM)**:
```yaml
scrape_configs:
  - job_name: twingate-gateway
    static_configs:
      - targets: ["<GATEWAY_HOST>:9090"]
```

**Alerts (Kubernetes)**: set `metrics.prometheusRule.enabled: true`, add `additionalLabels` (e.g. `release: prometheus`), and define `rules`. The example rule `TwingateGatewayHighHTTPErrorRate` fires on 5xx rate above 0.8 req/s (`twingate_gateway_http_requests_total{code=~"5[0-9][0-9]"}`) for 2m, severity critical.

**Alerts (VM)**: put the same rules in a `groups:` file (group `twingate-gateway`) loaded via `rule_files`.

**Dashboard (Kubernetes)**: set `metrics.grafanaDashboard.enabled: true`. The chart creates a ConfigMap labeled `grafana_dashboard: "1"`.

**Dashboard (VM)**: download `gateway-dashboard.json` from the Gateway repo (https://github.com/Twingate/gateway/blob/master/deploy/gateway/dashboards/gateway-dashboard.json). In Grafana go to **Dashboards > New > Import**, upload it, and select your Prometheus data source in the `datasource` variable.

## Configuration Values
- `containerPorts.metrics` / `metricsPort` (default 9090)
- `metrics.podMonitor.enabled`, `metrics.serviceMonitor.enabled`
- `metrics.prometheusRule.enabled`, `.additionalLabels`, `.rules`
- `metrics.grafanaDashboard.enabled` (override `labels` if the sidecar watches a different label)
- Standalone Grafana chart: `sidecar.dashboards.enabled: true`, `sidecar.dashboards.searchNamespace`

## Gotchas
- Enable only one of `podMonitor` or `serviceMonitor`; enabling both scrapes each Gateway twice and duplicates metrics.
- Set `additionalLabels` if Prometheus selects monitors or rules by label (kube-prometheus-stack loads only rules labeled with its release name).
- kube-prometheus-stack enables the dashboard sidecar and searches all namespaces by default. With standalone Grafana in a different namespace from the Gateway, add the Gateway namespace to `sidecar.dashboards.searchNamespace`.
- `twingate_gateway_api_server_request_duration_seconds` measures only setup time for streaming, WebSocket, and SPDY connections.

## Related Docs
- High Availability (https://www.twingate.com/docs/gateway-high-availability): scrape every Gateway instance
- Session Recordings (https://www.twingate.com/docs/gateway-session-recordings): collect recordings from Gateway logs
- Gateway (https://www.twingate.com/docs/gateway)
- Chart `values.yaml` with more example rules (https://github.com/Twingate/gateway/blob/master/deploy/gateway/values.yaml)