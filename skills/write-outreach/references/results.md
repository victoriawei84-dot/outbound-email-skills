# Reading results

The goal is **demos booked on the CPO's calendar** (emails go out from the CPO's account, in the first person). Everything here serves one question: **which source and which template get the most demos booked per 100 people contacted?**

There are no versions to rotate (no V1–V3). Each person gets the template that matches their signal (`templates.md`), so results are read **by template** and **by source**.

## What a batch is
A **batch** = about 80 people from **one source and one persona**, sent together.

- Name: `{R|B}-{nn} {signal}`, e.g. `R-03 funding`, `B-05 review-apollo`. R = recruiters, B = BD. A new batch of the same source gets the next number.
- In the sending tool (Instantly / Smartlead) one batch is one campaign. Each person's E1 is their personalized template; E2 and the breakup are the shared follow-ups.
- T1 people are written by hand (often `Custom (T1)`) and counted the same way.
- Never mix two sources or two personas in one batch. Split the list first.

## What we count
Results are counted from the Notion **Email** rows (Batch × Template) and copied weekly into the **Experiment** database, one row per batch.

| Number | Counted as | Use |
|---|---|---|
| Contacted | got email 1 | denominator |
| Opened | opened at least once (tracking pixel) | deliverability check only |
| Clicked | clicked the booking link (any email) | interest check |
| Replies | any human reply (no OOO, no bounce) | — |
| **Positives** | wants the demo, wants the list, or asks a real question | early signal |
| **Demos booked** | a demo is on the CPO's calendar | **the winner metric** |
| Demos held | the demo happened | quality check |
| Paid | became a customer within 30 days of the demo | the business result |

Report every rate with its count: "2 demos of 80 contacted", never just "2.5%".

## Open and click tracking
The sending tool can track both: opens with an invisible pixel, clicks by rewriting the link.

- **Opens are unreliable.** Apple Mail and some security filters "open" every email automatically, and some clients block the pixel, so open rates are inflated and noisy. Use them only to spot a deliverability problem: **a batch under ~20% opens is probably landing in spam.** Pause it and check before blaming the copy. Never judge a template by opens.
- **Clicks** count from E1 on: every email carries the booking link to my (the CPO's) calendar, and it's the only link we send.
- **Use a custom tracking domain** (a CNAME on each sending domain, set up in the sending tool). The tool's shared tracking domain hurts deliverability.
- **Tag the booking link** per batch and template (e.g. `?utm_campaign=R-03&utm_content=funding`), so the booking tool tells us which email produced the demo even when click tracking misses it.
- Each day `tracker-sync` copies Opened / Clicked from the sending tool onto the Email row.

## How to read
- **Wait for step 2** to reach the whole batch before reading. First read at 10 business days, final read at ~4 weeks, decision by 6 weeks at the latest.
- Small numbers are noisy. Read **templates added up across batches**, not within one batch.

| Decision | Rule |
|---|---|
| **Keep** a source (run another 80) | 1+ demo booked, or 2+ positives, per ~80 contacted after step 2 |
| **Extend** a source (one more 80) | 1 positive, no demo |
| **Kill** a source | 0 positives |
| **Rewrite** a template | 0 positives after ~150 contacted with it, added up across batches. Change one thing (first line, pain line or ask), note the date in `templates.md`, and compare before and after |
| **Inconclusive** | none of the above yet. That's a result; don't rewrite on fewer than ~3 positives |

"Kill" means "not clearly better than average", not "proven dead". For a source we believe in, prefer extend and write why in the Decision note.

## New-batch checklist
- [ ] One source, one persona, ~80 verified people, deduped against Notion and the do-not-contact list
- [ ] Every row has a `Template` and a personalized E1; E2 and the breakup shared; booking link tagged with batch + template
- [ ] Open + click tracking on with the custom tracking domain
- [ ] Every Email row has `Batch` and `Template` set; one Experiment row for the batch with `Source query`
- [ ] The CPO's calendar has enough open demo slots for the week
- [ ] Sized to the healthy inboxes (`send_plan.py`)
