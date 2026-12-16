---
source: https://www.twingate.com/docs/llms
type: docs
fetched: 2026-12-06
source_version: 2ece2ec2bc338c133a5e02117cc72cccedb2cc5fb00ffe05a83b500ab38be129
trust: official
---

# AI and LLM Access with Twingate

## Summary
This page is an overview of using Twingate to securely reach private AI infrastructure: remote LLM servers (Ollama, vLLM, etc.), AI coding assistants, and Model Context Protocol (MCP) servers. It outlines use cases, benefits, and a high-level getting-started flow, and points to two detailed guides.

## Key Information
- Use cases: remote LLM servers on private GPU hosts, coding assistants connecting to private LLM endpoints, MCP servers connecting assistants to internal tools/data/APIs, shared AI resources for distributed teams, and centralized GPU cost optimization.
- Security: zero trust access, no public IPs required for LLM/MCP servers, Groups and Security Policies for granular control, audit via Twingate Analytics.
- Performance: peer-to-peer connections for low latency; split tunneling so only AI traffic goes through Twingate.
- Simplicity: no VPN config files or routing tables; Connectors deploy near AI infrastructure.
- Detailed guides:
  - Remote LLM Access covers configuring LLM servers (e.g., Ollama) for network access, creating Resources for GPU servers, connecting coding assistants, and troubleshooting.
  - Remote MCP Access covers MCP basics, deploying MCP servers on private networks, configuring assistants to connect via Twingate, and security best practices.

## Prerequisites
- A Twingate account/network with Admin Console access.
- A private LLM or MCP server endpoint.
- A host on the same network as the AI servers for the Connector.

## Step-by-Step
1. Deploy a Connector on the same network as your AI servers. See Quick Start: Deploy a Connector (https://www.twingate.com/docs/quick-start#deploy-a-connector).
2. Create Resources for your LLM or MCP server endpoints (https://www.twingate.com/docs/resources).
3. Grant access to appropriate users or groups (https://www.twingate.com/docs/groups).
4. Configure your AI tools to connect through Twingate (the page gives no specifics; see the guides).
5. Monitor usage through Twingate Analytics (https://www.twingate.com/docs/analytics) in the Admin Console.

## Configuration Values
None specified on this page. Endpoint/port settings (e.g., for Ollama) are in the Remote LLM Access guide.

## Gotchas
- This is an overview only; server binding/network exposure settings and tool configuration are in the linked guides.
- The Connector must be able to reach the AI servers on their network.
- Access is governed by Group membership and Security Policies, so users without a grant cannot reach the Resource.

## Related Docs
- Remote LLM Access Guide (https://www.twingate.com/docs/remote-llm-access)
- Remote MCP Access Guide (https://www.twingate.com/docs/remote-mcp-access)
- Twingate Architecture (https://www.twingate.com/docs/how-twingate-works)
- Security Policies (https://www.twingate.com/docs/security-policies)
- Privileged Access Management (https://www.twingate.com/docs/privileged-access-management): protocol-aware security for MCP and other services
- Service Accounts (https://www.twingate.com/docs/service-accounts-guide): headless access for automated AI workloads
- Twingate Subreddit (https://www.reddit.com/r/twingate/)