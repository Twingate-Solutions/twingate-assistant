---
source: https://www.twingate.com/docs/pulumi-aws
type: docs
fetched: 2026-12-20
source_version: 5439497121a77a3071de8d1d03eb2b0d7b33691a9e6e4a640f0a6fd841fbe601
trust: official
---

# How to Use Pulumi with AWS and Twingate

## Summary
Walks through using Pulumi (TypeScript) to deploy Twingate on AWS. It creates a VPC, a Twingate Remote Network, a Connector on an EC2 instance, a private demo server, a group, and a Resource. The tool is open source and maintained outside Twingate's product engineering teams. Support goes through the GitHub issues page (https://github.com/Twingate/pulumi-twingate/issues).

## Key Information
- Uses the `@twingate/pulumi-twingate` and `@pulumi/aws` npm packages.
- Connector runs on an EC2 instance built from the Twingate AMI (name filter `twingate/images/hvm-ssd/twingate-amd64-*`, owner `617935088040`, `mostRecent: true`).
- Connector tokens come from `TwingateConnectorTokens` and are written to `/etc/twingate/connector.conf` via EC2 `userData`. The script then runs `systemctl enable --now twingate-connector`.
- The demo server has no public IP (`associatePublicIpAddress: false`). The Connector instance has a public IP.
- Twingate Resource points to the demo server's `privateIp`, with TCP restricted to ports 22 and 80, ICMP allowed, and UDP allow-all.
- More examples: Twingate GitHub examples directory (https://github.com/Twingate/pulumi-twingate/tree/main/examples).

## Prerequisites
- Pulumi prerequisites common to all Pulumi guides
- AWS account with permission to create and delete resources
- Bash-capable OS
- Node.js (check with `node -v`)
- Twingate API key (see https://www.twingate.com/docs/getting-started-with-the-api) and tenant name (the prefix in `mycorp.twingate.com`)

## Step-by-Step
1. `mkdir twingate_pulumi_aws_demo && cd twingate_pulumi_aws_demo`
2. `pulumi new typescript` (the guide uses stack name `demo`).
3. Export AWS credentials (see below).
4. Set Pulumi config:
   - `pulumi config set twingate:apiToken YOUR_TOKEN --secret`
   - `pulumi config set twingate:network democompany`
5. Generate an SSH key with `ssh-keygen`, then run `cat <path>/aws_id_rsa.pub | pulumi config set publicKey`.
6. `npm install @pulumi/aws @twingate/pulumi-twingate`
7. Write `index.ts` with these resources:
   - `aws.ec2.KeyPair`
   - VPC `10.0.0.0/16`
   - Subnet `10.0.1.0/24`
   - Internet gateway
   - Route table and association
   - `TwingateRemoteNetwork`
   - `TwingateConnector`
   - `TwingateConnectorTokens`
   - `TwingateGroup`
   - Two `t2.micro` EC2 instances
   - `TwingateResource`
8. `pulumi preview`, then `pulumi up`.
9. In Twingate, give your user access to the newly created group.
10. Test with `ssh -i ~/.ssh/aws_id_rsa ubuntu@<demo-server-private-ip>`.
11. Clean up the infrastructure. The page says `pulumi down`, but the standard Pulumi command is `pulumi destroy`.

## Configuration Values
- Env vars: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`
- Pulumi config: `twingate:apiToken` (secret), `twingate:network`, `publicKey`
- Connector config file variables: `TWINGATE_URL`, `TWINGATE_ACCESS_TOKEN`, `TWINGATE_REFRESH_TOKEN`, `TWINGATE_LOG_ANALYTICS=v3`, `TWINGATE_LABEL_HOSTNAME`, `TWINGATE_LABEL_EGRESSIP`, `TWINGATE_LABEL_DEPLOYEDBY`

## Gotchas
- Keep `Pulumi.<stack>.yaml` (holds the encrypted secret) out of source control.
- Treat the guide as a starting point and apply production security best practices. Code samples may reference outdated software or image versions.
- The sample imports an unused `Connector` from `@pulumi/aws/mskconnect`. It can be removed.
- The code comment says the AMI owner ID is "Amazon", but it is the Twingate AMI publisher ID in the filter.
- The Connector and demo server share one subnet, and the Connector needs outbound internet access (the public IP, internet gateway and route make this work).
- The sample SSH output shows inconsistent IPs, so use your own instance's private IP.
- You must assign your user to the group, or the Resource will not be reachable.
- The tokens end up in instance user data. Consider this for production.

## Related Docs
- Getting started with the Twingate API (https://www.twingate.com/docs/getting-started-with-the-api)
- Pulumi Twingate GitHub repo examples (https://github.com/Twingate/pulumi-twingate/tree/main/examples)
- Other Pulumi guides for Twingate (prerequisites shared across them)