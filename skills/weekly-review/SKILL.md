---
name: weekly-review
description: When the user wants the weekly outbound readout for Constants, to know which angle, slot or source is working, or to decide what to keep, extend or kill. Rolls up positives, trials and paid users per campaign and per V from the Email and LinkedIn databases, checks deliverability and capacity, and writes one Experiment row per campaign × V plus the Weekly review row. Run every Monday. Uses the rules in write-outreach/references/readout-and-sample-size.md; capacity from sending-guardrails; data via tracker-sync.
---

# Weekly review

The goal is paid users. The scoreboard is positives → trials → **paid** per 100 contacted, never opens or raw replies. Decision rules come from `skills/write-outreach/references/readout-and-sample-size.md`. Don't restate or loosen them here.

## 1. Roll up (Monday to Sunday)
From Notion (`tracker-sync` has the IDs): Email, LinkedIn, Experiment. Inbox health from `inboxes.csv` + `send_plan.py`.
1. Group Email and LinkedIn rows by **Campaign × V** and count Contacted, Replies, Positives, Trials, Paid and Bounces using the definitions in `write-outreach/references/experiment-design.md` ("Where results live"). Positives are Reply type `Positive` or `Question`; not now, negative, wrong person and unsubscribe aren't. Note each campaign's furthest `Sequence step`. Write the counts into the matching **Experiment** row (create it if missing; Test = `{campaign}-{V}`), and set its Status and Decision note.
2. Plumbing: campaigns that should be sending but aren't, leads stuck in `Approved`, inboxes paused, bounce % and complaints, days of lead runway (`send_plan.py`).

## 2. Readout (this shape, every week)
```
1. Paid, trials and positives this week, by name, with campaign and slot
2. Plumbing flags
3. Per source: campaign | contacted | step reached | replies | positives | trials | paid | status
4. Per slot, pooled: V1 | V2 | V3 | V4 | T1, each with contacted, positives, trials, paid
5. Decisions
```
Every rate is shown with its count ("2 / 80"). Write it into a new **Weekly review** row and set Health:
- **Green:** bounces under 2%, no complaints, no inbox paused, at least one positive
- **Yellow:** bounces 2–3%, one pause, or zero positives this week while campaigns are still before step 2
- **Red:** any stop-loss hit, a blacklist hit, or zero positives across all campaigns that finished step 2

## 3. Decide
Only for campaigns that finished step 2 for the whole cohort (first read at 10 business days, final at ~4 weeks, deadline 6 weeks):
- **Sources:** keep (2+ positives or 1 trial/paid per ~80) · extend (1) · kill (0) · or **inconclusive**. Write the status on the campaign's Experiment rows and list it in the Weekly review row.
- **Slots:** promote a slot to the default only at 3+ positives and at least 2 more than every other slot, pooled. Otherwise keep all four running.
- **Angles:** retire one only when, pooled over 3+ cohorts, it gets under half the positives per 100 of the best angle in the same slot. The replacement is a new *situation*, not a reworded loser.
- **No copy changes on fewer than ~3 positives.**
- **Tiers:** is T1 about 10–20% of scored rows, and are T1 positives per 100 clearly above T2's, and T2's above T3's? If not, adjust `scripts/score.py` and the `segment-and-prioritize` table together.
- **Capacity:** if next week's cohorts need more than the healthy inboxes allow, buy and warm inboxes now (14+ days before cold sends).
- **Funnel leak:** name the biggest drop (positive → trial, trial → paid) and one fix, such as sending the promised list the same day.

## 4. Report
Give a short summary: the paid/trial/positive counts, the decisions, and **the one new test for next week**, plus a link to the Weekly review row.
