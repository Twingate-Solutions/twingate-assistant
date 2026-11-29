---
source: https://github.com/Twingate-Solutions/twingate-custom-connector-container
type: github
fetched: 2026-11-29
source_version: 84a905c0fbf3fb564080bf46a9db3d6992940258
trust: official
---

# Twingate Linux Connector (Docker Image)

## Summary
A custom Docker image that runs the Twingate Linux/systemd Connector in a container. It is intended for cases where the official Twingate container image is not enough, such as needing custom scripts, healthchecks, or a shell inside the container. The image is hosted on GHCR.

## Key Information
- Image: `ghcr.io/twingate-solutions/twingate-custom-connector-container:latest`
- Runs with `privileged: true` and `tty: true` in the example compose file.
- Healthcheck runs every executable script in `/healthchecks.d/` (default interval 90s). Exit `0` is success; any non-zero exit marks the container unhealthy.
- Included check: `00-twingate-status-healthcheck.sh` (verifies the Connector is running and connected).
- Metrics (CPU, memory, network I/O) are emitted every 60 seconds as JSON log lines on **stderr**. Connector output, including `ANALYTICS` lines, goes to **stdout**.
- Forking: modify the `Dockerfile`, `entrypoint.sh`, or health checks, and publish to your own GHCR namespace or a private registry (ACR/ECR).

## Prerequisites
- Docker and Docker Compose.
- A Twingate account with a Remote Network.
- Access to GHCR (a GitHub PAT with `read:packages` for pulls) if you are not already authenticated.

## Usage / Step-by-Step
1. In the Admin Console, go to **Network** → **Remote Networks** → choose the Remote Network → **+ Add Connector**. Select the new Connector, choose **Manual** deployment, and under **Step 2** click **Generate Tokens** to get an Access Token and Refresh Token.
2. Create a `docker-compose.yml` with service `tg-headless-connector`, the image above, `privileged: true`, the environment variables below, `tty: true`, and `restart: unless-stopped`.
3. Start and follow logs:
   ```bash
   docker compose up -d
   docker compose logs -f tg-headless-connector
   ```
4. Open a shell and check health (prints `OK` when connected):
   ```bash
   docker compose exec -it tg-headless-connector bash
   twingate-connectorctl health
   ```

## Configuration Values
Required:
- `TWINGATE_NETWORK`: the part of your Admin Console URL before `.twingate.com`. For `mycompany.twingate.com` use `mycompany`; for a shard URL like `mycompany.us1.twingate.com` use `mycompany.us1`.
- `TWINGATE_ACCESS_TOKEN`: Access Token from step 1.
- `TWINGATE_REFRESH_TOKEN`: Refresh Token from step 1.

Optional:
- `TWINGATE_LOG_ANALYTICS`: set to `v2` for detailed traffic logging.
- `TWINGATE_LOG_LEVEL`: default `3`; `7` enables debug logging.

## Gotchas
- Filter metrics by the `"event":"metrics"` field, not by stream, because metrics are on stderr while connector output is on stdout. This keeps metrics from interleaving into large analytics lines.
- Copy the network name from the console rather than assuming a single label (shard URLs have two).
- Pushing images to GHCR also requires `write:packages` (and `repo` for private repositories) on the PAT.
- Prefer `GITHUB_TOKEN` or a minimally scoped PAT in CI.
- Avoid exposing the PAT in shell history by piping `$GITHUB_PAT` into `docker login ghcr.io -u YOUR_GITHUB_USERNAME --password-stdin`.

## Related Docs
- Twingate Linux Connector documentation (https://www.twingate.com/docs/connectors-on-linux)
- `docs/metrics.md` in this repo: full metrics field schema and platform guidance
- GitHub PAT docs (https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)
- About GHCR (https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry/about-the-container-registry)
- Authenticating to GHCR (https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry/authenticating-to-github-container-registry)
- Pushing & pulling (https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry/pushing-and-pulling-containers)