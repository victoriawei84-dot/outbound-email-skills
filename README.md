# Outbound-email-skills 
These are Claude Code skills for running cold outbound for B2B SaaS company. The product is people search; the buyers are **recruiters** and **business development** people. The goal is as many demos as possible on the CPO's calendar. Emails go out from the CPO's account, so all copy is in the first person, without burning sending domains.

LinkedIn outreach has its own repo: [outbound-linkedin-skills](https://github.com/victoriawei84-dot/outbound-linkedin-skills). Both write to the same Notion workbook: one **Outbound** page with four pages under it (Email, LinkedIn, Weekly Review, Experiment), each holding its own databases.

## How the skills fit together

![How the skills fit together](docs/workflow.svg)

## Email templates and follow-ups

![Email templates and follow-ups](docs/email-sequence.svg)

## Repo structure

![Repo structure](docs/repo-structure.svg)

The skills follow our workflow, step by step:

```
source-prospects → dedupe-enrich → segment-and-prioritize → write-outreach → sending-guardrails → reply-handling
        └──────────────────── tracker-sync (Notion) at every step ────────────────────┘        weekly-review (Mondays)
                                   outbound-run = start here / orchestrator
```

| Skill | What it decides or does | Code |
|---|---|---|
| `outbound-run` | Start here: checks the state and runs the right step, stopping at human gates | — |
| `source-prospects` | Daily Constants signal run per persona (tool askers, competitor complaints, pain posts, hiring, new in role, funding): new people with evidence and work emails into Notion, plus a per-signal report | `references/signals.md`, Constants MCP |
| `dedupe-enrich` | One row per person; email waterfall; verification; do-not-contact filtering | `scripts/dedupe.py` |
| `segment-and-prioritize` | Intent + fit score, then **T1 / T2 / T3**: everyone gets a personalized email; you review each T1 and approve T2/T3 per batch, then the channel and template per person | `scripts/score.py` |
| `write-outreach` | A personalized, human-sounding E1 for every person (T1 also gets a 5-minute research pass on their public social profiles and a brief); T2/T3 get the template that matches their signal (new role, funding, hiring, post, competitor, asked for a tool, list only), in batches of ~80 | `copy-rules.md`, `templates.md`, `results.md`, `personalization.md`, `social-research.md` |
| `sending-guardrails` | Domains, warmup, per-inbox daily caps, LinkedIn limits, pause triggers, compliance, pre-flight | `scripts/send_plan.py` |
| `reply-handling` | Turns positive replies into CPO demos: two times + booking link, demo prep, reminder, no-show rebook; objections, suppression | — |
| `tracker-sync` | Notion workbook IDs, the status machine, bulk writes, the end-of-day reconcile | — |
| `weekly-review` | Counts demos booked/held, positives, opens and clicks per template and per source into the Experiment database; keep / extend / kill / rewrite; recalibrate tiers; plan inbox and demo capacity | uses `results.md` |

## How segmentation works (the short version)

| Tier | Score | Who it is | Treatment |
|---|---|---|---|
| **T1 Intent** | 60+ | **Asked peers which tool or stack to use** (always T1), wrote about the pain, or recently complained about a competitor, and fits | Claude researches their public social profiles (posts, writing, talks), then writes a brief and a personalized draft; **you review each one**, edit and send it yourself. LinkedIn InMail goes first; email when credits run out or the InMail gets no reply in 3 days. About 10–20% of a batch, 15 a day at most. |
| **T2 Signal** | 30–59 | Has a usable signal (engaged with a competitor, hiring trigger, new in role) | A LinkedIn invite goes first; email when over the invite caps, not accepted in 10 days, or no reply after DM3. Claude personalizes each email from their signal. **You approve the batch launch.** |
| **T3 Fit** | under 30 | Fits by title and company, with a weak or no signal | Claude personalizes each email from their company and role. **You approve the batch launch.** |
| — | very low / DQ | Students, job seekers, competitor employees, EU/UK (on hold) | Not contacted |

## Install

As a Claude Code plugin (after this repo is pushed to GitHub):

```
/plugin marketplace add victoriawei84-dot/outbound-email-skills
/plugin install constants-outbound@constants-outbound
```

Or copy the folders under `skills/` into `~/.claude/skills/` (personal) or `.claude/skills/` (one project).

**Connect Constants** (the sourcing engine). The plugin's `.mcp.json` declares the server; if you copied the skills instead, add it yourself, then sign in:

```bash
claude mcp add --scope user --transport http constants-people-search https://www.constants.io/people-search/mcp
```

```bash
claude mcp login constants-people-search
```

Scripts use only the Python standard library:

```bash
python3 scripts/dedupe.py master.csv "examples/posts.csv=A - Social post" "examples/reviews.csv=C - Competitor review"
python3 scripts/score.py master.csv scored.csv
python3 scripts/send_plan.py examples/inboxes.csv --leads 500
```

When the plugin is installed, the scripts live under the plugin root (`${CLAUDE_PLUGIN_ROOT}/scripts/`).


## Where the rules came from

We reviewed 20+ published skill sets and plugins, and **combined** the parts that fit this workflow rather than copying any one of them. Where they disagreed, we chose and noted it in the skill. Main sources:

- Growth Engine X: coldoutboundskills (first-line strategies, sequence timing, warmup)
- Corey Haines: marketingskills / cold-email (swap tests, subject-line data)
- swan-gtm/gtm-skills (give-first offer, spintax rules, breakup line)
- Kairon: outbound-skills (measured LinkedIn invite and DM data)
- ManyPI: sales-skills, and LeadMagic: gtm-skills (verification, thresholds, staged launch, reply SLAs)
- Anthropic: knowledge-work-plugins/sales (fit × intent tiering, response SLAs)
- Kenso: cold-email-skills (spam-word policy), Brandon Charleson (conditional-question CTA)
- YALC, Extruct, Eric Siu, recruiter-plugin, Michal Juhas (sourcing gates, enrichment waterfall, recruiter hiring signals)

Benchmarks in these skills come from vendor and practitioner sources and are starting points. The weekly review replaces them with our own numbers.
