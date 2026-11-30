---
source: https://help.twingate.com/articles/2906603735-twingate-connector-logs
type: help
fetched: 2026-11-29
source_version: 31880a0b970d1d0ede1313f6f7a117c9c896a48bb6e935aa6ff5de5438a8b0ae
trust: official
---

# Twingate Connector Logs

## Summary
Twingate Support often requests debug-level Connector logs. Connectors log at error level by default because debug output is very verbose. Enable debug by setting `TWINGATE_LOG_LEVEL=7`, collect the logs, then revert.

## Key Information
- Applies to the Connector on Linux (systemd/AWS AMI), Docker, and other container services (ECS, ACI, Kubernetes).
- Debug level = `7`. Default is error level.
- Leaving debug on long term causes unnecessary disk use. Disable it after troubleshooting.
- When exporting logs, compress them (gzip/zip) before sending to Twingate Support.

## Prerequisites
- Shell access with sudo to the Connector host (systemd/Docker), or access to the container deployment definition/YAML.

## Step-by-Step

### Systemd (Linux / AWS AMI)
1. Enable debug:
   `echo "TWINGATE_LOG_LEVEL=7" | sudo tee -a /etc/twingate/connector.conf`
2. Restart: `sudo systemctl restart twingate-connector`
3. Export logs (after reproducing the issue):
   `ts=$(date -d "today" +"%Y%m%d%H%M") && sudo journalctl --utc -u twingate-connector | tee /tmp/$(hostname -s)_$ts.log && sudo gzip /tmp/$(hostname -s)_$ts.log`
4. Disable debug:
   `sudo sed -i '/TWINGATE_LOG_LEVEL=7/d' /etc/twingate/connector.conf && sudo systemctl restart twingate-connector`

### Docker (Linux/macOS)
1. Enable debug on an existing container using Twingate's helper script, `docker-change-log-level.sh`, hosted at binaries.twingate.com/connector/. Run it with sudo and pass `7` as the argument. It recreates the container with the existing config plus the new variable. The page gives this as a curl-piped-to-bash command, so see the source page for the exact invocation.
2. For a new container, add `--env TWINGATE_LOG_LEVEL=7` to `docker run`.
3. Export logs (set `cont` to the container ID or name):
   `sudo docker logs -t $cont 2>&1 | sudo tee ${cont}_$ts.log && sudo gzip ${cont}_$ts.log`
4. Disable debug by running the same helper script with no argument.

### Other containers (ECS, ACI, Kubernetes)
1. Add env var `TWINGATE_LOG_LEVEL=7` to the deployment YAML and redeploy.
2. Export logs using the platform's native tooling. Include stdout, stderr, and timestamps. ACI example: `az container logs --resource-group <group> --name <name>`.
3. Disable by removing the variable from the YAML and redeploying.

## Configuration Values
| Name | Value | Location |
|---|---|---|
| `TWINGATE_LOG_LEVEL` | `7` (debug) | `/etc/twingate/connector.conf`, Docker `--env`, or deployment YAML |

## Gotchas
- Docker log export requires `2>&1` to capture the full output.
- In the Docker export command, the source's `$cont_$ts` may be parsed as a variable named `cont_`. Use `${cont}_$ts` to be safe.
- Changing the variable requires a service restart or container redeploy.
- The export commands use `date -d`, which is GNU date syntax and may not work on macOS.
- Remember to revert to error level after collecting logs.

## Related Docs
- AWS ECS logging documentation (https://docs.aws.amazon.com/AmazonECS/latest/developerguide/logs.html)
- Azure Container Instances logs documentation (https://docs.microsoft.com/en-us/azure/container-instances/container-instances-get-logs)
- Kubernetes `kubectl logs` reference (https://kubernetes.io/docs/reference/generated/kubectl/kubectl-commands#logs)