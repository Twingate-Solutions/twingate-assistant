---
source: https://www.twingate.com/docs/factory-with-twingate
type: docs
fetched: 2026-12-06
source_version: 4ac443d3d1015f81f06d69bc329264516cd0c181fda53f51289964db7cc406df
trust: official
---

<!-- triage: unassigned -->

# Page Title
Access Private Resources from Factory Droid Sessions

## Summary
Explains how to connect Factory-hosted Droid sessions to Twingate so each session's Droid Computer reaches only the private Resources assigned to a Twingate Service. The Service Key is stored as a Factory secret, and the Linux Client is installed, set up, and started in each session.

## Key Information
- Each session runs on a new Droid Computer, so the Client must be set up every session.
- Droid runs commands as `factory-user` with passwordless `sudo`. The Computer has systemd and `/dev/net/tun`, so the Client runs in normal TUN mode.
- Only traffic to the Service's Resources goes through Twingate; other traffic goes to the internet as before.
- Not covered: bring-your-own-machine Droid Computers (use Linux Headless Mode) and the Droid CLI on your own device (uses the local Twingate Client).
- Factory-hosted Computers block public inbound traffic, which doesn't affect the Client (outbound only).

## Prerequisites
- Factory organization on a paid plan (free accounts can't launch Environment sessions).
- Factory-hosted Environment whose latest build is `Ready`.
- Manager or owner role in Factory to add an organization secret.

## Step-by-Step
1. **Create a Service** in Twingate, assign the needed Resources, and generate a Service Key with a reasonable expiration.
2. **Store the key as a Factory secret.** Compact the JSON to one line: `jq -c . service-key.json`. Add it under Settings > Account > Secrets as `TWINGATE_SERVICE_KEY`, scoped Organization or Personal.
3. **Connect each session.** Ask Droid to run:
   - Install the Client using the official install script from binaries.twingate.com (see Linux Headless Mode for the exact command).
   - `printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless -`
   - `sudo twingate start`
4. **Verify:** run `twingate status` (expect `online`), `twingate resources` (lists the Service's Resources), and a `curl` against a web Resource to check the HTTP status code. For non-web Resources, use a protocol-specific client.

## Optional: Install in the Environment
Add only the install command to the Environment's setup script so sessions skip installation and start at `twingate setup`. Rebuild and wait for `Ready`.

## Configuration Values
- Secret name: `TWINGATE_SERVICE_KEY` (single-line JSON)
- Key written by setup to: `/etc/twingate/service_key.json`
- Log: `sudo journalctl -u twingate`

## Gotchas
- Never put `twingate setup` or `twingate start` in the setup script. Setup writes the key to a file, which makes Factory fail the build. A Client still running at build end causes `Computer not found` at session start.
- The Client isn't connected during build, so the setup script can't use private Resources (e.g. an internal registry).
- Secret changes don't reach running sessions; start a new session.
- A personal secret overrides an organization secret of the same name.
- Droid may ask for approval of commands depending on autonomy level (expected at Medium).
- Restricted outbound networks must allow Client install and Twingate connections.

## Troubleshooting
- Empty key on setup: check the secret name.
- `Invalid or unreadable service key`: confirm one-line JSON and no overriding personal secret.
- Build fails due to the key in the image: remove `twingate setup` from the setup script.
- `Computer not found`: remove `twingate start` from the setup script and wait for a new build.

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Factory Environments (https://docs.factory.com/environments/run-droids)