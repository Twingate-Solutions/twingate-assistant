---
source: https://www.twingate.com/docs/boxlite-with-twingate
type: docs
fetched: 2026-12-16
source_version: ab99e5be48238fbf31260f039d7cc19dcb8952cdb30ad37097baa38d337f129e
trust: official
---

# Access Private Resources from BoxLite Cloud Boxes

## Summary
Connects BoxLite Cloud boxes (microVMs for AI agents' code) to Twingate as a Service, so each box reaches only the Resources assigned to that Service. The box must be created as **privileged**, and the TUN device has to be created by hand.

## Key Information
- Flow per box: create a privileged box, create `/dev/net/tun`, install the Client, run headless setup with the key on stdin, run `twingate service-start` (no systemd), then poll `twingate status` until `online` (every 5 seconds, up to 24 times).
- Only traffic to the Service's Resources goes through Twingate; other traffic goes to the internet as before.
- The page has a Python `connect_to_twingate` helper and CLI equivalents.

## Prerequisites
- `BOXLITE_API_KEY`. The CLI also needs `BOXLITE_REST_URL=https://api.boxlite.ai`.
- The `boxlite` Python SDK, or a CLI version that has `boxlite api`.
- Privileged boxes turned on for your BoxLite Cloud organization (ask BoxLite if unsure).
- Default outbound network access.

## Step-by-Step
1. Create a Service, assign Resources, and generate a Service Key with a reasonable expiration.
2. Give your code the key as `TWINGATE_SERVICE_KEY` from your own secret store.
3. Create the box with `privileged` set (`AdvancedBoxOptions(privileged=True)` in Python). In the box, create the TUN device, install the Client from binaries.twingate.com, then connect:
   ```bash
   sudo mkdir -p /dev/net && sudo mknod /dev/net/tun c 10 200
   printf '%s' "$TWINGATE_SERVICE_KEY" | sudo twingate setup --headless -
   sudo twingate service-start
   ```
4. Verify with `twingate resources` and `curl` to a web Resource.

## Gotchas
- **Don't use a BoxLite Secret for the key.** Inside the box it is a placeholder; the value is added only to outbound HTTPS request headers.
- Boxes stop after 15 idle minutes by default. A restarted box keeps the Client and key but loses `/dev/net/tun`, and the Client isn't running. Run `sudo twingate stop`, recreate the device if it is missing, then run `sudo twingate service-start`. To avoid stops during long work, set `auto_stop`.
- Keep `twingate setup` out of checkpoints and custom images, or the key is saved in them.
- Without `privileged`, the Client can't create its interface even after `mknod`. Create a new box.
- An outbound allow list can break the install or connections. Blocked hosts resolve to `0.0.0.0`.
- `Invalid or unreadable service key`: the value must be the raw JSON from the key file.
- Log: `sudo tail /var/log/twingated.log`.

## Related Docs
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements)
- BoxLite network access (https://docs.boxlite.ai/manage-sandbox/network-access)
