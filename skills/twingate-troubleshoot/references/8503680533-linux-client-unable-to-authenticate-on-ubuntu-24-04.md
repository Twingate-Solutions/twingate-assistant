---
source: https://help.twingate.com/articles/8503680533-linux-client-unable-to-authenticate-on-ubuntu-24-04
type: help
fetched: 2026-11-29
source_version: 8add9fa9ecb7ab27ab73858096dacdb502a4a9791d41f536f0e3e0a4907e4c12
trust: official
---

# [Linux Client] Unable to authenticate on Ubuntu 24.04

## Summary
On Ubuntu 24.04, the Twingate Linux Client can fail to authenticate or connect to Resources, with the notifier reporting `auth.sock` errors. The cause is NetworkManager D-Bus network deletion calls failing. The workaround is to switch the netplan renderer from NetworkManager to networkd.

## Key Information
- **Applies to:** Twingate Client, Linux, Ubuntu 24.04.
- **When it happens:** Mainly after upgrading from an older Ubuntu release. Also seen more rarely on fresh installs, and after network changes across sleep/wake (sleep on network1, wake on network2).
- **Cause:** NetworkManager's D-Bus network deletion calls fail, so no network path can be created for the Client. The notifier then surfaces the `auth.sock` failures.
- **Symptom check:** `twingate-notifier status` returns:
  `[ERROR] Error: auth.sock socket is not found`

## Prerequisites
- Ubuntu 24.04 with the Twingate Linux Client installed.
- sudo access to edit files in `/etc/netplan`.

## Step-by-Step (Workaround)
1. Run `ls /etc/netplan` and see which file exists.
2. If `01-network-manager-all.yaml` exists, edit it: `sudo nano 01-network-manager-all.yaml`
3. If `50-cloud-init.yaml` exists, edit it: `sudo nano 50-cloud-init.yaml`
4. If neither exists, create `01-network-manager-all.yaml`.
5. Set the contents to:
   ```yaml
   network:
     version: 2
     # renderer: NetworkManager
     renderer: networkd
   ```
6. Apply: `sudo netplan apply` (a warning may appear; the source says it is safe to ignore).
7. The notifier should prompt for authentication and open your default browser.
8. If there is no prompt, run `twingate stop` and then `twingate start`.
9. If there is still no prompt, reboot and verify the changes were applied.

## Configuration Values
- File: `/etc/netplan/01-network-manager-all.yaml` or `/etc/netplan/50-cloud-init.yaml`
- Setting: `renderer: networkd` (replaces `NetworkManager`)
- Diagnostic: `twingate-notifier status`
- Client control: `twingate stop`, `twingate start`

## Gotchas
- Edit whichever netplan file already exists; only create `01-network-manager-all.yaml` if neither is present.
- `netplan apply` may print a warning, which the source says to ignore.
- Switching the renderer to networkd changes how the host's networking is managed, so check that the machine's connectivity still works afterward. This is a general consideration, not stated in the source.
- If the prompt doesn't appear after restarting the Client, reboot and confirm the netplan change persisted.

## Related Docs
- No related links were provided in the source.