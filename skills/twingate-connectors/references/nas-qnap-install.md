---
source: https://www.twingate.com/docs/nas-qnap-install
type: docs
fetched: 2026-12-06
source_version: ff6b6043cca7ed1d0cf5b79bc7d9f432b6831cb4cca7c3861b69f2ef50fdc5ec
trust: official
---

# How to Deploy a Connector on a QNAP NAS

## Summary
Explains how to run the Twingate Connector as a Docker container on a QNAP NAS (QTS, Linux-based) using Container Station. Once connected, the NAS and other devices on its local network can be exposed as Twingate Resources without a VPN server or port forwarding.

## Key Information
- Uses the standard `twingate/connector` Docker image (version `latest`) via Container Station.
- Only three values from the generated `docker run` command are needed in the container's environment.
- Peer-to-peer connections improve user experience and help stay within the Fair Use Policy for bandwidth. See Peer-to-peer connections (https://www.twingate.com/docs/peer-to-peer-communication-in-twingate) and Support peer-to-peer (https://www.twingate.com/docs/troubleshooting-p2p).

## Prerequisites
- Twingate account (the Starter plan is free: https://www.twingate.com/pricing).
- QNAP device set up and configured (QNAP getting started guide: https://www.qnap.com/solution/beginners-guide/en).
- Container Station (https://www.qnap.com/en/software/container-station) installed and set up on the QNAP.

## Step-by-Step
**In the Twingate Admin Console**
1. Create a new Remote Network (e.g. "Home"); set location to "On Premise" or "Other".
2. Two Connectors are created by default. Click **Deploy Connector** on one.
3. Leave the default Docker option selected.
4. Click **Generate Tokens** (re-authentication required).
5. Copy the `docker run` command to a text editor. Keep the page open.

**In QNAP Container Station**
1. Click **Create** and search for "Twingate".
2. Install the `twingate/connector` image and select the `latest` version.
3. Set **Name** to the Connector name. Set CPU and Memory limits based on the NAS's resources.
4. Click **Advanced Settings** at the bottom, then open **Environment** and add the three variables below.
5. Open **Network** and configure it as needed. The hostname can be anything (the example uses the Connector name).
6. Click **continue**, then **OK** to create the container.
7. Check the container logs for successful authentication, and confirm in the Admin Console that the Connector shows as connected.

**Grant access**
- Add the NAS as a Resource in the Admin Console, using the IP address you'd use on the local network. See the Resources guide (https://www.twingate.com/docs/resources).

## Configuration Values
| Variable | Source |
|---|---|
| `TWINGATE_NETWORK` | From the `docker run` command |
| `TWINGATE_ACCESS_TOKEN` | From the `docker run` command |
| `TWINGATE_REFRESH_TOKEN` | From the `docker run` command |

## Gotchas
- Tokens require re-authentication to view. Copy the `docker run` command before leaving the page.
- Only the three environment variables above are carried over. Other flags in the `docker run` command are not used in the QNAP setup described.
- Network settings in the example may need adjusting for your environment.
- Size CPU and memory limits to what the QNAP hardware can spare.
- The Resource address must be reachable from the Connector's local network.

## Related Docs
- Resources guide (https://www.twingate.com/docs/resources)
- Peer-to-peer communication in Twingate (https://www.twingate.com/docs/peer-to-peer-communication-in-twingate)
- Troubleshooting P2P (https://www.twingate.com/docs/troubleshooting-p2p)