# Running outbound as experiments (and testing which angle wins)

Contents: [the question we're answering](#the-question) · [campaign = one source × one persona](#one-campaign-per-source-and-persona) · [the four step-1 slots](#the-four-step-1-slots) · [angles vs slots](#angles-vs-slots) · [naming](#naming) · [where results live](#where-results-live) · [metric definitions](#metric-definitions) · [new-campaign checklist](#new-campaign-checklist)

This structure follows Corey Haines' cold-email skill (marketingskills, `references/experiment-design.md`), adapted to Constants's two personas and four sources. How to read the results is in [readout-and-sample-size.md](readout-and-sample-size.md).

## The question
"Which angle gets the most replies?" is the right instinct with the wrong metric. We answer: **which angle and which ask produce the most *positive* replies, and then paid users, per 100 people contacted?**

Raw reply rate isn't a success metric. Most replies are "no", "remove me" or "wrong person", and our opt-out line ("reply 'no'…") invites exactly those. A variant can raise its reply rate by annoying more people.

## One campaign per source and persona
Every campaign holds leads from **exactly one source/signal and one persona**, so a difference between campaigns points to the source and not to a mix.

| Source (from `source-prospects`) | Recruiter campaign | BD campaign |
|---|---|---|
| A - Social post (wrote about the pain) | `CON-R-SRC-01 posted-pain` | `CON-B-SRC-01 posted-pain` |
| A - Competitor engager | `CON-R-SRC-02 engager-<competitor>` | `CON-B-SRC-02 engager-<competitor>` |
| B - Lookalike + hiring trigger | `CON-R-SRC-03 open-roles-5plus` | `CON-B-SRC-03 hiring-sdrs` |
| B - Lookalike + new in role | — | `CON-B-SRC-04 new-in-role` |
| C - Competitor review | `CON-R-SRC-05 review-<competitor>` | `CON-B-SRC-05 review-<competitor>` |

- A list that mixes signals gets **split** before upload, even when that leaves small campaigns.
- **Tier 1 isn't a campaign.** T1 people are written to by hand and logged under their source campaign with V `T1 manual`, so manual work is measured too.
- **About 80 leads per campaign cohort** (20 per slot), loaded once, run through every step, then read. Don't trickle new leads into a campaign being read; refill with a new cohort (`-c2`, `-c3`).

## The four step-1 slots
Step 1 of every T2/T3 campaign carries the same four variants, and **each slot means the same thing everywhere**, so results pool across campaigns:

| Slot | Opener and body | Offer | Ask | What it tests | Constants example |
|---|---|---|---|---|---|
| **V1** (control) | The segment's problem | Default offer (try Constants) | Interest: "Worth a look?" | Baseline | R4 / B4 billboard |
| **V2** | The signal that put them on the list | **Soft done-for-you**: the real search result for their role/ICP | "Want me to send it?" | Does giving work first beat asking? | R1-A/B, B1-A/B, B2-B |
| **V3** | One true proof point from a similar customer | A short call or walkthrough | Two proposed times | Does asking for the call directly book more? | needs `product.proof_points`; **leave V3 out if there's none** |
| **V4** | Two lines | All of them | Numbered menu: 1 send the list · 2 send a login · 3 not for us | Does a near-zero-effort reply move more people? | R1-C, B-V4 |

Rules:
- **Steps 2–4 are identical across the four slots** within a campaign, so a difference traces to step 1. Credit every reply to the step-1 slot the lead received, even if they replied on step 3.
- **Split leads evenly and at random** across slots. Never hand-assign the best-looking leads to a favorite.
- **Turn off the sending tool's auto-optimize / winner selection.** At our volume it picks winners from noise.
- **Every proof point in V3 must be true** and come from config.

Why this matters for Constants in particular: published data shows **free self-serve offers alone can draw zero takers** (0 of 1,102 for free credits in one project). Our product invites a "free trial" CTA, so the V2 done-for-you sample and the V3 call are the slots to watch against V1.

## Angles vs slots
- An **angle** is how we frame the problem for a campaign: posted pain, competitor pain, hiring trigger, new role, data quality. It mostly follows the source, so **angles are compared across campaigns** (e.g. `review-*` campaigns against `open-roles-5plus`). Hold the slot constant when comparing angles: compare V2 with V2.
- A **slot** is the offer and ask. **Slots are compared pooled across all campaigns.**
- To test two angles **within one source** (e.g. data-quality vs cost for review leads), make it a deliberate A/B on one slot only (`V2` vs `V2b`) and accept that it needs a large sample (see the readout reference).

## Naming
- **Campaign:** `CON-{R|B}-SRC-{nn} {signal}[-c{cohort}]`, e.g. `CON-R-SRC-03 open-roles-5plus-c2`
- **Test (Experiment row title):** `{campaign}-V{n}`, e.g. `CON-R-SRC-03-V2`
- **Rewritten copy takes a letter, never a new number:** `V2b`. The slot keeps its meaning.
- The Email and LinkedIn databases store `Campaign` and `V` on every row, so replies can be credited.

## Where results live
The **Email** database (and **LinkedIn** for DM tests) is the source of truth: every row has `Campaign`, `V`, `Status`, `Sequence step` and `Reply type`, so any result is a count of rows grouped by Campaign × V. The weekly review copies those counts into the **Experiment** database, one row per campaign × V:

| Number | Count of Email rows where |
|---|---|
| Contacted | Status is `In sequence` or later |
| Replies | Reply type is set, except `OOO` and `Bounce` |
| Positives | Reply type is `Positive` or `Question` |
| Trials | Status is `Trial / demo` or `Paid` |
| Paid | Status is `Paid` |
| Bounces | Status is `Bounced` |

The weekly review computes these and writes the per-campaign decision (keep / extend / kill / inconclusive) on the campaign's **Experiment** rows (Status + Decision note) and lists it in the **Weekly review** row.

## Metric definitions (fixed; same in every campaign)
| Metric | Definition |
|---|---|
| Leads | Loaded into the campaign |
| Contacted | Received step 1 |
| Sent | All emails sent, every step |
| Replies | Unique humans who replied (out-of-office and auto-replies excluded) |
| **Positive** | Replied interested, asked about price or details, accepted the offer (e.g. "send the list"), or asked for a call. **"No", "remove me", "wrong person" and "not now" are not positives.** |
| Trials | Created a Constants account or started a trial, traced to the campaign |
| **Paid** | Became a paying customer within 30 days of first contact. **This is the goal metric.** |
| Bounces | Hard bounces |

**The goal is paid. The leading indicator is positives**, because paid conversions are too rare to steer by week to week. Report every rate with its count ("2 positives of 80 contacted", never just "2.5%").

## New-campaign checklist
- [ ] One source and one persona; name follows the scheme
- [ ] ~80 leads, verified within 30 days, deduped against the tracker and the do-not-contact list
- [ ] V1–V4 written for *this* campaign's signal (V3 only if there's a true proof point); steps 2–4 shared
- [ ] Leads split at random across slots; auto-optimize off
- [ ] Every Email row has its Campaign and V set; Experiment rows created with `Source query`
- [ ] Sized to the healthy inboxes available (`send_plan.py`)
