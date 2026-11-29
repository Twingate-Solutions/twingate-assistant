---
source: https://help.twingate.com/articles/5202917932-connector-upgrade-produces-gpg-error-in-apt
type: help
fetched: 2026-11-29
source_version: b162b75d5ecd552b7f829913d853a1715baf531638f8a0b7306adc0a23de0fc3
trust: official
---

# Connector Upgrade Produces GPG Error in APT

**Source:** https://help.twingate.com/articles/5202917932-connector-upgrade-produces-gpg-error-in-apt

## Summary
Running `sudo apt update` on an Ubuntu or Debian host with a Twingate Connector installed via APT can fail with a `NO_PUBKEY` GPG error. The fix is to install the current Twingate signing key into a dedicated keyring and point the APT repository entry at it with `signed-by`. The older workaround of `trusted=true` is no longer needed.

## Key Information
- Error symptom: `W: GPG error: https://packages.twingate.com/apt InRelease: The following signatures couldn't be verified because the public key is not available: NO_PUBKEY 5C363F09A9174A9E`
- Cause: an outdated repository configuration, or a missing current Twingate signing key.
- Current configuration uses a dedicated keyring at `/usr/share/keyrings/twingate-client-keyring.gpg` plus the APT `signed-by` option.
- Older guidance recommended adding `trusted=true` to the repo entry. This should not normally be required now.

## Prerequisites
- Ubuntu or Debian host with the Twingate Connector installed via APT
- `sudo` access
- Packages: `curl`, `gpg`, `ca-certificates`

## Step-by-Step
1. Install the required utilities:
   `sudo apt install -y curl gpg ca-certificates`
2. Install the signing key (confirm replacement if prompted to overwrite an existing keyring):
   ```
   curl -fsSL https://packages.twingate.com/apt/gpg.key \
     | sudo gpg --dearmor -o /usr/share/keyrings/twingate-client-keyring.gpg
   ```
3. Update the repository configuration:
   ```
   echo "deb [signed-by=/usr/share/keyrings/twingate-client-keyring.gpg] https://packages.twingate.com/apt/ * *" \
     | sudo tee /etc/apt/sources.list.d/twingate.list
   ```
4. Optionally verify: `cat /etc/apt/sources.list.d/twingate.list`
5. Refresh APT: `sudo apt update`. The `NO_PUBKEY` error should be gone.

## Configuration Values
- Keyring file: `/usr/share/keyrings/twingate-client-keyring.gpg`
- Repo file: `/etc/apt/sources.list.d/twingate.list`
- Repo line: `deb [signed-by=/usr/share/keyrings/twingate-client-keyring.gpg] https://packages.twingate.com/apt/ * *`
- Key URL: `https://packages.twingate.com/apt/gpg.key`

## Gotchas
- Remove or avoid `trusted=true` from older configurations. Use `signed-by` instead.
- If the error persists, duplicate or outdated Twingate repo entries may conflict. Find them with:
  ```
  grep -R "packages.twingate.com" \
    /etc/apt/sources.list \
    /etc/apt/sources.list.d/ 2>/dev/null
  ```
  Review any multiple results for duplicate or conflicting entries.
- The key-install step pipes `curl` output into `gpg --dearmor`, not into a shell. It only writes a keyring file.

## Related Docs
- None linked in the source.