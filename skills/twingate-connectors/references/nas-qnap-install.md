---
source: https://www.twingate.com/docs/nas-qnap-install
type: docs
fetched: 2026-12-20
source_version: f86f557bcd8123ff5ccf76a796360c83efed33eaaa9c4158b1c8a43467292774
trust: official
---

# How to Deploy a Connector on a QNAP NAS

## Summary
Explains how to run the Twingate Connector as a Docker container on a QNAP NAS (QTS, Linux-based) using Container Station. Once deployed, the NAS and other devices on its network can be reached remotely through Twingate without a VPN server or port forwarding.

## Key Information
- QNAP devices run QTS (Linux-based) and can host the standard `twingate/connector` Docker image.
- Deployment is done through the Container Station GUI, not the CLI.
- Peer-to-peer connections improve user experience and help stay within the Fair Use Policy for bandwidth. See Peer-to-peer connections (https://www.twingate.com/docs/peer-to-peer-communication-in-twingate), the Fair Use Policy (https://www.twingate.com/terms/sa), and Support peer-to-peer connections (https://www.twingate.com/docs/troubleshooting-p2p).

## Prerequisites
- Twingate account (the Starter plan (https://www.twingate.com/pricing) is free for small projects).
- QNAP device set up and configured (QNAP getting started guide: https://www.qnap.com/solution/beginners-guide/en).
- Container Station (https://www.qnap.com/en/software/container-station) deployed on the QNAP.

## Step-by-Step
**In Twingate Admin Console**
1. Create a new Remote Network (e.g., "Home"; location "On Premise" or "Other").
2. Two Connectors are created by default. Click **Deploy Connector** on one.
3. Keep the default standard Docker deployment option.
4. Click **Generate Tokens** (re-authentication required).
5. Copy the `docker run` command into a text editor; you need its values. Leave the page open.

**In QNAP Container Station**
1. Click **Create** and search for "Twingate".
2. Find the `twingate/connector` image, click **Install**, and select version `latest`.
3. Set **Name** to the Connector name; set CPU and Memory limits based on your device's resources.
4. Click **Advanced Settings** > **Environment** and add the variables below.
5. Open **Network** and configure as needed. The hostname can be anything (the example uses the Connector name).
6. Click **continue**, then **OK** to create the container.
7. Check the container logs to confirm the Connector authenticated, then confirm it shows as connected in the Admin Console.

**Grant access**
- Add the QNAP NAS as a Resource in the Admin Console, using the IP address you'd use on the local network. See the Resources guide (https://www.twingate.com/docs/resources).
- Access it from a device with the Twingate Client signed in.

## Configuration Values
Environment variables (taken from the generated `docker run` command):
- `TWINGATE_NETWORK`
- `TWINGATE_ACCESS_TOKEN`
- `TWINGATE_REFRESH_TOKEN`

Image: `twingate/connector:latest`

## Gotchas
- Token generation requires re-authentication.
- Only three environment variables are copied from the `docker run` command; the rest of that command is not needed in the GUI.
- Network settings in the example may need adjusting for your environment.
- Size CPU/memory limits to what your QNAP model can spare.
- The Resource address must be reachable from the Connector's local network.

## Related Docs
- Resources guide (https://www.twingate.com/docs/resources)
- Peer-to-peer communication in Twingate (https://www.twingate.com/docs/peer-to-peer-communication-in-twingate)
- Troubleshooting P2P (https://www.twingate.com/docs/troubleshooting-p2p)