# Outbound-email-skills 
These are Claude Code skills for running cold outbound for B2B SaaS company. The product is people search; the buyers are **recruiters** and **business development** people. The goal is paid users, fast, without burning sending domains.

![How the skills fit together](docs/workflow.svg)

Type `/outbound-run` (or just say "run outbound") and it runs the other skills in order, stopping wherever you need to act. You can also call any single skill directly, e.g. `/weekly-review` on a Monday.

## Where everything lives

![Repo map](docs/repo-structure.svg)

The skills follow our workflow, step by step:

```
source-prospects → dedupe-enrich → segment-and-prioritize → write-outreach → sending-guardrails → reply-handling
        └──────────────────── tracker-sync (Notion) at every step ────────────────────┘        weekly-review (Mondays)
                                   outbound-run = start here / orchestrator
```

| Skill | What it decides or does | Code |
|---|---|---|
| `outbound-run` | Start here: checks the state and runs the right step, stopping at human gates | — |
| `source-prospects` | Who to look for and where: social posts, competitor engagers, trigger lookalikes, negative competitor reviews | `references/search-queries.md` |
| `dedupe-enrich` | One row per person; email waterfall; verification; do-not-contact filtering | `scripts/dedupe.py` |
| `segment-and-prioritize` | Intent + fit score, then **T1 AI draft + your edits / T2 personalized / T3 templated**, both launch-approved, then the channel and angle per person | `scripts/score.py` |
| `write-outreach` | T1 brief + draft, T2 full emails, T3 campaigns with four step-1 slots (V1 control, V2 signal + sample, V3 proof + call, V4 menu); angle testing | `copy-rules.md`, `angles.md`, `experiment-design.md`, `readout-and-sample-size.md`, `personalization.md`, `plays.md` |
| `sending-guardrails` | Domains, warmup, per-inbox daily caps, LinkedIn limits, pause triggers, compliance, pre-flight | `scripts/send_plan.py` |
| `reply-handling` | Reply types, response rules, objection handling, suppression | — |
| `tracker-sync` | Notion workbook IDs, the status machine, bulk writes, the end-of-day reconcile | — |
| `weekly-review` | Readout from the Experiment ledger: positives/trials/paid per campaign and pooled per slot; keep / extend / kill; recalibrate tiers; plan capacity | uses `readout-and-sample-size.md` |

## How segmentation works (the short version)

| Tier | Score | Who it is | Treatment |
|---|---|---|---|
| **T1 Manual** | 60+ | **Asked peers which tool or stack to use** (always T1), wrote about the pain, or recently complained about a competitor, and fits | Claude writes a brief and a full draft; you edit and send it yourself + LinkedIn. About 10–20% of a batch, 15 a day at most. |
| **T2 Assisted** | 30–59 | Has a usable signal (engaged with a competitor, hiring trigger, new in role) | Claude writes a personalized email per person + a LinkedIn connect. You take a final look and approve the launch. |
| **T3 Automated** | under 30 | Fits by title and company, with a weak or no signal | Templated campaign with four test slots (V1–V4), spintax, automated QA, capped per inbox. You take a final look and approve the launch. |
| — | very low / DQ | Students, job seekers, competitor employees, EU/UK (on hold) | Not contacted |

## Install

As a Claude Code plugin (after this repo is pushed to GitHub):

```
/plugin marketplace add victoriawei84-dot/outbound-email-skills
/plugin install constance-outbound@constance-outbound
```

Or copy the folders under `skills/` into `~/.claude/skills/` (personal) or `.claude/skills/` (one project).

Scripts use only the Python standard library:

```bash
python3 scripts/dedupe.py master.csv "examples/posts.csv=A - Social post" "examples/reviews.csv=C - Competitor review"
python3 scripts/score.py master.csv scored.csv
python3 scripts/send_plan.py examples/inboxes.csv --leads 500
```

When the plugin is installed, the scripts live under the plugin root (`${CLAUDE_PLUGIN_ROOT}/scripts/`).

## Before the first send

1. Fill in every `TODO` in `config/outbound.config.yaml`: offer, proof points, differentiators, sender, address. The copy skills refuse to invent claims.
2. Buy 5–10 lookalike domains and start warmup. Sending can't begin for 14+ days, so do this first.
3. Confirm the Notion workbook IDs in `skills/tracker-sync/SKILL.md`.
4. Prospect data (CSVs) never goes in this repo. `.gitignore` blocks `*.csv` outside `examples/`.

## Where the rules came from

We reviewed 20+ published skill sets and plugins, and **combined** the parts that fit this workflow rather than copying any one of them. Where they disagreed, we chose and noted it in the skill. The full review, with verdicts and what we took from each, is in the Notion "Skills library (research)" database. Main sources:

- Growth Engine X: coldoutboundskills (first-line strategies, sequence timing, warmup)
- Corey Haines: marketingskills / cold-email (swap tests, subject-line data, numbered-menu CTA)
- swan-gtm/gtm-skills (give-first offer, spintax rules, breakup line)
- Kairon: outbound-skills (measured LinkedIn invite and DM data)
- ManyPI: sales-skills, and LeadMagic: gtm-skills (verification, thresholds, staged launch, reply SLAs)
- Anthropic: knowledge-work-plugins/sales (fit × intent tiering, response SLAs)
- Kenso: cold-email-skills (spam-word policy), Brandon Charleson (conditional-question CTA)
- YALC, Extruct, Eric Siu, recruiter-plugin, Michal Juhas (sourcing gates, enrichment waterfall, recruiter hiring signals)

Benchmarks in these skills come from vendor and practitioner sources and are starting points. The weekly review replaces them with our own numbers.
