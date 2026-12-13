# A/B testing outbound

The goal is **demos booked on our CPO's calendar**. Everything here serves one question: **which email gets the most demos booked per 100 people contacted?**

## What a test is
A **test** = about 80 people from **one source and one persona**, split at random across **four versions of email 1 (V1–V4)**. Steps 2–4 are the same for everyone in the test, so any difference comes from email 1.

- Name: `{R|B}-{nn} {signal}`, e.g. `R-03 open-roles`, `B-05 review-apollo`. R = recruiters, B = BD. A new batch of the same source gets the next number.
- In the sending tool (Instantly / Smartlead) one test is one "campaign" with four step-1 variants. Turn **auto-optimize off**: at our volume it picks winners from noise.
- T1 people aren't in a test. They're written by hand and logged with V `T1 manual`, so their demos are counted too.
- Never mix two sources or two personas in one test. Split the list first.

## The four versions (same meaning in every test, so results add up across tests)
Every version asks for the demo. What changes is **how** we ask.

| V | Email 1 does | Ask |
|---|---|---|
| **V1** direct | The segment's problem + what the demo shows | "Worth 20 minutes with our CPO to see it on one of your {{open_roles_or_lists}}?" |
| **V2** sample first | The signal + "I ran your search, {{n}} people came back" | "Want me to send it?" On yes: send the list the same day **with** the demo invite. |
| **V3** two times | The signal (+ a proof point if config has one) | Two real times from the CPO's calendar: "{{time_1}} or {{time_2}}?" |
| **V4** menu | Two lines | "Reply with a number: 1. 20-min demo 2. send me the list first 3. not for us" |

Templates are in [angles.md](angles.md). A rewrite of a running version is `V2b`, never `V5`.

## What we count
Results are counted from the Notion **Email** rows (Test × V) and copied weekly into the **Experiment** database, one row per test × V.

| Number | Counted as | Use |
|---|---|---|
| Contacted | got email 1 | denominator |
| Opened | opened at least once (tracking pixel) | deliverability check only |
| Clicked | clicked the booking link (E2 onward) | interest check |
| Replies | any human reply (no OOO, no bounce) | — |
| **Positives** | wants the demo, wants the list, or asks a real question | early signal |
| **Demos booked** | a demo is on the CPO's calendar | **the winner metric** |
| Demos held | the demo happened | quality check |
| Paid | became a customer within 30 days of the demo | the business result |

Report every rate with its count: "2 demos of 80 contacted", never just "2.5%".

## Open and click tracking
The sending tool can track both: opens with an invisible pixel, clicks by rewriting the link.

- **Opens are unreliable.** Apple Mail and some security filters "open" every email automatically, and some clients block the pixel, so open rates are inflated and noisy. Use them only to spot a deliverability problem: **a test under ~20% opens is probably landing in spam.** Pause it and check before blaming the copy. Never pick a winning V by opens.
- **Clicks** only exist from E2 on, because email 1 has no link. The only link we send is the CPO's booking link.
- **Use a custom tracking domain** (a CNAME on each sending domain, set up in the sending tool). The tool's shared tracking domain hurts deliverability.
- **Tag the booking link** per test and V (e.g. `?utm_campaign=R-03&utm_content=V2`), so the booking tool tells us which email produced the demo even when click tracking misses it.
- Each day `tracker-sync` copies Opened / Clicked from the sending tool onto the Email row.

## How to read a test
- **Wait for step 2** to reach the whole test before reading. First read at 10 business days, final read at ~4 weeks, decision by 6 weeks at the latest.
- Small numbers are noisy. With 80 people, one test can only tell "this source works" from "nothing here". **Compare V1–V4 by adding up all tests**, not within one.

| Decision | Rule (per ~80 contacted, after step 2) |
|---|---|
| **Keep** the source (run another 80) | 1+ demo booked, or 2+ positives |
| **Extend** (one more 80) | 1 positive, no demo |
| **Kill** | 0 positives |
| **Make a V the default** | 3+ demos booked **and** 2 more than every other V, added up across tests |
| **Inconclusive** | none of the above yet. That's a result; don't rewrite copy on fewer than ~3 positives. |

"Kill" means "not clearly better than average", not "proven dead". For a source we believe in, prefer extend and write why in the Decision note.

## New-test checklist
- [ ] One source, one persona, ~80 verified people, deduped against Notion and the do-not-contact list
- [ ] V1–V4 written for this test's signal; steps 2–4 shared; booking link tagged with test + V
- [ ] Random split, auto-optimize off, open + click tracking on with the custom tracking domain
- [ ] Every Email row has Test and V set; one Experiment row per V with `Source query`
- [ ] The CPO's calendar has enough open demo slots for the week
- [ ] Sized to the healthy inboxes (`send_plan.py`)
