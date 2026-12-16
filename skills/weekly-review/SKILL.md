---
name: weekly-review
description: The weekly email readout for Constants. Counts sends, replies, positive replies, clicks, signups and demos booked by format (F1 Pain, F2 Question, F3 Example), by template, by tier and by audience (Princeton vs not) from the email tracker, checks deliverability and the ramp, and decides what to keep, replace or rewrite and whether to step up volume. Run every Monday, or when someone asks "which format works", "how is email doing" or "can we send more".
---

# Weekly review

Report A (reply only), B (booking only) separately.


## Current direct Gmail workflow

Apply the direct Gmail pre-send check and tracking rules in sending-guardrails. Use the configured physical-address footer on every email. Record opens as unknown. Keep trial visits, demo-link visits and confirmed bookings separate; missing telemetry stays unknown. Report unique booked demos per 100 sent and show the underlying counts. Apply these rules whenever legacy examples assume an add-on.

## Constants workspace

Use only the Constants Outbound workspace under victoria@constants.io for Constants outreach. Before the first operation in each session and after any account, workspace, or connection change, verify the active workspace on the same access route. In the sidebar, check the account and selected workspace name. For MCP, use a read-only workspace identity check or compare distinctive saved lists with the verified dashboard (previously Princeton headhunters and Outbound). If the connector shows only R-S1 or its workspace is ambiguous, use the verified sidebar instead. If neither route can be verified, pause Constants operations. Credit balances and list counts change and are not identifiers.


Rules for reading results: `write-outreach/references/results.md`. Data: the tracker's Contacts and Runs tabs (`tracker-sync`).

## Weekly People Search visit check

During Monday's review, use the signed-in Constants PostHog project 604824 to review Pageview events for https://www.constants.io/people-search. Extract r from Current URL and require an exact match to the tracker contact ID and People Search link for a confirmed A send. Use the earliest event at or after Sent at. Check from the earliest sent date among unresolved A rows so missed weekly checks and late visits can be caught. Fill only blank People Search first visited at cells, using a timezone-aware timestamp. Exclude QA codes, unsent drafts and ambiguous matches. If PostHog is unavailable, report the gap in the weekly review and leave the cells blank.

Count unique contacts with an observed visit. Visits can include security scanners. B uses the direct Cal.com URL and has no comparable website visit metric. Compare both arms by replies and confirmed bookings.

## 1. Count (last week and all time)
| Group | Sent | Open rate | Reply rate | Positive | Clicked | Signed up | Demos booked | Unsubscribed |
|---|---|---|---|---|---|---|---|---|
| F1 Pain / F2 Question / F3 Example | | | | | | | | |
| Each template | | | | | | | | |
| T1 / T2 | | | | | | | | |
| Princeton / not | | | | | | | | |
| Recruiter / BD | | | | | | | | |
| Each inbox | | | | | | | | |

Every rate with its count ("4 positive of 70 sent"). Open rate is a deliverability check only (under 20% on an inbox = check spam); reply rate and positive replies decide.

## 2. Decide
- **Formats:** with 100+ sends each, keep the two with the best positive-reply rate (checked against signups and demos) and propose a replacement for the worst. Under 100, say "too early" and keep rotating.
- **Templates:** rewrite any with 0 positive replies after ~150 sends.
- **Audiences:** compare Princeton with the rest; when an audience stops bringing new people or replies, move to the next one (`source-prospects`).
- **Volume:** step up the ramp only if last week had bounces under 2%, no spam complaint, and replies still coming in (`sending-guardrails`). Going past 60 a day means adding inboxes first.

## 3. Deliverability
Bounces, complaints, unsubscribes, any pause and its cause, and per-inbox reply counts (an inbox at zero for 3 days needs a placement check).

## 4. Write it down
- One **Runs** row tagged "weekly review" with the totals.
- **Learnings** rows for anything that changes how we write or who we target, with the IDs as evidence.

## Output
The table, the decisions (keep / replace / rewrite / step up), what's waiting on the user, and the plan for this week's audiences and volume.

## First-email CTA test

Group by Sent E1 CTA. Planned E1 CTA is for pipeline counts only. For clicks use only recipients actually sent that type of link. Compare unique confirmed bookings within 14 days per contact sent E1 in each arm, including demos booked manually after replies. Deduplicate reschedules. Compare mature cohorts, showing counts and positive replies. Compare A (People Search link and reply invitation) with B (direct booking link).
