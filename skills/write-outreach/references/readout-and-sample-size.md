# Reading results: what a small campaign can and can't tell you

Contents: [expected positives](#expected-positives-first) · [what a test can detect](#what-a-test-can-detect) · [wait for step 2](#wait-for-step-2) · [decision rules](#decision-rules) · [inconclusive](#inconclusive-is-a-result) · [cadence](#readout-cadence) · [weekly readout](#the-weekly-readout)

These rules are adapted from Corey Haines' `readout-and-sample-size.md`; the arithmetic is the same for any outbound program. Campaign structure is in [experiment-design.md](experiment-design.md).

## Expected positives first
**Expected positives = contacted × positive rate.** Until we have a few hundred contacted of our own, assume a cautious **0.4 positives per 100 contacted** (published practitioner figure). Then replace it with our own rate in `config/outbound.config.yaml` → `experiments.baseline_positive_rate`.

| Contacted | Expected positives at 0.4/100 | Chance an *average* source shows zero |
|---|---|---|
| 20 (one slot) | 0.08 | 92% |
| 80 (one campaign) | 0.32 | 73% |
| 300 | 1.2 | 30% |
| 1,000 | 4 | 2% |

T1 and high-intent sources (posted pain, competitor reviews) should run well above this. That's the bet behind tiering, and the weekly review will show whether it holds.

## What a test can detect
To catch a real lift about 80% of the time, the control arm must expect about:

| Lift to detect | Positives expected in control | Contacted per arm at 0.4/100 | At 2/100 |
|---|---|---|---|
| 3× | ~7 | ~1,750 | ~350 |
| 2× | ~20 | ~5,000 | ~1,000 |

What this means for "which angle gets more replies":
- **One 80-lead campaign can't compare slots or angles.** It can only screen a source: "clearly alive" vs "nothing here".
- **Compare slots only pooled across campaigns**, and angles only across several cohorts.
- **Differences under ~3× are noise at our volume.** When two variants are close, stop polishing words and test a bigger change: a different source, offer or ask.
- **Report counts next to rates, always.**

## Wait for step 2
Follow-ups carry many of the replies. Don't read a campaign until step 2 has gone to the whole cohort. The final read waits for step 4 plus a few days.

## Decision rules
Defaults for a cohort of ~80 leads that has finished at least step 2:

| Decision | Rule |
|---|---|
| **Keep and refill** a source | 2+ positives, or 1 paid/trial, per ~80 leads |
| **Extend** | 1 positive: run one more cohort of the same size |
| **Kill** | 0 positives after step 2 has finished |
| **Promote a slot** to the new default | 3+ positives **and** at least 2 more than every other slot, pooled across campaigns |
| **Retire an angle** | Pooled over 3+ cohorts, under half the positives per 100 of the best angle in the same slot |

"Kill" means "not clearly better than average", not "proven dead". For a source we have a strong reason to believe in (e.g. posted-pain recruiters), prefer **extend**, and say why in the Weekly review row.

## Inconclusive is a result
When a cohort finishes without enough positives to decide, write **inconclusive** and move on. **Don't change copy because of fewer than ~3 positives.**

## Readout cadence
- **First read:** 10 business days after the first send. This mostly catches plumbing problems and early positives.
- **Final read:** about 4 weeks after the first send.
- **Deadline:** no campaign runs past 6 weeks without a keep / extend / kill / inconclusive decision.

## The weekly readout
Same shape every week (the `weekly-review` skill writes it into Notion):

```
1. Paid, trials and positives this week, by name, with the campaign and slot that produced each
2. Plumbing flags: campaigns not sending, stuck leads, inboxes paused, bounce %, days of lead runway
3. Per source: campaign | contacted | step reached | replies | positives | trials | paid | status
4. Per slot, pooled: slot | contacted | positives | trials | paid
5. Decisions: keep / extend / kill / inconclusive, what refills next, the one new test
```
