---
name: segment-and-prioritize
description: Rank every email prospect, put Princeton alumni and people who just posted a role in Tier 1 (you read each email before it goes) and everyone else who fits in Tier 2 (you approve the batch, then it sends automatically), pick each person's template and format, and group T2 into batches. Use after dedupe-enrich, or when someone asks who goes first, who gets a personal look, or what's in the next batch.
---

# Segment and prioritize

First source US independent recruiters and headhunters, or recruiters at agencies (small agencies preferred; mid-size agencies like JetBridge are fine; no recruiters at large corporations like Apple), who personally posted a hiring opportunity within the past 30 days. Exclude large-company-backed recruiters from this cohort. Record the post URL, date, and evidence of independence or agency size and ownership. Then source verified Princeton alumni in the existing recruiter and BD audiences, including those without recent posts. Deduplicate overlapping contacts. Use the exact Audience value `Recent agency hiring` for verified first-cohort rows.


## Constants workspace

Use only the Constants Outbound workspace under victoria@constants.io for Constants outreach. Before the first operation in each session and after any account, workspace, or connection change, verify the active workspace on the same access route. In the sidebar, check the account and selected workspace name. For MCP, use a read-only workspace identity check or compare distinctive saved lists with the verified dashboard (previously Princeton headhunters and Outbound). If the connector shows only R-S1 or its workspace is ambiguous, use the verified sidebar instead. If neither route can be verified, pause Constants operations. Credit balances and list counts change and are not identifiers.


This step decides **who goes first** and **where your review time goes**. Every email is personalized; the tier only decides whether you read it before it's sent.

Input: deduplicated rows with verified emails (`dedupe-enrich`). Output: Tier, Template, Format and Batch on every row in the tracker, Status `Qualified`.

## 1. Rank

For in-house contacts keep persona Recruiter. Map a personally posted specialist vacancy to role, a personal team hiring announcement to hiring, and applicant quality or low outreach response to pain. Keep a pain-only contact in T2 unless independently eligible for T1. Record the specific observation in the signal field.
Run `python3 scripts/score.py rows.csv ranked.csv` (the script and this table stay in step).

| What we know | Points |
|---|---|
| Princeton alumni (profile education says Princeton University) | +40 |
| Posted a specific role they're hiring for | +40 |
| Hiring push (several roles, hiring SDRs) | +30 |
| Posted sourcing or prospecting pain | +25 |
| Complained about a competitor | +25 |
| New in role (last 90 days) or company just raised | +15 |
| Solo or company of 50 or fewer | +15 |
| Company of 51 to 200 | +5 |
| Buyer title (founder, owner, head, recruiter, sourcer, sales, partnerships…) | +10 |
| Verified email | +5 |

**Disqualify (overrides the score):** students, interns and job seekers; companies over 1,000 people or in-house recruiters at large corporations ("too big"; mid-size agencies like JetBridge are fine); competitor employees; engineers who'd build it themselves ("builds own"); invalid email. **Hold:** EU/UK.

## 2. Tier
| Tier | Who | What happens |
|---|---|---|
| **T1** | **Princeton alumni**, or **posted a role or a hiring post in the last 30 days** | Claude drafts each email; **you take a final look** and approve or edit each one before it's scheduled. Up to `limits.t1_review_per_day` a day |
| **T2** | Everyone else who fits | Claude drafts each email in batches of ~50; **you approve the batch** (summary + 5 samples), then the sending tool sends it automatically |

**Order of sending:** T1 before T2; within a tier, recruiters before BD, then by score. A row can be moved up by hand with a reason in Notes.

**Calibration:** if more than 40% of a batch is Disqualified, the audience query is too loose (back to `source-prospects`).

## 3. Template (by signal)
| What we know | Template |
|---|---|
| Complained about a competitor | Competitor |
| Posted sourcing or prospecting pain | Post |
| Posted a role, or hiring | Hiring |
| New in role | New role |
| Company just raised | Funding |
| Nothing | List only: Sourcing (List only: Use case once it's filled in; then split about half and half) |

If several apply, take the first in this order. Princeton is not a template: it changes the greeting and opening on top of whichever template the person gets (`write-outreach`).

## 4. Format (rotate)
Every row also gets a **Format**: `F1 Pain`, `F2 Question` or `F3 Example` (`write-outreach/references/templates.md`). Assign them in turn across each day's sends, so each format gets about a third of every template and every tier. That makes **every email of the day different** and lets `weekly-review` compare reply rates by format.

## 5. Batch
- **Batch** = up to 50 T2 rows from one audience and one persona: `{R|B}-{nn} {audience}`, e.g. `R-01 princeton`, `B-03 founders`. T1 rows carry the batch of their audience too.
- Don't mix audiences or personas in one batch; don't add rows to a batch that's already approved.

## 6. Write to the tracker
For each row (`tracker-sync`): Status `Qualified`, Tier, Template, Format, Batch, and the score reasons in Notes.

## Report back
Counts by tier, template and format; the T1 list with the reason for each (Princeton, posted role); anything odd.
