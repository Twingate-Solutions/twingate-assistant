---
source: https://www.twingate.com/docs/rwx-with-twingate
type: docs
fetched: 2026-12-20
source_version: efd88dadecfa7c46ad46687e41978405eda5bc3b1fde32decf188556b51de4ea
trust: official
---

# Access Private Resources from RWX Sandboxes

## Summary
Connects RWX sandboxes (used by coding agents like Claude Code or Codex via `rwx sandbox exec`) to Twingate. Each sandbox authenticates as a Twingate Service and can reach only the Resources assigned to that Service. RWX's `twingate/setup` package installs the Client and performs headless setup with a Service Key.

## Key Information
- Sandbox is defined in `.rwx/sandbox.yml`; a task named `sandbox` runs `rwx-sandbox`.
- On start, RWX: (1) runs a `twingate` task calling `twingate/setup`; (2) starts the Client as a background process and waits up to 30s for `twingate status` to print `online`; (3) runs `rwx-sandbox`.
- Guide is based on the minimal sandbox.yml with image `ubuntu:26.04` and `rwx/base 1.2.1`.
- Uses RWX's default network setup; Client port requirements are in Endpoint Requirements (https://www.twingate.com/docs/endpoint-requirements).

## Prerequisites
- An RWX organization.
- RWX CLI (https://www.rwx.com/docs/cli), signed in with `rwx login`.
- A `.rwx/sandbox.yml` in the repo (create with `rwx sandbox init`).

## Step-by-Step
1. **Create a Service** in Twingate, assign the needed Resources, and generate a Service Key with a reasonable expiration.
2. **Store the key** as secret `TWINGATE_SERVICE_KEY` in an RWX vault (raw JSON from the key file):
   `rwx vaults secrets set TWINGATE_SERVICE_KEY="$(cat service-key.json)"`
3. **Edit `.rwx/sandbox.yml`**: add a `twingate` task after `code`, and update `sandbox`:
```yaml
- key: twingate
  call: twingate/setup 1.1.1
  with:
    twingate-service-key: ${{ secrets.TWINGATE_SERVICE_KEY }}

- key: sandbox
  use: [code, twingate]
  background-processes:
    - key: twingate
      run: sudo twingate start
      ready-check:
        run: '[ "$(twingate status)" = online ]'
        timeout-seconds: 30
  run: rwx-sandbox
```
4. **Verify** (from the directory containing `.rwx/sandbox.yml`):
   - `rwx sandbox exec -- twingate status` → `online`
   - `rwx sandbox exec -- twingate resources` → lists the Service's Resources
   - `rwx sandbox exec -- curl -sS -o /dev/null -w '%{http_code}\n' https://staging.internal.example.com` (replace with a real web Resource URL) → e.g. `200`

## Configuration Values
- Secret: `TWINGATE_SERVICE_KEY`
- Package: `twingate/setup 1.1.1`, input `twingate-service-key`
- Non-default vault: `${{ vaults.<vault>.secrets.TWINGATE_SERVICE_KEY }}`
- Ready-check timeout: 30 seconds
- Client log: `/var/log/twingated.log`

## Gotchas
- If the Client isn't online within 30s, the `sandbox` task fails and `rwx sandbox exec` prints the error.
- Don't test with `ping`; it isn't in the `ubuntu:26.04` image.
- For non-web Resources (e.g., databases), test with a client for that protocol.
- A locked vault or missing user access prevents the `twingate` task from reading the secret (RWX vaults locked-vaults docs: https://www.rwx.com/docs/vaults#locked-vaults).

## Troubleshooting
- Read the log: `rwx sandbox exec -- sudo cat /var/log/twingated.log`
- If the sandbox task failed, open the run linked by the CLI and check the `twingate` background process log. After fixing, start a fresh sandbox with `rwx sandbox exec --reset -- twingate status`.
- Other issues: Linux Headless Mode troubleshooting (https://www.twingate.com/docs/linux-headless#troubleshooting).

## Related Docs
- Services (https://www.twingate.com/docs/services)
- Linux Headless Mode (https://www.twingate.com/docs/linux-headless)
- RWX twingate/setup package (https://www.rwx.com/docs/packages/twingate/setup)
- Coding Agents use case (https://www.twingate.com/docs/coding-agents-use-case)
- RWX sandboxes (https://www.rwx.com/docs/sandboxes)