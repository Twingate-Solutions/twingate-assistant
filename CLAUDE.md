# CLAUDE.md — twingate-assistant

## What This Project Is

A public Claude Code plugin that turns Claude Code into a Twingate implementation specialist. Customers install the plugin and their sessions gain deep ZTNA domain expertise — architecture knowledge, deployment playbooks, IaC generation, troubleshooting, and current documentation awareness. The plugin contains 12 skills (11 domain expertise modules plus the `twingate-onboarding` process skill that runs guided end-to-end deployments), 7 agents (orchestrating subagents), reference files (auto-updated doc summaries), and Python scripts for a GitHub Action that refreshes doc summaries weekly via the Claude API. Hosted at `Twingate-Solutions` org, Apache 2.0 license.

## Architecture

```
twingate-assistant/
├── .claude-plugin/
│   ├── marketplace.json                # Marketplace listing
│   └── plugin.json                     # Plugin manifest
├── skills/                             # 11 domain skills + 1 process skill
│   ├── twingate-onboarding/            # Guided end-to-end deployment (process skill)
│   │   ├── SKILL.md
│   │   ├── guides/                     # Hand-authored process guides + phases/ playbooks (never pipeline-written)
│   │   ├── assets/                     # deployment.template.yaml
│   │   ├── examples/                   # Example state files (also test fixtures)
│   │   └── scripts/status.py           # Read-only phase-gate report (PEP 723, pinned PyYAML)
│   ├── twingate-architect/             # Core ZTNA architecture & design
│   │   ├── SKILL.md                    # Evergreen knowledge + instructions
│   │   └── references/                 # Auto-generated doc summaries
│   ├── twingate-connectors/            # Connector deployment across platforms
│   ├── twingate-terraform/             # Terraform provider usage
│   ├── twingate-pulumi/                # Pulumi provider
│   ├── twingate-kubernetes/            # K8s operator, Helm, routing
│   ├── twingate-pam/                   # Privileged Access Management (Gateway: K8s, SSH, web apps)
│   ├── twingate-identity/              # IdP, SCIM, policies, device trust
│   ├── twingate-ai-agents/             # AI agents, sandboxes, MCP, LLMs
│   ├── twingate-api/                   # GraphQL API & automation
│   ├── twingate-dns-security/          # DNS filtering, exit networks
│   └── twingate-troubleshoot/          # Diagnostics decision tree
├── agents/                             # 7 orchestrating subagents
│   ├── twingate-se.md                  # Senior SE — primary orchestrator
│   ├── deployment-reviewer.md          # Read-only pre-build review of a deployment plan
│   ├── aws-deployer.md                 # AWS-specific guidance
│   ├── azure-deployer.md               # Azure-specific guidance
│   ├── gcp-deployer.md                 # GCP-specific guidance
│   ├── network-designer.md             # Topology & resource planning
│   └── pam-deployer.md                 # Privileged Access Management setup
├── scripts/                            # Auto-update pipeline
│   ├── update_references.py            # Orchestrator (sitemaps + GitHub source)
│   ├── fetch_sitemap.py                # Sitemap XML parser (multi-source: docs + help)
│   ├── summarize_docs.py               # Claude API summarizer + frontmatter builder
│   ├── diff_docs.py                    # New/removed doc detection
│   ├── github_repos.py                 # GitHub org/repo/wiki discovery, zero-LLM
│   ├── github_summarize.py             # GitHub delta/full summarization (LLM)
│   ├── pipeline_metrics.py             # Per-run token/time/cost metrics
│   ├── reference_links.py              # Truncation check + Twingate link maintenance (zero-LLM)
│   ├── reference_lint.py               # Prompt-injection / unsafe-content scan before each write
│   ├── url_safety.py                   # Fetch allowlist + safe_get
│   ├── run_batch.py                    # Manual batch runner
│   ├── test_pipeline.py                # Local test harness (no API key)
│   ├── backfill_frontmatter.py         # One-time frontmatter backfill (dry-run default)
│   ├── doc_mapping.yaml                # Multi-source (sources:) + doc/repo → skill routing
│   ├── requirements.in                 # Source for requirements.txt
│   └── requirements.txt
├── .github/workflows/
│   └── update-docs.yml                 # Weekly cron GH Action
├── docs/
│   ├── MAINTAINING.md                  # Pipeline maintenance guide
│   ├── twingate-context-template.md    # Schema for per-repo context files
│   └── metrics/                        # Committed per-run pipeline/GitHub metrics (.jsonl)
├── LICENSE                             # Apache 2.0
├── CONTRIBUTING.md
└── README.md
```

**Key architecture notes:**
- Skills contain evergreen knowledge (SKILL.md, hand-authored, never auto-updated) + dynamic references (references/, auto-generated weekly)
- **Process skills** (currently `twingate-onboarding`) own a workflow, not a product domain. Their hand-authored material lives in `guides/`, which the pipeline never writes; they hold no product facts and route every fact to the domain skills' `references/`
- Agents are lightweight subagent .md files that orchestrate skills for specific deployment scenarios
- The auto-update pipeline crawls two sitemaps (`www.twingate.com/docs`, `help.twingate.com`) plus GitHub repos/wikis across four Twingate orgs, summarizes via Claude API (Sonnet), and writes to references/ with source provenance frontmatter
- GitHub repos (Terraform provider, Helm charts, K8s operator, gateway) are referenced at runtime, not bundled — and also discovered/summarized directly by the pipeline (see `github_repos.py`)

## Tech Stack

| Concern | Choice |
|---|---|
| **Language** | Markdown (skills/agents), Python 3.12+ (scripts) |
| **HTTP client** | requests |
| **HTML parsing** | beautifulsoup4 + lxml |
| **AI API** | anthropic Python SDK (Sonnet for summarization) |
| **Config** | YAML (doc_mapping.yaml) |
| **Linting** | ruff |
| **Type checking** | mypy |
| **Testing** | pytest |
| **Packaging** | requirements.txt (scripts only — plugin itself is just files) |
| **CI** | GitHub Actions |

## Project Structure

```
twingate-assistant/
├── CLAUDE.md                           ← you are here
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── .claude-plugin/
│   ├── marketplace.json
│   └── plugin.json
├── skills/
│   ├── twingate-onboarding/
│   │   ├── SKILL.md
│   │   ├── guides/
│   │   │   └── phases/
│   │   ├── assets/
│   │   ├── examples/
│   │   └── scripts/
│   │       └── status.py
│   ├── twingate-architect/
│   │   ├── SKILL.md
│   │   └── references/
│   ├── twingate-connectors/
│   │   ├── SKILL.md
│   │   └── references/
│   ├── twingate-terraform/
│   │   ├── SKILL.md
│   │   └── references/
│   ├── twingate-pulumi/
│   │   ├── SKILL.md
│   │   └── references/
│   ├── twingate-kubernetes/
│   │   ├── SKILL.md
│   │   └── references/
│   ├── twingate-pam/
│   │   ├── SKILL.md
│   │   └── references/
│   ├── twingate-identity/
│   │   ├── SKILL.md
│   │   └── references/
│   ├── twingate-ai-agents/
│   │   ├── SKILL.md
│   │   └── references/
│   ├── twingate-api/
│   │   ├── SKILL.md
│   │   └── references/
│   │       ├── graphql-schema.graphql        # hand-placed SDL snapshot (authoritative)
│   │       ├── graphql-schema-reference.md   # curated guide to the SDL
│   │       └── graphql-recipes.md            # copy-and-adapt query/mutation snippets
│   ├── twingate-dns-security/
│   │   ├── SKILL.md
│   │   └── references/
│   └── twingate-troubleshoot/
│       ├── SKILL.md
│       └── references/
├── agents/
│   ├── twingate-se.md
│   ├── deployment-reviewer.md
│   ├── aws-deployer.md
│   ├── azure-deployer.md
│   ├── gcp-deployer.md
│   ├── network-designer.md
│   └── pam-deployer.md
├── scripts/
│   ├── update_references.py
│   ├── fetch_sitemap.py
│   ├── summarize_docs.py
│   ├── diff_docs.py
│   ├── github_repos.py
│   ├── github_summarize.py
│   ├── pipeline_metrics.py
│   ├── reference_links.py
│   ├── reference_lint.py
│   ├── url_safety.py
│   ├── run_batch.py
│   ├── test_pipeline.py
│   ├── backfill_frontmatter.py
│   ├── doc_mapping.yaml
│   ├── .repo_state.json          # per-repo GitHub state, generated at runtime
│   ├── requirements.in
│   ├── requirements.txt
│   └── tests/
│       ├── conftest.py
│       ├── test_fetch_sitemap.py
│       ├── test_diff_docs.py
│       ├── test_summarize_docs.py
│       ├── test_update_references.py
│       ├── test_frontmatter.py
│       ├── test_backfill_frontmatter.py
│       ├── test_github_repos.py
│       ├── test_github_summarize.py
│       ├── test_onboarding_status.py
│       ├── test_pipeline_metrics.py
│       ├── test_reference_lint.py
│       ├── test_test_pipeline.py
│       ├── test_url_safety.py
│       └── test_reference_links.py
├── .github/
│   └── workflows/
│       └── update-docs.yml
└── docs/
    ├── MAINTAINING.md
    ├── twingate-context-template.md
    └── metrics/                   # pipeline-runs.jsonl, github-runs.jsonl
```

## Git Policy

**Claude Code must NEVER run any git commands.** No `git add`, `git commit`, `git push`, `git checkout`, `git stash`, or any other git operation. All version control is handled manually by the maintainer. When work is complete, prompt the user to review and commit.

## Code Style & Conventions

### SKILL.md Files

SKILL.md files follow the **identity format** — a lean document that answers: *Who are you? What decisions do you help with? What are your guidelines?* The authoritative source of technical facts is `references/`, not the skill body. Illustrative examples in the body (a short YAML/JSON/HCL/CLI snippet that shows the *shape* of a thing) are fine — they are examples, not the canonical spec, and the skill must still force a reference check (`## Search References First`) so exact values, current versions, and field names are read from `references/` rather than copied from the example.

#### Frontmatter Hard Limits (Non-Negotiable)

These are enforced by the [Agent Skills specification](https://agentskills.io/specification) and validated by spec-conformant loaders (e.g. `pi.dev`, `skills-ref validate`). An oversized field warns or **fails to load** — it is not a soft style guideline. Confirmed against Anthropic's [Agent Skills docs](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) (Sep 2026).

| Field | Hard limit | Other rules |
|---|---|---|
| `name` | **≤ 64 characters** | Lowercase `a-z`, `0-9`, hyphens only. No leading/trailing/consecutive hyphens. Must match the parent directory name. Must not contain `anthropic` or `claude`. No XML tags. |
| `description` | **≤ 1024 characters** | Non-empty. No XML tags. Count the *rendered* string — a folded `>` block still counts every character it unfolds to. |
| `compatibility` (if used) | ≤ 500 characters | Optional; omit unless the skill has real environment requirements. |

**Rules:**

- **The cap is 1024, not ~1064 or any rounder number.** Measure before committing. A description at 1000–1024 has almost no headroom — a one-word trigger addition can push it over.
- Claude Code additionally truncates the combined `description` text at 1536 chars in its skill listing, but that is a soft runtime truncation on a *different* surface. **The binding requirement is the 1024-char spec cap**, because this plugin must load under spec-conformant validators, not only inside Claude Code.
- To verify locally: `python -c "import re,sys; t=open(sys.argv[1],encoding='utf-8').read(); m=re.search(r'description:\s*>?\s*\n((?:  .*\n)+)',t); print(len(' '.join(l.strip() for l in m.group(1).splitlines())))" skills/<name>/SKILL.md` — or just paste the rendered description into any character counter.

**Length:** keep the *prose* lean (Role + Decisions & Guidelines ≈ 400 words). The `## References` routing table is navigation, not content, and is exempt — a skill owning 70–150 references legitimately runs 800–2000 words total. Never pad the prose; never truncate the routing table to hit a word count. **Every file in `references/` must be reachable from the routing table** — an unnamed reference is an invisible one.

**Required sections (in order):**

```markdown
---
name: twingate-{domain}
description: >
  {Pushy trigger description — aggressive claim of ownership. Use imperative:
  "Use when...", "Load when...", "Activate for..."}
---

## Role

One short paragraph. Who this skill is. What domain it owns. What problems it solves.
No technical facts — just identity and scope.

## Decisions & Guidelines

Bulleted list of opinionated guidelines this skill enforces. These are the things a
domain expert would say that are NOT derivable from reading a doc page — tradeoffs,
anti-patterns, default recommendations, when to escalate.

## Search References First

Mandate grepping `references/` with the user's own keywords BEFORE answering, with
2–3 concrete `grep -ril "{keyword}" references/` examples using strings verified to
actually appear in that skill's reference bodies. State that filenames reveal only the
topic — vendor names, tool names, error strings, and API details live in the bodies.
Include: "If the user asks whether tooling exists for X, **search before saying no.**"
(For twingate-troubleshoot, make this error-string-oriented: grep the user's literal
error text before theorizing.)

## Routing

When to hand off to another skill or agent. Keeps the skill from over-reaching.

- **→ twingate-{other}**: when X, Y, Z is the real question
- **→ twingate-troubleshoot**: when the user reports a symptom rather than a design question

## References

Open with the file-kind taxonomy (omit kinds the skill has none of):

- **`{slug}.md`** — summaries of `twingate.com/docs` pages.
- **`{numeric-id}-{slug}.md`** — Twingate help-center articles: symptom-shaped support
  content, exact error strings, per-OS gotchas.
- **`gh-{org}-{repo}.md`** / **`-wiki.md`** — public Twingate GitHub repos: SE/community
  tooling, reference implementations, providers, operators.

Then a `| If the user asks about… | Read first |` routing table covering EVERY file in
`references/`. Rules:

- **Each `gh-*` reference gets its own row**, bolding the distinguishing capability and
  naming the vendor/tool/platform keywords buried in its body (a filename scan misses
  them). Flag experimental / reference-only / archived repos as such rather than
  implying support.
- **Help articles may be grouped by symptom cluster**, but still name each file so all
  are reachable.
- Cross-skill references use the full path `skills/{other-skill}/references/{file}.md`.
- Close with a note that the table is a fast path, not the whole corpus, and to grep
  when a question matches no row.
```

**What does NOT belong in SKILL.md:**

- `## Evergreen Knowledge` sections — move genuine guidelines to `## Decisions & Guidelines`, delete pure technical facts
- `## Common Patterns` — delete if it's just doc regurgitation; keep only opinionated choices
- `## Anti-Patterns` — fold into `## Decisions & Guidelines` as negative guidelines
- Long bullet lists explaining how the product works — that's what `references/` is for

**Illustrative examples are allowed.** A short snippet (YAML, JSON, HCL, a CLI invocation) used to show the *shape* of a config or command is fine in the body. What's disallowed is the body becoming the authoritative, exhaustive spec — long fact dumps, full option catalogs, or values a reader would copy verbatim without checking. The test: an example that says "roughly like this, verify the specifics in `references/`" stays; content that reads as "this is the complete, current, only way" moves to `references/`. The `## Search References First` mandate must remain intact regardless.

**Other conventions:**

- Description must be "pushy" — aggressively claim trigger conditions per Anthropic guidance, **but never past the 1024-character hard cap** (see Frontmatter Hard Limits above). Pushiness is bounded by the cap, not the other way around: cut the least-load-bearing trigger keywords first.
- Reference files using relative paths: `[guide](./references/file.md)`
- Use imperative form in guidelines

### Agent .md Files
- YAML frontmatter with `name`, `description`, `tools`, and `skills` fields
- **Frontmatter limits:** `name` uses lowercase letters and hyphens only and must not contain `:` (reserved for plugin-scoped ids). Claude Code subagents do **not** enforce the 1024-char skill cap on `description`, but there is a cumulative ceiling: when the combined descriptions of all custom subagents exceed **15,000 tokens**, Claude Code warns at startup. Keep each agent description tight for that reason — all seven current agents sit well under 800 chars; do not let them balloon.
- Body contains the system prompt — role definition, workflow, guardrails
- Agents orchestrate; skills hold the authoritative detail. Illustrative examples (a sample task definition, an NSG/firewall rule, an IdP setup outline, a config snippet) are acceptable in an agent body to make guidance concrete — provided the agent still forces a reference check (`## When to Verify` / `## Search References First`) and cites the owning skill's reference for exact values. Do not turn an agent into a second copy of a skill's reference corpus.
- Agents never write a `twingate-onboarding` state file (`deployment.yaml`); they return proposals to the main conversation, which is its only writer.

### Process Skills (`twingate-onboarding`)
- Same frontmatter limits and section intent as domain skills, but the file table points at `guides/` (hand-authored process material) instead of `references/`. Every guide carries the `<!-- manual-reference: do-not-overwrite -->` marker.
- Guides contain **no Twingate product facts** (ports, console paths, API shapes, provider arguments). They point to the owning domain skill and the grep keywords to use — never to a specific reference filename, because generated filenames change.
- `## Source of Truth — Search References First` replaces the domain skills' `## Search References First`, with grep examples verified against the sibling references.
- Ship only scripts that are identical for every customer (currently `status.py`: read-only, offline, PEP 723 with pinned deps). Deployment scripts, API calls and IaC are generated per engagement, never stored in the plugin.

### Python Scripts (auto-update pipeline and skill scripts)
- Python 3.12+ — modern type hints (`str | None`), match statements
- Minimal dependencies: requests, beautifulsoup4, anthropic, pyyaml, lxml
- Type hints on every function signature
- Docstrings on every public function
- `if __name__ == "__main__"` guard on every script

### General
- No secrets in any file — API keys go in GH Action secrets or env vars
- UTF-8 encoding, LF line endings

## Key Design Rules (Non-Negotiable)

1. **Evergreen knowledge is hand-authored and never auto-overwritten.** The pipeline only writes to `references/` directories.
2. **Skills are expertise, agents are orchestrators.** Agents route to skills for authoritative implementation detail; a skill's `references/` remains the single source of truth. Illustrative examples in an agent body (a sample snippet showing the shape of a config or command) are permitted — what's prohibited is an agent becoming a parallel copy of a skill's reference corpus, or presenting inline content as the authoritative spec. The agent must always force a reference check (`## When to Verify` / `## Search References First`) and cite the owning skill's reference for exact values.
3. **Descriptions must be pushy — but a skill `description` is hard-capped at 1024 characters and a `name` at 64.** Aggressively claim trigger conditions per Anthropic guidance, within those caps. The 1024-char limit is enforced by the Agent Skills spec and spec-conformant loaders (a skill over the cap warns or fails to load); it is not negotiable and is not ~1064. See **Frontmatter Hard Limits** under Code Style & Conventions. When pushiness collides with the cap, the cap wins — trim keywords, never exceed 1024.
4. **GitHub repos are referenced, not bundled.** Skills instruct CC to clone/inspect at runtime.
5. **Two sitemaps plus the GitHub API are the sources of truth for discovery.** `doc_mapping.yaml`'s `sources:` list declares both sitemaps (`www.twingate.com/docs`, `help.twingate.com`); sitemap diff catches new pages on either. GitHub repos are discovered independently — live, on every run — across the four Twingate orgs via the GitHub API (`github_repos.discover_org_repos`), not via a static list; `doc_mapping.yaml`'s `repos:` section only routes a discovered repo to a skill.
6. **GraphQL SDL ships statically.** Hand-placed snapshot at `skills/twingate-api/references/graphql-schema.graphql`, with the curated `graphql-schema-reference.md` and `graphql-recipes.md` derived from it. Refresh all three together when the schema changes.
7. **No MCP server. Live API calls only with the admin's approval.** Claude may run Twingate API calls in the admin's environment (Claude Code, local Cowork) only after showing the exact plan and getting an explicit yes; reads use the narrowest token available; the token comes from an env var and never appears in chat, state files, or generated code. The plugin ships no complete deployment scripts.
8. **twingate-se agent always starts with environment assessment.**
9. **Privileged Access Management (PAM) skill is expansion-ready.** Gateway-based Kubernetes, SSH and web-app access today, structured for future protocols. PAM was called Identity Firewall (IDFW) until November 2026; keep the old name only as a trigger keyword in the PAM skill and agent. "PAM" here never means Linux Pluggable Authentication Modules.
10. **Auto-update pipeline is idempotent.** No commits when nothing changes.
11. **One deployment order, plugin-wide:** tenant → IdP connected and groups provisioned (SCIM) → Remote Networks → Connectors → Resources → group/resource access → pilot → rollout and hardening. Skills and agents that describe sequencing must agree with it.

## Plugin Manifest Quick Reference

```json
{
  "name": "twingate-assistant",
  "description": "Twingate ZTNA implementation assistant — architecture, deployment, IaC, troubleshooting",
  "version": "YYYY.DOY.patch",
  "author": { "name": "Twingate Solutions Engineering" },
  "repository": "https://github.com/Twingate-Solutions/twingate-assistant",
  "license": "Apache-2.0"
}
```

## Skill Quick Reference

| Skill | Key Topics |
|---|---|
| twingate-onboarding | Guided end-to-end deployment: intake, Q&A, state file, phase gates, admin tasks, agent delegation |
| twingate-architect | Architecture, how it works, DNS, P2P, encryption, use cases |
| twingate-connectors | Deployment (all platforms), upgrades, metrics, logging, HA |
| twingate-terraform | Provider resources, SE reference modules |
| twingate-pulumi | Pulumi provider, reference scripts |
| twingate-kubernetes | Helm chart, operator, CRDs, routing, kubectl |
| twingate-pam | Gateway, K8s/SSH/web-app privileged access, CAs, session recording, Gateway TF |
| twingate-identity | IdP configs, SCIM, security policies, device trust, groups, JIT |
| twingate-ai-agents | Coding agents, agent sandboxes, MCP, self-hosted LLMs, vibe-coded apps, agent identity |
| twingate-api | GraphQL API, CLI tools, schema, Twingate Labs |
| twingate-dns-security | DNS filtering, exit networks, DoH, browser security |
| twingate-troubleshoot | Failure diagnostics: device, DNS, connector, firewall |

## Agent Quick Reference

| Agent | Role | Skills Preloaded |
|---|---|---|
| twingate-se | Senior SE orchestrator, environment assessment | all |
| deployment-reviewer | Read-only pre-build review of a deployment plan | onboarding, architect, connectors, identity, api, pam, ai-agents |
| aws-deployer | AWS deployment specialist | all |
| azure-deployer | Azure deployment specialist | all |
| gcp-deployer | GCP deployment specialist | all |
| network-designer | Remote network topology planner | all |
| pam-deployer | Privileged Access Management implementation | all |

## Toolchain (Local Only)

ruff, mypy, and pytest are local development tools — **they are not published in the GitHub Action or any committed workflow.** Run them locally when building out Python scripts to validate correctness before committing, but do not add lint/type/test gates to `.github/workflows/`.

To run locally during development:

```bash
.venv/Scripts/ruff check scripts/ skills/twingate-onboarding/scripts/
.venv/Scripts/mypy scripts/ --ignore-missing-imports
.venv/Scripts/mypy skills/twingate-onboarding/scripts/ --ignore-missing-imports
.venv/Scripts/pytest scripts/tests/
```
