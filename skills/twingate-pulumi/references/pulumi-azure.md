---
source: https://www.twingate.com/docs/pulumi-azure
type: docs
fetched: 2026-12-20
source_version: a9438f40e4dd5ec054cadc630813c625d0c6fceadbaf8baab09dab8d93417ca0
trust: official
---

# How to Use Pulumi with Azure and Twingate

## Summary
Walkthrough for deploying Twingate on Azure with Pulumi (TypeScript). It provisions a Twingate Remote Network, Connector, tokens, Group, and Resource, plus an Azure Connector VM and a test web server VM. The Pulumi Twingate provider is open source and maintained outside Twingate's product engineering teams.

## Key Information
- Uses the `@pulumi/azure-native`, `@pulumi/azure`, and `@twingate/pulumi-twingate` node modules.
- Twingate resources created: `TwingateRemoteNetwork`, `TwingateConnector`, `TwingateConnectorTokens`, `TwingateGroup`, `TwingateResource`.
- Azure resources created: Resource Group, static Standard public IP, VNet (10.0.0.0/16, subnet 10.0.1.0/24), NSG (optional), two NICs, two Ubuntu VMs (Standard_B1ms).
- The Connector VM gets its tokens through a base64-encoded `userData` startup script. The script runs Twingate's official `setup.sh` from binaries.twingate.com with `TWINGATE_ACCESS_TOKEN`, `TWINGATE_REFRESH_TOKEN`, and `TWINGATE_URL`.
- The test VM serves "Hello, World!" on port 80. The Twingate Resource uses its private IP, with TCP restricted to ports 22 and 80, ICMP allowed, and UDP allow-all.
- Support for the provider is through the GitHub issues page (https://github.com/Twingate/pulumi-twingate/issues). More examples are in the GitHub examples folder (https://github.com/Twingate/pulumi-twingate/tree/main/examples).

## Prerequisites
- The general Pulumi prerequisites (see Pulumi getting started, https://www.twingate.com/docs/pulumi-getting-started).
- An Azure account with permission to create and delete resources.
- An OS that supports Bash.
- Azure CLI, Node.js/npm, and Pulumi installed.
- A Twingate API key (https://www.twingate.com/docs/getting-started-with-the-api) and your tenant name (for example `mycorp` in `mycorp.twingate.com`).

## Step-by-Step
1. `mkdir twingate_pulumi_azure_demo && cd` into it, then run `pulumi new typescript` (example values: project `demo`, stack `azure`).
2. `npm install @pulumi/azure-native @pulumi/azure @twingate/pulumi-twingate`
3. Authenticate to Azure: `az login`, `az account list`, `az account set --subscription=<id>`.
4. Configure Pulumi (see values below).
5. Write `index.ts`: import the modules, read the config, then define the Twingate resources, Azure networking, both VMs, and the Twingate Resource.
6. Run `pulumi preview`, then `pulumi up` and confirm.
7. Grant your Twingate user access to the newly created group ("azure demo group").
8. Browse to the test web server and check for "Hello, World!".
9. Tear down the infrastructure when done. The page says `pulumi down`, but the standard Pulumi command is `pulumi destroy`.

## Configuration Values
- `pulumi config set twingate:network <network>`
- `pulumi config set twingate:apiToken <token> --secret`
- `pulumi config set twingate_pulumi_azure_demo:username tgadmin`
- `pulumi config set twingate_pulumi_azure_demo:password --secret <password>`
- `pulumi config set azure-native:location uksouth`

## Gotchas
- The VM password must meet the Azure VM password requirements (https://learn.microsoft.com/en-us/azure/virtual-machines/linux/faq#what-are-the-password-requirements-when-creating-a-vm-).
- Keep the Pulumi stack config file (for example `Pulumi.demo.yaml`) out of source control, even though secrets are encrypted.
- The example NSG allows ports 22 and 80 only from the hardcoded source `88.98.90.108/32`. Change it to your own IP.
- The Resource group location is hardcoded to "UK South", separate from the `azure-native:location` config.
- The test VM uses Ubuntu 16.04 and `python -m SimpleHTTPServer`, which are outdated. Adjust them for current images.
- The Twingate Resource only works for users after they are added to the created group.
- The config namespace (`twingate_pulumi_azure_demo:`) must match your Pulumi project name for `config.require` to resolve. The guide's example project name is `demo`, so verify this.

## Related Docs
- Pulumi getting started (https://www.twingate.com/docs/pulumi-getting-started)
- Getting started with the API (https://www.twingate.com/docs/getting-started-with-the-api)
- pulumi-twingate examples (https://github.com/Twingate/pulumi-twingate/tree/main/examples)