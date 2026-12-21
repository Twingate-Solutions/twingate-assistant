---
source: https://help.twingate.com/articles/2367000005-unable-to-access-local-service-on-macos-docker-host
type: help
fetched: 2026-12-20
source_version: c375cf65d7f2980dff49d92e700ee1550a0c76a7a6453b16260bab3213c32021
trust: official
---

# Unable to Access Local Service on macOS Docker Host

## Summary
A Twingate Connector running as a container in Docker Desktop for Mac can't reach services on the Mac itself via `localhost`, `127.0.0.1`, or `--network host`. Docker Desktop provides a special address that routes from the container back to the Mac host. Point the Twingate Resource at that address (or a custom hostname mapped with `--add-host`).

## Key Information
- Applies to: Twingate Connector on Docker for macOS.
- `localhost`, `127.0.0.1`, and `--network host` do not work for reaching the Mac host from the container.
- `host.docker.internal` is resolved automatically by Docker Desktop in every container; no extra arguments are needed.
- Alternatively, map a custom hostname to the host with `--add-host <hostname.internal>:host-gateway`.
- The Resource must be added on the Remote Network where the Connector is deployed.

## Prerequisites
- macOS host with Docker Desktop for Mac installed
- Twingate Connector deployed on that host using Docker

## Step-by-Step

### Option 1: `host.docker.internal`
1. In the Twingate Admin Console, add `host.docker.internal` as a Resource on the Connector's Remote Network.
2. From a Twingate Client, connect using `host.docker.internal` and the service's port.

### Option 2: Custom hostname
1. Add `--add-host <hostname.internal>:host-gateway` to the Connector's `docker run` command.
2. If the Connector is already running, remove it and re-run with the new argument (arguments can't be added to an existing container).
3. In the Admin Console, add `<hostname.internal>` as a Resource on the same Remote Network.

Full example:
```
docker run -d \
  --sysctl net.ipv4.ping_group_range="0 2147483647" \
  --env TWINGATE_NETWORK="<network-name>" \
  --env TWINGATE_ACCESS_TOKEN="<access-token>" \
  --env TWINGATE_REFRESH_TOKEN="<refresh-token>" \
  --env TWINGATE_LABEL_HOSTNAME="$(hostname)" \
  --env TWINGATE_LABEL_DEPLOYED_BY="docker" \
  --add-host <hostname.internal>:host-gateway \
  --name "twingate-connector" \
  --restart=unless-stopped \
  --pull=always \
  twingate/connector:1
```

## Configuration Values
- `TWINGATE_NETWORK`: your network name
- `TWINGATE_ACCESS_TOKEN`, `TWINGATE_REFRESH_TOKEN`: Connector tokens
- `TWINGATE_LABEL_HOSTNAME`, `TWINGATE_LABEL_DEPLOYED_BY`: labels
- `--sysctl net.ipv4.ping_group_range="0 2147483647"`: allows ICMP ping
- `--add-host <hostname.internal>:host-gateway`: custom hostname for the host
- Image: `twingate/connector:1`

## Gotchas
- You cannot modify arguments on an existing container; remove and recreate it.
- Using `localhost`, `127.0.0.1`, or `--network host` as the Resource address will not reach the Mac host.
- The Resource must be on the Remote Network where this Connector runs.

## Related Docs
- Docker docs: Connect a container to a service on the host (https://docs.docker.com/desktop/features/networking/networking-how-tos/#connect-a-container-to-a-service-on-the-host)