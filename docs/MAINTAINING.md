# Maintaining a fork of twingate-assistant

This document is for people who want to **fork the project and customize it** — change skill content, route different docs to different skills, run the auto-update pipeline against their own documentation site, or extend the plugin for a Twingate-adjacent product.

If you just want to install and use the upstream plugin, see the [README](../README.md). If you want to contribute back upstream, see [CONTRIBUTING.md](../CONTRIBUTING.md) for SKILL.md conventions and the PR checklist.

---

## What this project actually is

A Claude Code plugin made up of:

- **Skills** — domain expertise modules (one per Twingate domain) that load automatically when relevant topics come up in a Claude Code session.
- **Agents** — orchestrating sub-agents that combine multiple skills for end-to-end deployment workflows.
- **Reference files** — auto-generated summaries of the live Twingate documentation, refreshed weekly by a GitHub Action.
- **Pipeline scripts** — Python scripts that fetch the docs and help-center sitemaps plus GitHub repos and wikis, summarize changed pages via the Claude API, and write summaries to the right skill's `references/` directory.

The plugin is just files — no server, no MCP component, no built-in live API calls (any Twingate API call runs only in the admin's session after their explicit approval — see CLAUDE.md rule 7). Everything ships as Markdown, YAML, and a handful of Python scripts that run inside the GitHub Action, plus `twingate-onboarding/scripts/status.py`, which runs read-only in the user's session.

---

## Architecture

```text
twingate-assistant/
├── .claude-plugin/
│   └── plugin.json               # Plugin manifest
├── skills/                       # 11 domain expertise skills + twingate-onboarding (process skill)
│   ├── twingate-{domain}/
│   │   ├── SKILL.md              # Evergreen identity + guidelines (hand-authored)
│   │   └── references/           # Auto-generated doc summaries (pipeline-managed)
│   └── twingate-onboarding/
│       └── guides/               # Hand-authored process guides — the pipeline never writes here
├── agents/                       # 7 orchestrating subagents
│   ├── twingate-se.md
│   ├── deployment-reviewer.md
│   ├── aws-deployer.md
│   ├── azure-deployer.md
│   ├── gcp-deployer.md
│   ├── network-designer.md
│   └── pam-deployer.md
├── scripts/                      # Auto-update pipeline
│   ├── update_references.py     # Orchestrator
│   ├── fetch_sitemap.py         # Sitemap XML parser
│   ├── summarize_docs.py        # Claude API summarizer
│   ├── diff_docs.py             # New/removed doc detection
│   ├── github_repos.py          # GitHub repo and wiki discovery
│   ├── github_summarize.py      # GitHub summarization
│   ├── reference_links.py       # Truncation check + link maintenance
│   ├── reference_lint.py        # Unsafe-content scan before each write
│   ├── url_safety.py            # Fetch allowlist
│   ├── pipeline_metrics.py      # Per-run metrics
│   ├── doc_mapping.yaml         # Doc URL → skill routing
│   ├── test_pipeline.py         # Local test harness (no API key required)
│   └── requirements.txt
├── .github/workflows/
│   └── update-docs.yml          # Weekly cron GitHub Action
└── docs/
    ├── MAINTAINING.md           # ← this file
    └── twingate-context-template.md
```

### Design principles

1. **Evergreen knowledge is hand-authored and never overwritten.** SKILL.md files contain only identity, guidelines, and routing rules. The pipeline writes only to `references/`.
2. **Skills are expertise; agents are orchestrators.** Agents reference skills; they do not duplicate skill content.
3. **GitHub repos are referenced at runtime, not bundled.** Skills instruct Claude Code to clone or inspect external repos when needed.
4. **The two sitemaps and the GitHub API are the sources of truth for discovery.** `doc_mapping.yaml` routes known docs and repos; new ones are caught on each run.
5. **The pipeline is idempotent.** It commits nothing when nothing has changed.

---

## The auto-update pipeline

A weekly GitHub Action (`.github/workflows/update-docs.yml`) keeps every skill's `references/` directory current.

Each run:

1. Fetches the docs and help-center sitemaps, and lists repos in the four Twingate GitHub orgs.
2. Diffs it against the previous sitemap snapshot and `doc_mapping.yaml`.
3. For each new or changed doc, crawls the page and extracts the canonical text.
4. Summarizes the page via the Claude API (Sonnet model, summaries under 500 words).
5. Writes the summary to the appropriate skill's `references/` directory.
6. Opens a PR if anything changed; exits silently if nothing did.

Unmapped docs and unmapped GitHub repos are routed to `_triage/` for manual review. To clear a triage item:

- **It belongs to a skill:** add a `docs:` entry (URL) or `repos:` entry (`full_name`) to `doc_mapping.yaml`, move the file into that skill's `references/` and delete its `<!-- triage: unassigned -->` line, and add a row for it to the skill's `## References` table. For a repo, also update its `doc_path` in `scripts/.repo_state.json`. Add an `auto_assign_patterns` entry if the URL starts a new family of pages.
- **It has no useful content:** add the URL to `exclude:` or the repo to `exclude_repos:`, then delete the file. Deleting it without excluding it only brings it back on the next run.

Two zero-LLM safeguards run on every pass (`scripts/reference_links.py`):

- **Truncated summaries are rejected and repaired.** A new summary that stops mid-output (an unclosed markdown link, bracket or code fence) is not written. An existing reference that looks truncated is re-summarized even when its source is unchanged; a GitHub repo or wiki is re-summarized in full rather than as a delta against the truncated text.
- **Stale Twingate links are maintained (Step 4.75).** Every `twingate.com/docs` and `help.twingate.com` link in a generated reference body is checked against this run's sitemaps plus the mapped URLs. A link to a renamed page is rewritten through `link_aliases:` in `doc_mapping.yaml`. Anything else is probed over HTTP: a redirect into a live page is rewritten to it, a 404/410 markdown link becomes plain text, and an error keeps the link. Frontmatter `source:` URLs are never touched, and the step is skipped if the sitemaps return fewer than 50 URLs. When Twingate renames a page, add an `old: new` entry to `link_aliases:`.

The pipeline requires one secret: `ANTHROPIC_API_KEY`. Set it as a repository secret in your fork.

### Running the pipeline locally

#### Without an API key (recommended for testing)

`scripts/test_pipeline.py` runs every pipeline step and uses the Claude Code CLI (`claude --print`) as the summarization engine instead of the Anthropic SDK — no API key needed.

```bash
cd scripts
pip install -r requirements.txt

# Fetch the sitemap, diff against doc_mapping.yaml, print what would be sent to Claude:
python test_pipeline.py

# Test a specific URL:
python test_pipeline.py --url https://www.twingate.com/docs/how-twingate-works

# End-to-end: summarize via Claude Code CLI and write the reference file:
python test_pipeline.py --claude-code --url https://www.twingate.com/docs/how-twingate-works

# Process N docs in sequence from the mapping:
python test_pipeline.py --claude-code --count 3
```

#### With an Anthropic API key (production pipeline)

```bash
cd scripts
pip install -r requirements.txt

export ANTHROPIC_API_KEY=your_key_here          # Linux/macOS
# $Env:ANTHROPIC_API_KEY = "your_key_here"      # Windows PowerShell

python update_references.py
```

Cost: a full first-run seed covers more than 400 pages plus the GitHub repos. Weekly runs re-summarize only what changed. Actual token counts and cost per run are recorded in `docs/metrics/`.

---

## Customizing your fork

### Change what a skill teaches

Edit the `SKILL.md` file directly. The pipeline never overwrites it. See [CONTRIBUTING.md](../CONTRIBUTING.md) for the identity format if you're rewriting from scratch.

Whatever product you fork this for, the frontmatter caps are hard: a skill `description` must be **≤ 1024 characters** and a `name` **≤ 64 characters** — enforced by the [Agent Skills spec](https://agentskills.io/specification), so an over-cap skill warns or fails to load. See [CONTRIBUTING.md](../CONTRIBUTING.md#updating-a-skillmd) for the full rules.

### Add a new skill

1. Create `skills/twingate-{domain}/SKILL.md` using the identity format.
2. Create `skills/twingate-{domain}/references/` with at least one placeholder file.
3. Add the new skill to `scripts/doc_mapping.yaml` mapping URLs to it.
4. Add the skill name to any agent `skills:` frontmatter that should preload it.

### Route different docs to different skills

Edit `scripts/doc_mapping.yaml`:

```yaml
- url: https://www.twingate.com/docs/some-feature
  skill: twingate-{domain}
  keywords:
    - keyword1
    - keyword2
```

After editing, verify routing with:

```bash
python scripts/test_pipeline.py --url https://www.twingate.com/docs/some-feature
```

### Point the pipeline at a different documentation site

If you're forking for a Twingate-adjacent product or a private documentation source:

1. Add your docs host to `_ALLOWED_ORIGINS` in `scripts/url_safety.py`, and set your sitemap under `sources:` in `scripts/doc_mapping.yaml`.
2. Replace the `docs:` entries in `scripts/doc_mapping.yaml` with mappings appropriate to your docs.
3. Re-run `python scripts/update_references.py` (or wait for the weekly Action).

### Change the update cadence

Edit the `cron:` schedule in `.github/workflows/update-docs.yml`.

---

## Tests, linting, type checking

Local development tools only — not enforced in CI:

```bash
pytest scripts/tests/ -q
ruff check scripts/
mypy scripts/ --ignore-missing-imports
```

All HTTP and Claude API calls are mocked in the test suite, so tests run offline.

---

## License

Apache 2.0. Forks must preserve the [LICENSE](../LICENSE) file and attribution.
