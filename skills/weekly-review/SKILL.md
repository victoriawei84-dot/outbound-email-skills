---
name: weekly-review
description: When the user wants the weekly outbound readout for Constants, to know which email template or source is booking demos, or to decide what to keep, extend, kill or rewrite. Counts demos booked and held, positives, opens and clicks per batch, per template and per source from the Email and LinkedIn databases, checks deliverability and the CPO's demo capacity, and writes one Experiment row per batch plus the Weekly review row. Run every Monday. Rules in write-outreach/references/results.md; capacity from sending-guardrails; data via tracker-sync.
---

# Weekly review

The goal is **demos booked on the CPO's calendar**. The scoreboard is demos booked per 100 contacted, then demos held and paid. Positives are the early signal while demos are few. Opens are only a spam check. Decision rules come from `skills/write-outreach/references/results.md`; don't restate or loosen them here.

## 1. Count (Monday to Sunday)
From Notion (`tracker-sync` has the IDs): Email, LinkedIn, Experiment. Inbox health from `inboxes.csv` + `send_plan.py`.
1. Group Email rows by **Batch**, by **Template** and by **Source**, and count Contacted, Opened, Clicked, Replies, Positives, Demos booked, Demos held, Paid and Bounces (definitions in `results.md`). Note each batch's furthest `Sequence step`. The LinkedIn readout is done by `linkedin-review` in the LinkedIn repo ([outbound-linkedin-skills](https://github.com/victoriawei84-dot/outbound-linkedin-skills)); copy its one line into the Weekly review row.
2. Write the counts into the batch's **Experiment** row (create it if missing; Name = `{batch}`), and set its Status and Decision note.
3. Plumbing: batches that should be sending but aren't, people stuck in `Approved`, inboxes paused, bounce % and complaints, any batch under the low-open alert (`config tracking.low_open_alert_pct`), days of lead runway.

## 2. Readout (this shape, every week)
```
1. Demos booked and held this week, by name, with the batch and template that earned each
2. Plumbing flags (incl. low-open batches)
3. Per batch: batch | contacted | step | opened % | positives | demos booked | held | paid | status
4. Per template, added up across batches: each template with contacted, positives, demos booked
5. Decisions + next week's demo capacity vs expected bookings
```
Every rate is shown with its count ("2 / 80"). Write it into a new **Weekly review** row and set Health:
- **Green:** bounces under 2%, no complaints, no inbox paused, at least one demo booked
- **Yellow:** bounces 2–3%, one pause, a low-open batch, or no demo this week while batches are still before step 2
- **Red:** any stop-loss hit, a blacklist hit, or no positives across all batches that finished step 2

## 3. Decide
Only for batches that finished step 2 (first read at 10 business days, final at ~4 weeks, deadline 6 weeks):
- **Sources:** keep (1+ demo booked or 2+ positives per ~80) · extend (1 positive) · kill (0) · or **inconclusive**. Write it on the batch's Experiment row.
- **Templates:** rewrite a template only at 0 positives after ~150 contacted with it, across batches. Change one thing and note the date in `templates.md`.
- **No copy changes on fewer than ~3 positives.**
- **Tiers:** is T1 about 10–20% of scored rows, and do T1 book more demos per 100 than T2, and T2 than T3? If not, adjust `scripts/score.py` and the `segment-and-prioritize` table together.
- **Capacity:** inboxes (`send_plan.py`) and the CPO's demo slots (`demo.weekly_capacity`). If bookings are near the CPO's limit, say so before adding volume.
- **Funnel leak:** name the biggest drop (positive → booked, booked → held, held → paid) and one fix, e.g. faster replies, a reminder email, or prepping their search before the demo.

## 4. Report
Give a short summary: demos booked/held, the decisions, and **the one new batch for next week**, plus a link to the Weekly review row.
