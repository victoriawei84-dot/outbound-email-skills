# Audiences (Constants queries)

First source US independent recruiters and headhunters, or recruiters at agencies (small agencies preferred; mid-size agencies like JetBridge are fine; no recruiters at large corporations like Apple), who personally posted a hiring opportunity within the past 30 days. Exclude large-company-backed recruiters from this cohort. Record the post URL, date, and evidence of independence or agency size and ownership. Then source verified Princeton alumni in the existing recruiter and BD audiences, including those without recent posts. Deduplicate overlapping contacts. Use the exact Audience value `Recent agency hiring` for verified first-cohort rows.


Use the cross-run rotation in SKILL.md; these sections define the queues. Each audience has one **list query** (who they are) and **signal queries** (who in that group did something recently). Defaults per search: `max_results: 20`, `max_credits: 20`. Write queries the way you'd brief a sourcer and change one thing at a time when tuning.

Who we target: solo recruiters and small teams first (50 or fewer score highest), founders hiring for their own team, and small B2B teams doing their own prospecting. Mid-size agencies up to about 1,000 people (like JetBridge, a past customer) are fine. Over 1,000 people, or an in-house recruiter at a large corporation like Apple, is Disqualified.

**Who qualifies for T1: posted a hiring post OR is a Princeton alumnus (undergrad or grad, as long as their LinkedIn education lists Princeton University in a degree Princeton offers). Either one is enough; never require both.** A Princeton alumnus needs no post, and a poster needs no Princeton. Never run a search that asks for both at once (a 2026-12-15 test spent 818 credits for 1 person). People who are both show up in both searches and are merged by dedupe.

## 0. Recent agency hiring (first)
| ID | Kind | Constants query |
|---|---|---|
| RAH | Signal | `US independent recruiters and headhunters, or recruiters at small and mid-size agencies (not large corporations), who personally posted on LinkedIn in the last 30 days about a specific role they're hiring for` |

Resume with "Find more" on the next turn for this prompt when available. Record the post URL, date and size evidence.

## 1. Princeton recruiters (after Recent agency hiring)
| ID | Kind | Constants query |
|---|---|---|
| P-R | List | `Recruiters, sourcers, recruiting agency owners and founders who do their own hiring, in the US, at companies with 50 or fewer employees, who studied at Princeton University` |
| P-R-pain | Signal | `Princeton University alumni who are recruiters or founders posting in the last 30 days that a role is hard to fill, still open, or that sourcing takes too long` |

## 2. Princeton BD
| ID | Kind | Constants query |
|---|---|---|
| P-B | List | `Princeton University alumni in the US who are founders, heads of sales or growth, or business development leads at B2B companies with 50 or fewer employees` |
| P-B-pain | Signal | `Princeton University alumni who are founders or sales leaders posting in the last 30 days about finding first customers, prospecting, or building lead lists` |
| P-B-sdr | Signal | `Princeton University alumni who are founders or heads of sales posting in the last 30 days that they're hiring SDRs or BDRs` |

## 3. Recruiters (everyone else)
| ID | Kind | Constants query |
|---|---|---|
| R-indie | List | `Independent, freelance, fractional and contract recruiters and sourcers in the US who work for themselves or run a one-person recruiting firm` |
| R-agency | List | `Owners and recruiters at US recruiting agencies with 1 to 50 employees` |
| R-role | Signal | `Recruiters and founders in the US at companies with 50 or fewer employees posting on LinkedIn in the last 14 days about a specific role they're hiring for` |
| R-open | Signal | `Recruiters and hiring managers posting in the last 14 days that a role is still open, reposted, or has been open for months` |
| R-pain | Signal | `Recruiters posting in the last 14 days about how hard sourcing is: not enough qualified candidates, the same candidates in every search, Boolean fatigue, low InMail replies, or emails that bounce` |
| R-tool | Signal | `Recruiters posting in the last 14 days that LinkedIn Recruiter, hireEZ, SeekOut, Juicebox or ContactOut is too expensive, inaccurate or not worth it` |

### In-house recruiting within the Recruiters audience

Run an employer-side list query for US talent acquisition partners, internal sourcers, founding recruiters and recruiting leads at small or midsize employers. Verify that their current job involves hiring for their own employer. Log “in-house” in Notes so results can be compared with agency outreach.

Run separate LinkedIn signal queries for these people posting in the last 30 days about (1) owning a specialist requisition with a named requirement, (2) building a new team or hiring several people in one function, (3) reviewing many applications with few qualified for interview, or (4) qualified candidates ignoring outreach. Record the author, URL, date and concrete detail. A company careers page corroborates the opening; it cannot establish who owns it or how sourcing is going.

| ID | In-house prompt (use the buyer, geography and dates above) |
|---|---|
| R-internal-list | Employer-side list query above |
| R-internal-role | Named specialist requisition |
| R-internal-team | New team or multiple hires |
| R-internal-fit | Too few qualified applicants |
| R-internal-replies | Qualified candidates ignoring outreach |

### Other hiring buyers from Recruiter ICP

Select one query per search. Replace the example role with a niche relevant to the current batch.

| Buyer | Constants query |
|---|---|
| R-retained · Retained search partner | Find US retained search partners who personally posted on LinkedIn in the past 30 days about a client mandate with a specific hard-to-find qualification. |
| R-staff · Staffing specialist | Find US technical or healthcare staffing recruiters who posted in the past month about a client search for a certified Epic analyst. |
| R-founder · Founder hiring directly | Find US startup founders who posted on LinkedIn in the past 30 days that they are personally hiring their first engineer and described what that person will build. |
| R-owner · Owner-operator hiring directly | Find US manufacturing business owners who posted in the past month asking again for referrals for a machinist opening at their own business. |
| R-hr · HR generalist handling hiring | Find US small-company HR generalists who posted in the past month about reviewing applications for their own team and explained which qualification applicants keep missing. |

Founders and owners qualify here through their hiring activity. Track the role and who is hiring. An open job alone does not establish demand for an external recruiter.

## 4. BD (everyone else)
| ID | Kind | Constants query |
|---|---|---|
| B-founder | List | `Founders and heads of sales at US B2B startups with 50 or fewer employees that sell to businesses` |
| B-pain | Signal | `Founders, sales and BD people posting in the last 14 days about how hard prospecting is: building lead lists by hand, can't find the decision-maker, or contact data that bounces` |
| B-sdr | Signal | `Founders and heads of sales at US B2B startups with 50 or fewer employees posting this month that they're hiring SDRs or BDRs` |
| B-tool | Signal | `People posting in the last 14 days that Apollo, ZoomInfo, Lusha or Seamless.ai data is outdated, bouncing or too expensive` |

### Additional BD searches

Use one buyer and one observable signal per query. Within the existing US small-B2B audience, try these independently. Include an SDR or BDR only when their own post describes hands-on prospecting. Keep a single contact row when someone qualifies through both hiring and BD; record the use case supported by the post.

| Buyer | Constants query |
|---|---|
| B-pilot · Founder doing sales | Find US B2B founders who posted on LinkedIn in the past 30 days asking for introductions to a named buyer persona for their first customer pilots. |
| B-expansion · Sales or growth lead | Find US B2B sales or growth leads who posted in the past month about entering a named industry and asked how to identify the people responsible for buying their product there. |
| B-channel · Partnerships lead | Find US B2B partnerships leads who personally posted in the past month that they are recruiting channel partners and described the type of reseller or integrator they want to meet. |
| B-research · Hands-on SDR or BDR | Find US B2B sales development reps who posted in the past month about manually mapping decision makers at target accounts and described a specific research bottleneck. |
| B-staffing · Staffing agency owner doing BD | Find US staffing agency owners who posted in the past month about looking for new client companies with hard-to-fill roles in their recruiting specialty. |

For each result capture the prospect's own post, date, and the people they want to reach. A recruiter's client-development post belongs with BD; a client mandate to find candidates belongs with recruiting. Hiring an SDR or announcing funding alone does not demonstrate difficulty finding customers.

## Signal → template
| Signal found | Template |
|---|---|
| Posted a specific role, role still open, hiring SDRs | Hiring |
| Posted sourcing or prospecting pain | Post |
| Complained about a competitor | Competitor |
| New in role (from the profile) | New role |
| Company just raised (from the profile or company) | Funding |
| Nothing | List only |

## Keeping it healthy
- **Retune** a query with under 50% relevant results (log it in Search quality with the date).
- When a prompt yields fewer than five new people in three turns, retune one filter for its next turn.
- **Recruiters with a named open role convert best.** In Artur's LinkedIn data (Nov 30 to Dec 14, 2026), notes that named the person's search from this week brought 3 signups within hours; a list-based batch with no named search brought none. Start a new rotation with the recent agency hiring query.

## Recruiter ICP examples for product demos

Rotate between candidate discovery and client discovery as the recipient's work warrants. These are examples of searches a recruiter can run in People Search. Keep job seekers out of the outreach recipient list.

- For candidate discovery, try “Software engineers posting this month that they were laid off and are open to new roles.” Use the current month and verify recent self-authored posts before describing candidates as available.
- For agency client discovery, try “Startup founders posting this month that they are hiring their first engineer” or “Founders posting recently that they are struggling to hire a GTM engineer.” Confirm whether the author explicitly asked for recruiter help before making that claim.
- The ICP's blue-collar job-seeker search produced stale and irrelevant posts, and the SaaS sales candidate search returned only one result. Check recency and relevance before reusing those angles. Rotate the role, buyer, and signal based on the recipient's actual work.
