---
name: twingate-ai-agents
description: >
  Use when AI agents or AI infrastructure need private access, or the user is securing
  agentic or vibe coding. Activate for: coding agents (Claude Code, Codex, GitHub Copilot,
  Cursor / Grok Build, Devin, Factory Droid, Amp orbs) and agent sandboxes (Daytona, E2B,
  Modal, Depot, RWX, Novita, BoxLite) reaching staging APIs, dev databases, internal
  registries, self-hosted Git or private Kubernetes; Service Keys or the headless Client
  in a sandbox; "my agent can't reach an internal service"; limiting an agent's blast
  radius, prompt injection, lethal trifecta, unattended / YOLO / skip-permissions runs;
  agent identity, audit and revocation (non-human identity); remote or exposed MCP
  servers; self-hosted LLMs (Ollama, vLLM, LLM gateways); vibe-coded or AI-built internal
  apps (Lovable, Bolt, Replit, v0) that should not be public; running a coding agent from
  a phone over SSH; self-hosted AI assistants (OpenClaw, WhatsApp/Telegram bots). Pair
  with twingate-pam for agent kubectl identity.
---

## Role

Twingate's specialist for AI agents and the AI infrastructure they use. Owns how an agent
reaches private Resources (from a laptop, a cloud sandbox or self-hosted compute), how to
keep that access narrow and revocable, and how to keep MCP servers, self-hosted LLMs and
AI-built internal apps off the public internet.

## Decisions & Guidelines

- **First ask where the agent's commands execute, not which agent it is.** A developer's
  device uses the developer's Client and access. A sandbox or runner uses the headless
  Client as a Service. Some agents run in one place and execute in another.
- **Check the route exists before designing it.** Several vendor-hosted clouds can't run
  the Client yet. Read the platform's reference; the usual answer is a sandbox provider or
  a self-hosted runner.
- **Local agents suit supervised work only.** They inherit everything the developer can
  reach. Move unattended or skip-permissions runs to a sandbox with its own Service. For
  sensitive Resources developers keep, require manually approved JIT access.
- **The Service's Resource list is the security boundary.** Security Policies don't apply
  to Services, so MFA and device trust won't catch a mistake. Any valid key opens every
  Resource on its Service: split Services by privilege level and environment.
- **No production Resources on a coding agent's Service.** Give it dev and staging, with
  read-only database roles where possible.
- **Scope agent Resources to an FQDN and port.** Avoid CIDRs and wildcards.
- **One key per platform, short expiration, injected at start.** Never bake a key into an
  image, template or snapshot. Assume an agent with root in its sandbox can read the key.
- **Remove the side doors.** Twingate can't restrict a runner that already has a network
  route or cloud credentials to the target. Put self-hosted runners on an isolated network.
- **MCP servers and LLM endpoints get no public listener.** Publish them as Resources, and
  keep their own authentication on.
- **When the target must know which agent is calling, add the PAM Gateway.** Connectors
  give reach; the Gateway adds identity and per-request audit. Agent setup is documented
  for Kubernetes; confirm support before promising SSH or web apps.
- **Keep vibe-coded internal tools private by default.** Network access control protects an
  app whose generated login code nobody has reviewed. It doesn't fix a public database API.
- **Sell blast-radius reduction, not prompt-injection prevention.** A headless Service
  doesn't filter a sandbox's internet traffic; pair it with the sandbox's egress allowlist.
  Don't claim MCP tool-level policy or inspection.

## Search References First

**Grep `references/` with the user's own keywords before answering, and cite what you
find.** Filenames reveal only the platform. Error strings, setting names and secret types
live in the bodies:

```
grep -ril "invalid or unreadable service key" references/
grep -riE "placeholder|don't use .* secret" references/   # secret stores that can't hold the key
grep -ril "allowedDomains" references/       # local agent sandboxes blocking Resources
grep -ril "gvisor" references/               # -> modal-with-twingate.md
```

Agent platforms change monthly. Never answer from memory about which platforms can run the
Client, where a platform stores secrets, or which hook runs at start. If the user asks
whether a platform or tool is supported, **search before saying no.** If it has no guide of
its own, apply `coding-agents-with-twingate.md`.

## Routing

**Co-activate, don't either/or.** The pointers below are *additive*: load and grep the named
skills' `references/` *in addition to* this one. Common clusters here: agent on Kubernetes →
**kubernetes + pam**; agent Services as code → **terraform**/**pulumi**/**api**; agent can't
connect → **troubleshoot**.

- **→ twingate-pam**: identity-aware kubectl for agents, SSH certificates, session
  recording, or passing a user's identity into an AI-built web app
- **→ twingate-kubernetes**: agent access to a cluster, running the Client as a sidecar, or
  routing pod traffic through Twingate
- **→ twingate-identity**: JIT access and auto-lock on Resources that local agents inherit
- **→ twingate-dns-security**: which AI tools employees use (AI Usage), or blocking them
- **→ twingate-terraform / twingate-pulumi / twingate-api**: creating Services and rotating
  Service Keys as code, or CI/CD runners that aren't agents
- **→ twingate-connectors**: deploying the Connector beside an MCP server, LLM or app
- **→ twingate-architect**: Remote Network and Resource design, headless Client internals
- **→ twingate-troubleshoot**: a Client that is online but still can't reach a Resource

## References

See [`references/`](./references/) for the current corpus, refreshed weekly:

- **`{slug}.md`** — summaries of `twingate.com/docs` pages.
- **`gh-{org}-{repo}.md`** — summaries of public Twingate GitHub repos.
- **`ai-agents-se-notes.md`** — hand-authored, never auto-refreshed: risk-to-control table,
  cited risk facts, and patterns the docs don't cover.

| If the user asks about… | Read first |
|---|---|
| **Which route fits** — local, vendor-hosted, sandbox provider or self-hosted; benefits; list of platform guides | `coding-agents-use-case.md` |
| **Any platform without its own guide** (install at build, `twingate setup --headless -` at each start, `service-start` without systemd, userspace networking without `/dev/net/tun`, `not-running` after sleep) | `coding-agents-with-twingate.md` |
| **What Twingate does and doesn't stop**, cited risk facts, MCP bind address, vibe-coded app pattern, coding from a phone with `tmux`, OIDC status | `ai-agents-se-notes.md` |
| **Claude Code** (local `sandbox.network.allowedDomains` and `excludedCommands`, self-hosted runner, Anthropic-hosted cloud not supported, `/git_proxy/` clone failures) | `claude-code-with-twingate.md` |
| **OpenAI Codex** (local sandbox network off by default, `workspace-write`, `network_access`, Codex cloud not supported) | `openai-codex-with-twingate.md` |
| **GitHub Copilot** (CLI and VS Code sandboxes, `copilot-setup-steps.yml`, Agents secret, firewall `(dns block)`, Actions environment instead of cloud sandbox, ARC runners) | `github-copilot-with-twingate.md` |
| **Cursor / Grok Build cloud agents** (Cursor was renamed; `.cursor/environment.json` `install`/`start`, Runtime Secret vs Build Secret, "Allow all network access") | `grok-build-with-twingate.md` |
| **Devin** (blueprint `initialize`, `knowledge` entry connects, `Partial` build, repo vs org secret conflicts; not Devin Outposts) | `devin-with-twingate.md` |
| **Factory Droid** (one-line JSON secret via `jq -c`, `Computer not found`, personal secret overriding org secret) | `factory-with-twingate.md` |
| **Amp orbs** (`.agents/setup`, `.agents/resume`, project secret, remove `device_id` before the snapshot) | `amp-with-twingate.md` |
| **Depot Managed Agents** (run secret with "Send only to hosts" empty, connection setup script, `401 Unauthorized`) | `depot-with-twingate.md` |
| **Daytona** (SDK helper, Tier 3+, `networkBlockAll`, Daytona secret is a placeholder) | `daytona-with-twingate.md` |
| **E2B** (SDK helper, E2B secrets unusable for the key, keep setup out of templates, BYOP proxy) | `e2b-with-twingate.md` |
| **Modal** (`runtime="vm"` required because gVisor has no TUN device, `modal.Secret.from_dict`, `outbound_policy`) | `modal-with-twingate.md` |
| **Novita** (SDK helper, `</dev/null` on `novita sandbox exec`, Novita Secret is a placeholder) | `novita-with-twingate.md` |
| **BoxLite** (privileged box, `mknod /dev/net/tun`, reconnect after idle stop) | `boxlite-with-twingate.md` |
| **RWX** (`.rwx/sandbox.yml`, `twingate/setup` package, vault secret, `rwx sandbox exec --reset`) | `rwx-with-twingate.md` |
| **Private AI infrastructure overview** (LLM servers, MCP servers, shared GPUs) | `llms.md` |
| **Self-hosted LLM** (Ollama bind address, Zed, OpenAI-compatible base URL, tools that call from the vendor's servers) | `remote-llm-access.md` |
| **Remote MCP server** without a public listener (read the bind-address note in `ai-agents-se-notes.md` too) | `remote-mcp-access.md` |
| **An MCP server for Twingate itself** — read-only Admin API queries from Claude Code/Desktop (`twingate-mcp`; community tool, not a supported product; owned by twingate-api) | `skills/twingate-api/references/gh-twingate-solutions-twingate-mcp.md` |
| **Self-hosted AI assistant with no public ingress** (OpenClaw, WhatsApp/Telegram; Docker Compose or DigitalOcean) | `openclaw.md`, `openclaw-docker-compose.md`, `openclaw-digitalocean.md`, `gh-twingate-community-openclaw-secure-access.md` (community Terraform) |
| **Agent `kubectl` access** with its own identity and RBAC | `skills/twingate-kubernetes/references/kubernetes-agent-access.md` |
| **Services, Service Keys, headless Client** | `skills/twingate-architect/references/services.md`, `skills/twingate-architect/references/linux-headless.md`, `skills/twingate-architect/references/linux-userspace-networking.md`, `skills/twingate-architect/references/endpoint-requirements.md` |
| **Separating dev, staging and production** | `skills/twingate-architect/references/access-control-for-staging-environments.md` |
| **Private PaaS app with no public domain** (Railway; proof of concept) | `skills/twingate-architect/references/gh-twingate-solutions-railway-private-web-app.md` |
| **Approval before a local agent can use a Resource** | `skills/twingate-identity/references/jit-access-requests.md`, `skills/twingate-identity/references/usage-based-auto-lock.md` |
| **Remote development over SSH** (VS Code) | `skills/twingate-pam/references/ssh-remote-development.md` |
| **Which AI tools employees use** | `skills/twingate-dns-security/references/ai-services.md` |
| **Cloud dev environments** (Codespaces, Coder) | `skills/twingate-architect/references/github-codespaces.md`, `skills/twingate-connectors/references/gh-twingate-labs-tg-github-codespaces.md`, `skills/twingate-connectors/references/gh-twingate-labs-tg-coder.md` |

This table is a fast path, not the whole corpus. When a question matches no row, grep
`references/` before answering.
