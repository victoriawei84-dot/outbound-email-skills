---
name: segment-and-prioritize
description: Score every prospect for intent and fit, assign Tier 1 (personalized draft you review and send), Tier 2 or Tier 3 (personalized by Claude, you approve the batch launch), and route them to a channel. Use after dedupe-enrich, or whenever someone asks who to prioritize, who gets a hand-written message, or who can go into a batch.
---

# Segment and prioritize

This step decides where *your* time goes. **Every tier gets a personalized email that reads like a person wrote it.** A small group with real buying intent (including anyone asking peers which tool to use) is T1: you review each email yourself and send it. Everyone else is T2 (has a signal) or T3 (fits, no signal): Claude personalizes each email and you approve the launch per batch, with no email-by-email review. Spending your review time on low-intent people wastes the best hours of the day.

Input: the enriched master CSV from `dedupe-enrich`, which includes `email_status`.
Output: a scored CSV, and rows written to the Notion tracker with Status `Qualified`.

## 1. Score: intent + fit (0–100)

Run `python3 scripts/score.py enriched.csv scored.csv`. The script and this table must stay in step; if you change one, change the other.

**Intent: did they show they have the problem?** (most important)

| Signal | Points | Why |
|---|---|---|
| **Asked for a tool or stack recommendation** ("best sourcing tool?", "what's your recruiting/sales tech stack?", "alternative to X?", "is X worth it?", "looking for a tool") in a post or comment | **+60** (replaces the post points below) | They're choosing a tool right now. This alone reaches T1. |
| Posted about the pain *and* the post contains a pain phrase ("sourcing is killing me", "any tool for…", "bad data") | +40 | They stated the problem in their own words |
| Negative competitor review in the last 180 days | +40 | They're actively unhappy with the alternative |
| Posted on topic without a pain phrase | +15 | Interested, not yet hurting |
| Older or undated competitor review | +15 | Was unhappy once; may have moved on |
| Engaged with a competitor's post | +15 | Aware of the category; could be a peer rather than a buyer |
| … and engaged with 2+ such posts | +10 | Repeated attention, the strongest engager signal |
| Found in 2+ sources | +10 | Independent confirmation |

**Fit: can and will they buy?**

| Signal | Points |
|---|---|
| Buyer title (head, director, VP, founder, owner, lead, manager, partnerships…) | +10 |
| Recruiter at a company with 5+ open roles | +15 |
| Recruiter whose role has been open 60+ days or reposted ("failed hire") | +10 |
| BD person who started the role in the last 90 days | +15 |
| Company raised money in the last 180 days | +10 |
| Solo (independent, freelance, fractional) or company with 50 or fewer employees (`company_size`) | +15 |
| Company with 51–200 employees | 0 |
| Verified email | +5 |

**Disqualify or hold (overrides the score):**
- Students, interns, "open to work" job seekers → `Disqualified`
- Company over 200 employees (`too_big_above`) → `Disqualified`, reason "too big": they already have enterprise tools. Solo people and small teams are who we target
- Employees of a competitor → `Disqualified`
- EU/UK contacts → `Hold` until there's a GDPR decision (see `sending-guardrails`)
- Anyone on the do-not-contact list (already removed by `dedupe-enrich`)
- Too technical to buy (below) → `Disqualified`, reason "builds own"; a buyer who only tinkers drops one tier instead

**Too technical to buy (applies to every signal).** People who would build it themselves don't buy it. Signs: they write their own scrapers, scripts or AI agents for sourcing or prospecting ("I built…", Python, Claude Code, APIs); their title is engineer, developer or GTM engineer; they ask about raw datasets or APIs (Exa, scraping, LinkedIn data dumps); or they post code. A technical *recruiter* (someone who hires engineers) is fine: what counts is whether the person would build instead of buy. A buyer who also tinkers (a Head of Talent who builds side tools) drops one level (T1 → T2); someone whose whole approach is building it is Skip.

## 2. Tier (one ladder for email and LinkedIn)

There is one ladder for every person, in both repos. Email calls the levels Tiers; LinkedIn calls them Tracks. There is no separate grade.

| Level | Who | Email | LinkedIn |
|---|---|---|---|
| **Intent** | Buyer role and their own intent now: asked for a tool, complained about a competitor, posted their own sourcing or prospecting pain, or asked their network for referrals or intros, in the last 7 days | **T1 Intent** | **Track A Intent** |
| **Signal** | Buyer role with a weaker signal: commentary or advice, an older post, hiring push, new in role, funding, a lookalike or rotation signal, or already happy with a competitor | **T2 Signal** | **Track B Signal** |
| **Fit** | Fits the ICP, no signal | **T3 Fit** | Not added (no invites on fit alone) |
| **Skip** | Vendor or competitor, consultant or influencer posting content, outside the ICP, a company over 200 employees, or too technical to buy | `Disqualified` | Not added |

**Recruiters first.** Every row has a `Persona` (Recruiter or BD). Within the same tier, recruiters come before BD: in the T1 review queue, in batch launches, and whenever capacity runs out.

Skips found by a Constants search are saved to the Constants list `Outbound · Skipped` (free) so they aren't reviewed again. The score below sets the tier; the rules above win when they disagree (for example, a tool ask by an engineer who builds his own is Skip, whatever the score).

| Tier | Score | Who does the work | Daily cap |
|---|---|---|---|
| **T1 Intent** | 60+ (anyone asking for a tool recommendation lands here) | Claude writes a brief **and a full personalized draft**; **you review each one**, edit and send it yourself | `limits.t1_manual_per_day` (default 15) |
| **T2 Signal** | 30–59 | Claude writes a personalized email per person, first line from **their signal**, in the template for that signal. **You approve the batch launch** | Inbox capacity |
| **T3 Fit** | under 30 | Claude writes a personalized email per person, first line from a company fact if one is on the row, otherwise the List only template. **You approve the batch launch** | Inbox capacity (`sending-guardrails`) |

**Calibration check:** in a healthy batch, T1 is about the top 10–20% and T3 is the largest group. The bottom slice (score under 10, no signal and no buyer title) isn't worth a send at all: mark it `Disqualified` with reason "low fit" instead of spending inbox capacity. If T1 is above 25%, the rubric is too generous for this source; tighten the pain phrases.

**Response-time targets by tier:** T1 replies get an answer within 15–30 minutes during work hours; T2 the same day; T3 within 24 hours.

**Override rule:** a person can be moved *up* a tier by hand, and the reason goes in Notes. Nobody is moved *down* from T1 without a reason.

**Capacity rule:** if T1 has more people than this week's manual capacity, work recruiters first, then score order. The extras stay T1 and wait; don't demote them to T3 to clear the queue.

## 3. Route (which channel)

One channel at a time per person, matching the LinkedIn repo: **T1 = LinkedIn Track A: InMail or email. T2 = Track B: invite or email. T3: email only.**

| | 1st channel | Then email when… | No or invalid email |
|---|---|---|---|
| **T1** | LinkedIn **InMail**, the same day | no InMail credit is left (email straight away), or the InMail gets no reply in 3 days. Manual email you review | InMail only; if no credits, wait for them |
| **T2** | LinkedIn **invite** with a short note, within the caps (15 a day, 80 a week) | they're over the invite caps (email straight away), the invite isn't accepted in 10 days, or no reply after DM3. Personalized 3-email sequence | LinkedIn only |
| **T3** | **Email**: personalized 3-email sequence | — | Park; no LinkedIn invites on T3 |

Catch-all addresses go in a small separate batch from one inbox; watch the bounce. Write T1 and T2 people to the Notion LinkedIn database with Stage `To connect` and their Track (T1 → `A Intent`, T2 → `B Signal`); the LinkedIn repo ([outbound-linkedin-skills](https://github.com/victoriawei84-dot/outbound-linkedin-skills)) sends them back here, with `Channel` set to `Email`, when they move to email. The email never says "I messaged you on LinkedIn".

## 4. Pick the template per person

Assign a `Template` in the tracker now, so the copy step knows what to write (full templates in `write-outreach/references/templates.md`):

| What we know | Template |
|---|---|
| Asked for a tool or stack recommendation | Ask (T1) |
| Complained about or compared a competitor | Competitor |
| Posted about the pain | Post |
| New role or promotion | New role |
| Company just raised | Funding |
| Company hiring, growing, or entering a new market | Hiring |
| No signal (incl. lead-gen lists, nothing researched) | List only |
| Senior or saturated buyer (founder, head, VP), instead of the signal template | Question or Short |
| A real customer result exists in config | Case study |
| T1 that fits none of these | Custom (T1) |

If two apply, take the first in this order: Ask, Competitor, Post, New role, Funding, Hiring, List only.

Then assign the **Batch** (see `write-outreach/references/results.md`):
- Batch = ~80 people from one source × one persona: `{R|B}-{nn} {signal}`, e.g. `R-03 funding`. Split mixed lists; never mix two signals in one batch.
- Don't add people to a batch that is being read; start the next batch instead.

## 5. Write to the tracker

For each row: Status `Qualified`, plus Tier, Fit score, Persona, Source, Signal, Signal link, Competitor, Location, Country, Timezone, Template and Batch. Put the `score_reasons` text in Notes, so a human can see *why* the person is in that tier. Use `tracker-sync` for the write.

## Report back

Give counts by tier and route, plus the top 10 T1 names with their reasons. Flag anything odd, e.g. more than 30% disqualified (the sourcing query is too loose), or fewer than 5% T1 (the signals are too weak, so go back to `source-prospects`).
