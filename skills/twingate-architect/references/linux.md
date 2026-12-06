---
source: https://www.twingate.com/docs/linux
type: docs
fetched: 2026-12-06
source_version: 8ab5870bf309676bc420222f1b4bf2f9205792f4228c946f1705f924117d2fa7
trust: official
---

# Linux Client

## Summary
The Twingate Linux Client is a CLI-only client (no GUI) that runs as a systemd service. It is installed via an install script or manually through apt, rpm, or pacman packages, then configured with `sudo twingate setup`.

## Key Information
- **Supported (x86/AMD64 and ARM64):** Ubuntu 22.04/24.04/26.04 LTS, Debian 11+, Fedora 41+, CentOS Stream 9+, Oracle Linux 8+.
- **Supported (x64/AMD64 only):** Arch Linux, HP ThinPro, NixOS, Gentoo.
- Other distros may work if they have `systemd` and `glibc`. Derivatives of supported distros should work (RHEL 10 is known to work but is untested).
- A non-interactive headless mode exists for servers, services, and containers: see Linux headless docs (https://www.twingate.com/docs/linux-headless).
- apt packages are signed with Twingate's GPG key; the install script installs and trusts it automatically.
- Two release channels: `twingate` (stable) and `twingate-latest` (early release). They conflict, so only one can be installed at a time. The install script defaults to stable.

## Prerequisites
- `systemd-resolved` enabled and running, **or** `NetworkManager` configured, enabled, and running (used as the client DNS service).
- A notification service for interactive authentication. Without one, the Client gives instructions for a console-based notification feed.

## Step-by-Step
1. Install the client using the official install script hosted at binaries.twingate.com (`https://binaries.twingate.com/client/linux/install.sh`), run with sudo and bash. The source shows this as a curl download piped to sudo bash. Fetch it from that host only; alternatively use the manual package steps below.
2. Run `sudo twingate setup`.
3. Run `twingate start` from a terminal in a desktop session (without sudo).
4. Respond to the authentication notification.

### Manual install
- **APT:** download the GPG key from `packages.twingate.com/apt/gpg.key` and dearmor it into `/usr/share/keyrings/twingate-client-keyring.gpg`. Add a `deb [signed-by=...]` entry to `/etc/apt/sources.list.d/twingate.list` pointing at `https://packages.twingate.com/apt/`. Then run `apt update` and `apt install twingate` (or `twingate-latest`).
- **RPM:** install `dnf-command(config-manager)`, add the repo `https://packages.twingate.com/rpm/` with `dnf config-manager`, then `dnf install -y twingate` (or `twingate-latest`). Older dnf versions use `--add-repo` and `--save --setopt`.
- **Pacman:** download the `.pkg.tar.zst` from `binaries.twingate.com/client/linux/ARCH/<x86_64|aarch64>/<stable|latest>/`, run `pacman -Syy`, then `pacman -U --noconfirm twingate.pkg.tar.zst`.

## Configuration Values
CLI commands:
- `sudo twingate setup`: interactive configuration
- `twingate start|stop|status|resources|help`
- `sudo twingate config [setting] [value]`: settings include `network`, `autostart`, `save-auth-data`, `log-level`
- `twingate desktop-start`: start desktop notifications
- `/usr/bin/twingate-notifier console`: authenticate without desktop notifications (paste the returned URL into a browser)
- `sudo twingate report`: export logs and diagnostics to a ZIP (path printed to stdout)

Logging:
- Levels: `error`, `warn`, `info`, `debug`, `trace`. Use `debug` when troubleshooting or contacting support.
- View logs with `sudo journalctl -u twingate --since "1 hour ago"`.
- Fallback log file when journalctl is unavailable (e.g. some containers): `/var/log/twingated.log`.

## Gotchas
- Do **not** run `sudo twingate start`. Elevated permissions hide desktop authentication notifications from the logged-in user.
- The RPM manual steps set `gpgcheck=0` for the Twingate repo, which disables signature verification.
- `twingate` and `twingate-latest` cannot coexist.
- Only the listed distros are actively tested.
- Arch aarch64 package URL in the source still uses the filename `twingate-amd64.pkg.tar.zst`.

## Related Docs
- Linux headless mode (https://www.twingate.com/docs/linux-headless)