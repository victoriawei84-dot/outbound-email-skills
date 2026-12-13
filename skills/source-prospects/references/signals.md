# Signals per persona (Constants queries)

Each signal is one saved Constants `search_people` query. The daily run (`../SKILL.md`) runs the **daily** ones every weekday and the **weekly** ones on Mondays. Write queries the way you'd brief a sourcer, keep the time window in the query, and change one thing at a time when tuning.

Defaults per search: `max_results: 20`, `max_credits: 20`. Persona details (titles, sizes, competitors) come from `config/outbound.config.yaml`.

## Recruiters

| ID | Signal | Constants query | Runs | Source label | Tier it usually lands in | Angle |
|---|---|---|---|---|---|---|
| R-S1 | Asking which tool to use | `Recruiters and sourcers on LinkedIn, Reddit or X asking which sourcing tool or recruiting tech stack to use, posted in the last 7 days` | daily | A - Social post | T1 | R0 |
| R-S2 | Unhappy with a competitor | `Recruiters posting or replying that LinkedIn Recruiter, hireEZ, SeekOut, Juicebox or ContactOut is too expensive, inaccurate or not worth it, in the last 14 days` | daily | C - Competitor review | T1 | R3 |
| R-S3 | Sourcing pain (no tool named) | `Recruiters, sourcers and talent acquisition people on LinkedIn, Reddit or X posting or commenting in the last 7 days about how hard sourcing is right now: hard-to-fill roles, not enough qualified candidates, seeing the same candidates in every search, competing with other companies for the same talent pool, candidates every other recruiter has already messaged, Boolean search fatigue, low InMail reply rates, or candidate emails that bounce` | daily | A - Social post | T1/T2 | R2 |
| R-S4 | Hiring push | `Recruiters and founders in the US posting this month that their company is hiring 5 or more engineers` | daily | B - Lookalike | T2 | R1 |
| R-S5 | Fast-growing company | `In-house technical recruiters and talent acquisition managers in the US at companies with 50–1000 employees and strong headcount growth in the last 6 months` | weekly | B - Lookalike | T2/T3 | R1 |
| R-S6 | Just funded | `Talent acquisition leads at US startups that raised a seed to Series B round in the last 6 months` | weekly | B - Lookalike | T2/T3 | R1 |
| R-S7 | Agency recruiters | `Owners and recruiters at US recruiting agencies with 2–200 employees that place software engineers` | weekly | B - Lookalike | T3 | R4 |

## Business development

| ID | Signal | Constants query | Runs | Source label | Tier it usually lands in | Angle |
|---|---|---|---|---|---|---|
| B-S1 | Asking which tool to use | `Sales, business development and founders on LinkedIn, Reddit or X asking which prospecting tool, lead database or outbound stack to use, posted in the last 7 days` | daily | A - Social post | T1 | B0 |
| B-S2 | Unhappy with a data tool | `People posting or replying that Apollo, ZoomInfo, Lusha or Seamless.ai data is outdated, bouncing or too expensive, in the last 14 days` | daily | C - Competitor review | T1 | B3 |
| B-S3 | Prospecting pain (no tool named) | `SDRs, BDRs, sales and BD leaders and founders on LinkedIn, Reddit or X posting or commenting in the last 7 days about how hard prospecting is right now: building lead lists by hand, can't find the right decision-maker, chasing the same accounts and contacts as every competitor, lists that are worn out because everyone has already emailed them, buyers ignoring outreach, or contact data that bounces` | daily | A - Social post | T1/T2 | B3 |
| B-S4 | Hiring SDRs | `Founders and heads of sales at US B2B startups posting this month that they're hiring SDRs or BDRs` | daily | B - Lookalike | T2 | B1 |
| B-S5 | New in role | `Business development, partnerships and sales leaders in the US who started their current role in the last 90 days at B2B companies with 11–1000 employees` | weekly | B - Lookalike | T2/T3 | B2 |
| B-S6 | Just funded | `Heads of sales and founders at US B2B companies that raised a Series A or B in the last 6 months` | weekly | B - Lookalike | T2/T3 | B1 |

Pain signals (R-S3, B-S3) don't need a tool to be named: anyone saying finding people is hard counts, including fishing in the same talent pool or account list as competitors. Someone describing their own pain right now is T1; general commentary or advice is T2.

Tool askers (R-S1, B-S1) also bring in the people who reply "same question" or "following": ask for them in the query when a thread is busy (`…and the people replying that they have the same question`).

## Keeping the list healthy
- **Retune** a signal that brings 0 new people for 7 runs in a row, or under 50% fit. Change one thing (window, wording, platform) and note it under the table with the date.
- **Retire** a signal that has fed ~300 contacted people and booked no demos (from `weekly-review`).
- **Add** a signal only with an ID, a query, a cadence and a source label. Scoring reads the label.

## No per-person searches
We don't run a prospect's own search before writing to them. Their search is run live in the demo. Emails never quote a result count.
