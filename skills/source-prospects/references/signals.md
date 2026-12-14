# Signals per persona (Constants queries)

Each signal is one saved Constants `search_people` query, **on LinkedIn only** (Reddit and X bring anonymous, low-volume people we can't reach). The daily run (`../SKILL.md`) runs the **daily** ones every weekday, the **weekly** ones on Mondays, and 4 **rotation** signals on Mondays (see Rotation). Write queries the way you'd brief a sourcer, keep the time window in the query, and change one thing at a time when tuning.

Defaults per search: `max_results: 20`, `max_credits: 20`. Persona details (titles, sizes, competitors) come from `config/outbound.config.yaml`.

## Recruiters

**Who we target:** solo recruiters and sourcers (independent, freelance, fractional, contract) and teams of 50 or fewer. Bigger teams already pay for enterprise tools (LinkedIn Recruiter, hireEZ, SeekOut). Lookalike queries say the size; post-based queries don't, and `segment-and-prioritize` scores the size afterwards (over 200 employees: Disqualified).

| ID | Signal | Constants query | Runs | Source label | Tier it usually lands in | Template |
|---|---|---|---|---|---|---|
| R-S1 | Asking which tool to use | `Recruiters and sourcers on LinkedIn asking which sourcing tool or recruiting tech stack to use, posted in the last 7 days` | daily | A - Social post | T1 | Ask |
| R-S2 | Unhappy with a competitor | `Recruiters posting or replying that LinkedIn Recruiter, hireEZ, SeekOut, Juicebox or ContactOut is too expensive, inaccurate or not worth it, in the last 14 days` | daily | C - Competitor review | T1 | Competitor |
| R-S3 | Sourcing pain (no tool named) | `Recruiters, sourcers and talent acquisition people on LinkedIn posting or commenting in the last 7 days about how hard sourcing is right now: hard-to-fill roles, not enough qualified candidates, seeing the same candidates in every search, competing with other companies for the same talent pool, candidates every other recruiter has already messaged, Boolean search fatigue, low InMail reply rates, or candidate emails that bounce` | daily | A - Social post | T1/T2 | Post |
| R-S4 | Hiring push | `Recruiters and founders in the US at companies with 50 or fewer employees posting this month that they're hiring 5 or more people` | daily | B - Lookalike | T2 | Hiring |
| R-S5 | Fast-growing company | `In-house recruiters, talent leads and founders who do their own hiring, in the US, at companies with 10–50 employees and strong headcount growth in the last 6 months` | weekly | B - Lookalike | T2/T3 | Hiring |
| R-S6 | Just funded | `Talent acquisition leads and founders who do their own hiring at US startups with 50 or fewer employees that raised a pre-seed to Series A round in the last 6 months` | weekly | B - Lookalike | T2/T3 | Funding |
| R-S7 | Small agencies | `Owners and recruiters at US recruiting agencies with 1–50 employees` | weekly | B - Lookalike | T3 | List only |
| R-S16 | Independent recruiters | `Independent, freelance, fractional and contract recruiters and sourcers in the US who work for themselves or run a one-person recruiting firm` | weekly | B - Lookalike | T3 | List only |
| R-S8 | Role still open | `Recruiters, talent leads and hiring managers on LinkedIn posting in the last 14 days that a role is still open, has been reposted, or has been open for months` | rotation | A - Social post | T1/T2 | Post |
| R-S9 | Asking for referrals | `Recruiters and founders on LinkedIn asking their network in the last 7 days for referrals or names for a specific role they're hiring for ("know anyone who…", "tag someone who…")` | rotation | A - Social post | T1 | Post |
| R-S10 | Scarce talent | `Recruiters posting in the last 14 days about how few candidates exist for niche roles, such as AI/ML researchers, security-cleared engineers, clinicians, bilingual sales or skilled trades` | rotation | A - Social post | T2 | Post |
| R-S11 | Evaluating a competitor | `Recruiters on LinkedIn in the last 14 days asking about, comparing or trialing Juicebox, Noon AI, SeekOut, hireEZ, Gem or Metaview` | rotation | C - Competitor review | T1 | Competitor |
| R-S12 | Budget and renewals | `Talent acquisition leaders posting in the last 14 days about recruiting budget planning for next year, tool renewals or cutting recruiting software spend` | rotation | A - Social post | T1/T2 | Ask |
| R-S13 | Team of one | `Solo or first in-house recruiters at startups ("team of one", "first recruiting hire") posting in the last 30 days about their workload or setting up recruiting from scratch` | rotation | A - Social post | T2 | Post |
| R-S14 | New talent leader | `Heads of talent, recruiting leads and talent acquisition managers in the US at companies with 50 or fewer employees who started their current role in the last 90 days` | rotation | B - Lookalike | T2 | New role |
| R-S15 | VC talent partners | `Talent partners and portfolio talent leads at venture capital firms who help their portfolio companies hire` | rotation | B - Lookalike | T2 | List only |

## Business development

| ID | Signal | Constants query | Runs | Source label | Tier it usually lands in | Template |
|---|---|---|---|---|---|---|
| B-S1 | Asking which tool to use | `Sales, business development and founders on LinkedIn asking which prospecting tool, lead database or outbound stack to use, posted in the last 7 days` | daily | A - Social post | T1 | Ask |
| B-S2 | Unhappy with a data tool | `People posting or replying that Apollo, ZoomInfo, Lusha or Seamless.ai data is outdated, bouncing or too expensive, in the last 14 days` | daily | C - Competitor review | T1 | Competitor |
| B-S3 | Prospecting pain (no tool named) | `SDRs, BDRs, sales and BD leaders and founders on LinkedIn posting or commenting in the last 7 days about how hard prospecting is right now: building lead lists by hand, can't find the right decision-maker, chasing the same accounts and contacts as every competitor, lists that are worn out because everyone has already emailed them, buyers ignoring outreach, or contact data that bounces` | daily | A - Social post | T1/T2 | Post |
| B-S4 | Hiring SDRs | `Founders and heads of sales at US B2B startups with 50 or fewer employees posting this month that they're hiring SDRs or BDRs` | daily | B - Lookalike | T2 | Hiring |
| B-S5 | New in role | `Business development, partnerships and sales leaders in the US who started their current role in the last 90 days at B2B companies with 50 or fewer employees` | weekly | B - Lookalike | T2/T3 | New role |
| B-S6 | Just funded | `Heads of sales and founders at US B2B companies with 50 or fewer employees that raised a pre-seed to Series A round in the last 6 months` | weekly | B - Lookalike | T2/T3 | Funding |
| B-S7 | Asking for intros | `Sales, BD people and founders on LinkedIn asking their network in the last 7 days for an introduction to someone at a specific company or to a specific type of buyer` | rotation | A - Social post | T1 | Ask |
| B-S8 | Entering a new market | `Founders and sales or BD leaders posting in the last 30 days that their company is expanding into a new region, industry or customer segment` | rotation | A - Social post | T2 | Hiring |
| B-S9 | Enrichment costs | `RevOps, sales ops and growth leaders on LinkedIn in the last 14 days saying Clay credits, waterfall enrichment or contact data costs too much or is hard to manage` | rotation | C - Competitor review | T1 | Competitor |
| B-S10 | Event prospecting | `Sales and BD people posting in the last 14 days about which buyers to meet at an upcoming conference or trade show, or asking who else is attending` | rotation | A - Social post | T2 | Post |
| B-S11 | Founder-led sales | `Founders of B2B startups posting in the last 30 days about doing sales themselves, finding their first customers or working out who their buyer is` | rotation | A - Social post | T2 | Post |
| B-S12 | Looking for partners | `Partnerships and channel managers posting in the last 30 days that they're looking for partners, resellers, agencies or integration partners` | rotation | A - Social post | T2 | Hiring |
| B-S13 | Lead-gen and outbound agencies | `Owners of lead generation, outbound and appointment-setting agencies posting in the last 30 days about building lists for clients or finding new clients` | rotation | B - Lookalike | T2 | List only |

Pain signals (R-S3, B-S3) don't need a tool to be named: anyone saying finding people is hard counts, including fishing in the same talent pool or account list as competitors. Someone describing their own pain right now is T1; general commentary or advice is T2.

Tool askers (R-S1, B-S1) also bring in the people who reply "same question" or "following": ask for them in the query when a thread is busy (`…and the people replying that they have the same question`).

## Rotation (new signals, weekly, a few at a time)
Credits are limited, so the signals marked `rotation` don't all run every week. Each Monday, run the **4** rotation signals that ran longest ago (2 recruiter, 2 BD), at `max_results: 20`, `max_credits: 20`. After 3 runs each, `weekly-review` keeps the ones that brought fit people and drops the rest. A rotation signal that books a demo moves to `weekly` or `daily`.

## Keeping the list healthy
- **Retune** a signal that brings 0 new people for 7 runs in a row, or under 50% fit. Change one thing (window, wording, platform) and note it under the table with the date.
- **Retire** a signal that has fed ~300 contacted people and booked no demos (from `weekly-review`).
- **Add** a signal only with an ID, a query, a cadence and a source label. Scoring reads the label.

## No per-person searches
We don't run a prospect's own search before writing to them, and emails never promise a result for them. In the demo we run a search live together. Emails never quote a result count.
