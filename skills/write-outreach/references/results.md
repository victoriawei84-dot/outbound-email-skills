# Reading results

The question is: **which format, template and audience get the most positive replies, signups and demos per 100 emails sent?**

## What we count (from the tracker's Contacts tab)
| Number | Counted as | Use |
|---|---|---|
| Sent | got E1 | denominator |
| Opened | opened at least once (pixel, custom tracking domain) | **open rate**: deliverability check only |
| Clicked | opened the tracked link (`?r=ID`) | interest |
| Replies | any human reply (no OOO, no bounce) | **reply rate** = replies / sent |
| **Positive** | wants to try it, wants a live run, or asks a real question | **the main test metric** (fast) |
| **Signed up** | a Constants account matched to the row's `r=` code (or name/email) | the goal |
| **Demo booked** | a live run is on the calendar | the goal |
| Paid | became paying | the business result |

Report every rate with its count: "3 positive of 60 sent", never just "5%".

## How to read
Group by:
- **Format** (F1 Pain, F2 Question, F3 Example): the test. Each format gets about a third of every template and tier, so their reply rates are comparable.
- **Template** (Hiring, Post, Competitor, New role, Funding, List only).
- **Tier and audience:** Princeton vs not, recruiters vs BD.

Rules:
- **Don't call anything before 100 sends** per format or template. Small numbers swing.
- **Winner:** the highest positive-reply rate after 100+ sends each, checked against signups and demos. Keep the top two formats running; replace the worst with a new one (`templates.md`, "Adding or changing").
- **Rewrite a template** with 0 positive replies after ~150 sends.
- **Audience:** if Princeton rows don't reply clearly better than the rest after 100 sends each, say so in the weekly review.

## Clicks and opens
- Clicks come from the tracked link (`?r=ID`); signups are matched to the same code in PostHog by the team's tracker, or by name/email. Copy them onto the row daily.
- **Open rate is directional.** Apple Mail and scanners inflate it. Under 20% after 50 sends from an inbox: probably spam, pause and check placement. Never pick a winner by opens; reply rate and positive replies decide.

## New batch checklist
- [ ] One audience × one persona, up to 50 T2 rows
- [ ] Formats rotated, no two identical bodies in a day
- [ ] Tracked link on every row with its own ID
- [ ] Inside today's ramp limit (`sending-guardrails`)
