# Outbound-email-skills

First source US independent recruiters and headhunters, or recruiters at agencies (small agencies preferred; mid-size agencies like JetBridge are fine; no recruiters at large corporations like Apple), who personally posted a hiring opportunity within the past 30 days. Exclude large-company-backed recruiters from this cohort. Record the post URL, date, and evidence of independence or agency size and ownership. Then source verified Princeton alumni in the existing recruiter and BD audiences, including those without recent posts. Deduplicate overlapping contacts. Use the exact Audience value `Recent agency hiring` for verified first-cohort rows.

Claude Code skills for Constants' **mass cold email**: people who fit by background and title, most of whom haven't posted anything. We start with **recruiters who posted a hiring post in the last 30 days**, then **Princeton alumni** (the sender, Artur, is one) with or without a post. Either one qualifies; nobody needs both. Then the rest of the ICP: recruiters first, then BD. Emails go out from Artur's account in the first person. The goal is positive replies, signups through a tracked free-to-try link, and live runs booked.


## How the skills fit together

![How the skills fit together](docs/workflow.svg)

## Emails: templates, formats and follow-ups

![Email templates, formats and follow-ups](docs/email-sequence.svg)

## Repo structure

![Repo structure](docs/repo-structure.svg)

```
source-prospects → dedupe-enrich → segment-and-prioritize → write-outreach → sending-guardrails → reply-handling
        └──────────── tracker-sync (Google Sheet) at every step ────────────┘        weekly-review (Mondays)
                                   outbound-run = start here
```

| Skill | What it does | Code |
|---|---|---|
| `outbound-run` | Start here: checks the state and runs the right step, stopping at your approvals | — |
| `source-prospects` | Constants searches by audience (Princeton recruiters → Princeton BD → recruiters → BD), plus a signal check: who posted a role, is hiring, or complained. Work emails; rows into the tracker | `references/audiences.md` |
| `dedupe-enrich` | Nobody twice: against the email tracker, Artur's LinkedIn/X tracker, the CRM sheet, Constants users and do-not-contact; verify emails | `scripts/dedupe.py` |
| `segment-and-prioritize` | **T1** = Princeton or posted a role (you read each email); **T2** = everyone else (you approve the batch, then it sends automatically). Template, format and batch per person | `scripts/score.py` |
| `write-outreach` | Greeting + 3 short paragraphs (personal; what Constants is and why it's better; free to try + demo link) + Artur's signature, from template × format (F1 Pain, F2 Question, F3 Example, rotated so no two emails of a day match), "fellow Princeton alum here" for alumni, the tracked free-to-try link, and the follow-up lifecycle | `templates.md`, `copy-rules.md`, `personalization.md`, `results.md` |
| `sending-guardrails` | 2 inboxes, 9 AM to 2 PM recipient time, 10 a day in weeks 1–2 then 25, 50, 60; pre-send reply and suppression checks; reply-based opt-out; pause triggers | `scripts/send_plan.py` |
| `reply-handling` | Classify replies, stop sequences, turn positives into live runs, keep do-not-contact current | — |
| `tracker-sync` | The Google Sheet (Contacts, Runs, Search quality, Learnings), status moves, the daily sync of opens, replies, clicks, signups and demos | `examples/tracker/` |
| `weekly-review` | Open rate, reply rate, positives, signups and demos by format, template, tier and audience; keep / replace / rewrite; step up volume or not | — |

## Tiers (the short version)
| Tier | Who | What you do |
|---|---|---|
| **T1** | Princeton alumni, or posted a role or hiring post in the last 30 days (either one) | Take a final look at each email before it's scheduled |
| **T2** | Everyone else who fits (most of the list) | Approve the batch (summary + 5 samples); it then sends automatically inside the ramp and the window |
| — | Students, job seekers, engineers who'd build it, companies over 200, EU/UK (held) | Not contacted |

## Set up the tracker
Create a Google Sheet "Constants Email Tracker" with four tabs, importing the CSVs in `examples/tracker/` (Contacts, Runs, Search quality, Learnings), and paste its link into `config tracker.url`. Until a Google Sheets connector is connected, Claude keeps the tabs as CSVs in `data/email-tracker/` (not committed) for you to import.

## Tech stack and where to see the numbers
Use direct Gmail for both sender inboxes. Track replies by thread, trial visits in PostHog and confirmed demos from booking records. Email opens and uninstrumented demo visits remain unknown. Use the unsubscribe-link footer and reconcile both inboxes before sending. See the [sending workflow](skills/sending-guardrails/SKILL.md). On a new checkout initialize the private suppression file with `mkdir -p data && cp -n examples/do_not_contact.csv data/do_not_contact.csv`, then reconcile historical opt-outs before sending.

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
python3 scripts/dedupe.py clean.csv "new.csv=Constants" --existing email_tracker.csv --existing linkedin_tracker.csv
python3 scripts/score.py clean.csv ranked.csv
python3 scripts/send_plan.py examples/inboxes.csv --first-send 2026-12-16 --leads 100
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
- Constants' own outbound data (Outbound Pipeline Summary, Nov 30 to Dec 14, 2026): named-search openings, "a tool you run yourself", free to try, the sample-search follow-up
- Kenso: cold-email-skills (spam-word policy), Brandon Charleson (conditional-question CTA)
- YALC, Extruct, Eric Siu, recruiter-plugin, Michal Juhas (sourcing gates, enrichment waterfall, recruiter hiring signals)

Benchmarks in these skills come from vendor and practitioner sources and are starting points. The weekly review replaces them with our own numbers.
