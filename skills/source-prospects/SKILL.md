---
name: source-prospects
description: Build raw prospect lists for Constance from four places (people who posted about the pain, people engaging with competitor content, title lookalikes with a trigger, and negative competitor reviews), each saved as a labeled CSV. Use when starting a new batch, when the pipeline is thin, or when someone asks where to find recruiters or BD people to contact.
---

# Source prospects

Sourcing decides most of the result. A great email to the wrong person still fails. Pick **who** to contact by the strongest evidence that they have the problem right now, and only then by title.

Read `config/outbound.config.yaml` for personas, titles, pains, triggers and competitors. Use `references/search-queries.md` for ready-made searches.

## The four sources (labels must match exactly; scoring reads them)

| Label | What it is | Typical tier | Notes |
|---|---|---|---|
| `A - Social post` | People who **wrote** about the pain on LinkedIn, X or Reddit | T1 | Highest intent. Capture the exact post text, link and date. |
| `A - Competitor engager` | People who **commented on or reacted to** posts by competitors or category voices | T2 | In published LinkedIn data, "engaged with someone else's post" was the best-converting reason to reach out. Comments beat likes. 30–50% of engagers are peers, vendors or students, so qualify them. |
| `B - Lookalike` | Title + company filters, **plus a trigger** | T2/T3 | Never title-only. Add a trigger such as open roles, new in role, funding or SDR hiring. |
| `C - Competitor review` | 1–3 star reviews of competitors (G2, Capterra, Reddit threads), last 6 months | T1/T2 | Keep only complaints Constance actually solves. Record the reviewer's name, title, company and the complaint *paraphrased*. |

Use **Constance itself** for B (and to find contact routes for A and C) whenever it can. It's free, and it lets the email truthfully say the list came from Constance.

## Signals per persona (what to look for)

**Both personas, highest priority:** asked peers which tool or stack to use ("best sourcing tool?", "what's your recruiting tech stack?", "alternative to ZoomInfo?", "is SeekOut worth it?"). They're choosing a tool right now. Search for these first (`references/search-queries.md`) and include commenters who say they have the same question. They score straight into T1.

**Recruiters**
- Wrote about sourcing pain: hours spent per req, Boolean fatigue, InMail response rates, bounced candidate emails, LinkedIn Recruiter seat cost, "any tool recommendations".
- Hiring triggers at their company: 5+ open roles; a role open 60+ days or posted more than once ("failed hire"); 3+ new roles in one department (team build-out); funding in the last 6 months.
- Agency recruiters and agency owners: they pay for their own tools and decide fast.
- People who comment on posts by sourcing tools (hireEZ, SeekOut, Juicebox, Gem) or by recruiting voices.

**BD**
- Wrote about list-building pain: stale data, bounces, wrong contacts, data-tool cost.
- New in a BD or partnerships role in the last 90 days.
- Their company is hiring SDRs/BDRs (pipeline is the bottleneck), or opening a new market.
- People who comment on posts by Apollo, ZoomInfo, Clay and similar, or by outbound voices.
- Recent funding (they need pipeline).

## How to run a batch

1. **Probe before you fill.** For each source, pull 20–40 rows, read them, and count how many truly fit. Under 50% fit means fixing the query (titles, exclusions, keywords) before pulling more.
2. **Fill** up to the batch size the week's capacity can handle (`sending-guardrails` → `send_plan.py`). A first market test needs about 200–300 people per persona; more is waste until the angle is proven.
3. **Capture per row:** name, title, company, company domain, LinkedIn URL, location, and for A/C rows the signal text, link and date (and the competitor). Leave email blank. `dedupe-enrich` finds it.
4. **One or two people per company** at most for a single campaign (the most relevant buyer first).
5. **Save** one CSV per source, e.g. `2026-12-15_posts.csv`, and pass each to `dedupe-enrich` with its label.

## Tools (pick what's connected; none are required)

- **LinkedIn post authors and engagers:** an Apify actor for LinkedIn post engagers, or a vendor API (Unipile, Crustdata, AnySite). Don't scrape from the founder's main account; LinkedIn's terms forbid scraping and the account is at risk.
- **X / Reddit:** native search with the queries in `references/search-queries.md`. Reddit gives candid complaints; for those users, take a public LinkedIn or company only if their profile states it. Don't try to unmask anonymous accounts.
- **Reviews:** G2 and Capterra review scrapers (Apify), filtered to 1–3 stars, last 180 days, the competitor list in config.
- **Lookalikes:** Constance, then Prospeo or the Apollo plugin, filtered by config titles, company size, US, and a trigger.
- **Job-post triggers:** job-board APIs (Greenhouse, Ashby, Lever boards) or LinkedIn Jobs for open-role counts and post dates.

## Don't
- Don't pull personal data you don't need (home address, personal phone, family).
- Don't contact people who only posted *as job seekers* (open to work). They aren't buyers.
- Don't source from competitors' customer lists obtained in any non-public way.
- Don't copy review text into emails. It stays in the tracker as context only.

## Report back
Give rows per source, the probe fit rate per source, the search or query used (save it in Notion → Sourcing log), and anything that looked off.
