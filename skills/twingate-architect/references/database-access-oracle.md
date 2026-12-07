---
source: https://www.twingate.com/docs/database-access-oracle
type: docs
fetched: 2026-12-06
source_version: 04b3a2e47fd68833a2e97d9ae34278da2c14baa3ebdd3260e00885c6aa1fbf34
trust: official
---

# Oracle Cloud Database Access with Twingate

## Summary
Guide for securing access to Oracle Database and OCI-managed databases (Autonomous Database, MySQL HeatWave, NoSQL) through Twingate Connectors. The goal is to avoid public endpoints and restrict inbound access to Connector IPs or a private VCN. It covers both OCI-managed and self-managed Oracle databases.

## Key Information
- Prefer private endpoints: place Connectors in the same VCN/LAN as the database and use their private IPs. Traffic stays on Oracle's internal network, so no public IP allowlisting is needed.
- Fall back to public endpoints only if necessary. Restrict access to Connector public IPs using OCI Network Security Groups or firewall rules.
- Create the Twingate Resource using the database's private IP or FQDN, and assign it to user groups.
- OCI has no native console IP allow list. Gate `cloud.oracle.com` with SSO via SaaS App Gating.

## Prerequisites
- A Twingate Remote Network with one or more Connectors deployed.
- An Oracle Database (default port 1521), Autonomous Database, MySQL HeatWave, or other OCI database service.

## Step-by-Step

**OCI-managed (Autonomous DB, etc.)**
1. Add a Resource in the Admin Console for the database host (private IP/FQDN).
2. Set the access control list to the VCN and private subnet CIDR so Connector traffic is allowed.
3. Download the wallet and unzip it. Set `DIRECTORY` in `sqlnet.ora` to the wallet's absolute path.
4. Set `TNS_ADMIN` to the wallet path and pick a TNS name from `tnsnames.ora`.
5. Connect: `sqlplus username/password@TNS_NAME`

**Self-managed Oracle Database**
1. Add a Resource with port 1521 (or the port in `listener.ora`).
2. Allow the DB port only from Connector private IPs in the firewall/security list.
3. Optional but recommended: enable Valid Node Checking, then run `lsnrctl reload`.
4. Connect: `sqlplus username/password@"//host:1521/service"`

## Configuration Values
```
# sqlnet.ora
tcp.validnode_checking = YES
tcp.invited_nodes = (1.2.3.4, 1.2.3.5)   # Connector IPs
# wallet sqlnet.ora
METHOD_DATA = (DIRECTORY="/path/to/Wallet")
```
```
export TNS_ADMIN=/path/to/Wallet
export TNS_NAME=<name_from_tnsnames.ora>
```
- Default port: 1521.
- Reload the listener: `lsnrctl reload`

## Gotchas
- Missing or invalid `tcp.invited_nodes` entries cause connection refused errors.
- `sqlnet.ora` changes require `lsnrctl reload`.
- Port mismatch: some configurations use a port other than 1521.
- Use Connector public IPs only if the Connector traverses the internet.
- Troubleshooting with Recent Activity in the Admin Console:
  - **DNS Failed**: the Connector can't resolve the hostname. Check the DNS zone is tied to the VPC, or that the DNS server is defined as a Resource.
  - **Connection Failed**: check the route, IP allow lists, and firewall rules on both ends.
  - **No Activity**: check that the Client is running, you have Resource access, and no other VPN is interfering.
- For slow connections or timeouts, check Connector health and reachability.

## Related Docs
- SaaS App Gating Guide (https://www.twingate.com/docs/saas-app-gating)
- Twingate Troubleshooting Guide (https://www.twingate.com/docs/troubleshooting)
- AWS Database Access Guide (https://www.twingate.com/docs/database-access-aws)
- Azure Database Access Guide (https://www.twingate.com/docs/database-access-azure)
- GCP Database Access Guide (https://www.twingate.com/docs/database-access-gcp)
- Connector Best Practices (https://www.twingate.com/docs/connector-best-practices)
- Security Policies Guide (https://www.twingate.com/docs/security-policies)
- Oracle: Private Endpoints in OCI (https://docs.oracle.com/en/cloud/paas/autonomous-database/serverless/adbsb/private-endpoints-autonomous.html#GUID-60FE6BFD-B05C-4C97-8B4A-83285F31D575)