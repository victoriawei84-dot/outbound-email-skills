---
name: outbound-run
description: Start here. Runs the Constants email outbound end to end (source with Constants: recruiters who recently posted a hiring post first, then Princeton alumni, either one qualifies; dedupe; rank into T1 and T2; write template × format emails; send inside the ramp and the 9 AM to 3 PM window; handle replies; sync the Google Sheet tracker; weekly review) and tells you which step is next. Use when someone says "run outbound", "start a new batch", "what should I do today in email", or invokes /outbound-run.
---

# Outbound run (orchestrator)

## Recruiter campaign preparation in Smartlead

Complete sourcing, deduplication and the batch composition report first. Wait for the user's list review before preparing copy. For approved recruiter batches, prepare the campaign directly through Smartlead MCP without creating Gmail drafts. Confirm the connected Smartlead account from an existing Constants campaign. Reuse the recorded campaign ID on retries. For a new batch use create_campaign, verify it is inactive, attach approved sender accounts, save the sequence and add deduplicated leads with their individual content. Check suppressions, preview the rendered HTML table and links per recipient, validate the campaign and check for blank variables. Record the campaign ID and prepared count in the tracker. Launch only with explicit sending authorization and within mailbox limits.

## Daily draft preparation

Daily draft preparation (18:00 Asia/Shanghai). Run outbound-run, source-prospects and write-outreach. Verify victoria@constants.io / Constants Outbound on the search route. Search yesterday's English LinkedIn hiring posts, prioritizing North America, then backfill from eligible inventory. Deduplicate against both trackers and both mailboxes' Sent and Drafts. December 24–27, 2026: only source, deduplicate, enrich and add prospects to the outreach list. Pause all drafting, including follow-ups. Resume on December 28. From December 28, 2026, prepare up to 25 first-touch drafts per mailbox per Shanghai date. Count drafts already prepared that day. Seek 1–5 real candidates per brief. Describe Constants as an AI people search tool. Separately review due or overdue proposed follow-up dates, rolling non-working dates forward to the next business day. Draft once in the original sent thread only after checking replies, opt-outs, bounces, existing follow-ups and recorded bookings. If eligibility is uncertain, hold. Include 1–2 verified matches or ask which role to test. Use Gmail API. Save drafts only; never send or schedule. Update the tracker and round record with Shanghai timestamp, draft/thread IDs, status and shortfalls. Resume partial runs without duplicates.

## Yesterday-first outreach sequence

On each requested recruiter outreach run, search the full previous UTC calendar day for recruiters and headhunters who personally published a relevant English LinkedIn hiring post. Prioritize agencies and independent recruiters and exclude very large employers. This pass takes precedence over inventory-first and gap-only sourcing below. Page through the available results even when inventory or the batch target is already full. Verify the author, opening and post date, keep the original URL, and deduplicate against both trackers before enriching work emails. If a credit limit or provider limit interrupts the search, record the cursor and mark coverage incomplete.

Assign every discovered eligible poster to the first-touch queue once. For approved sending, use yesterday’s queue first. Only if it falls short, fill the remaining slots from eligible unsent tracker contacts or earlier posting dates, newest first. Carry overflow ahead of older inventory. Record sent, queued, missing-email and excluded outcomes so every discovered poster is accounted for. Reconcile actual sends before marking Sent. Existing suppression, approval and mailbox limits apply. Run this sequence for daily draft preparation and on request.


## Pre-send demo check

Only when an approved daily batch is ready to send or schedule, immediately before handing it to Gmail, read the shared Constants Demo calendar under victoria@constants.io and reconcile new bookings, reschedules and explicit cancellations against Email contact list by event ID and verified attendee email. Use that check for the day’s first emails and follow-ups. Record confirmed bookings, stop the sequence and cancel confirmed pending follow-ups in the assigned Gmail inbox. Verify cancellation; flag any still scheduled. If the calendar cannot be read, hold scheduling until checked. Skip calendar reads on non-sending days and during click sync. Keep this check silent; record outcomes in the tracker without a separate notification. A missing event is not proof of cancellation.

## Current operating rule

Start every run with available inventory. In Email contact list count distinct unsent, unblocked, verified contacts eligible for the next round, excluding scheduled rows and historical Contacts matches. Record usable count, next round’s approved capacity and shortfall in Email round record. Work existing rows first. If pending verification would fill the shortfall, verify those first. Search only for the remaining gap. Resume source-prospects’ saved prompt cycle from Email round record; a run with enough inventory leaves the rotation in place.


## Current direct Gmail workflow

Apply the direct Gmail pre-send check and tracking rules in sending-guardrails. Use the configured physical-address footer on every email. Record opens as unknown. Keep trial visits, demo-link visits and confirmed bookings separate; missing telemetry stays unknown. Report unique booked demos per 100 sent and show the underlying counts. Apply these rules whenever legacy examples assume an add-on.

## Constants credit limit

Enforce constants.round_credit_budget (1,000 credits) per round across all paid operations, including search, pagination, contact lookup, enrichment and retries. The daily limit (150) and per-search limit (20) also apply. Before each paid call, reconcile the round ID and today's spending across rounds in Email round record. Include outstanding reservations. Reserve the call's maximum charge before execution and run one paid call at a time. Clamp the provider limit or reduce the batch to fit both remaining budgets. If the maximum cost cannot be bounded or prior spend is unknown, pause before calling. Replace reservations with confirmed charges; keep unresolved charges reserved. Resume under the same round ID across days and retries. Stop paid work at the round cap or once the list shortfall is filled; never start another round to bypass the cap. Report actual credits and the stopping reason.

## Constants workspace

Use only the Constants Outbound workspace under victoria@constants.io for Constants outreach. Before the first operation in each session and after any account, workspace, or connection change, verify the active workspace on the same access route. In the sidebar, check the account and selected workspace name. For MCP, use a read-only workspace identity check or compare distinctive saved lists with the verified dashboard (previously Princeton headhunters and Outbound). If the connector shows only R-S1 or its workspace is ambiguous, use the verified sidebar instead. If neither route can be verified, pause Constants operations. Credit balances and list counts change and are not identifiers.


This skill doesn't do the work itself. It checks where things stand and runs the right step skill, in order, stopping for the user at the gates.

## 0. Pre-checks (every run)
1. Read `config/outbound.config.yaml`. If `sender.physical_address`, `cta.landing_pages` or `tracker.url` is still `TODO`, **stop before any sending step** and ask for it. Sourcing, ranking and drafting can still run.
2. `python3 scripts/send_plan.py inboxes.csv --first-send …` for today's limit (10 a day in weeks 1–2). If no inbox is warm, sending is off; say when it will be.
3. Read the last Runs row and the Learnings tab; carry over any open decision.

## 1. Pick the mode
| The user says / the situation | Run |
|---|---|
| "new batch", after the inventory check identifies a shortfall | full pipeline: steps 2–7 |
| "what's today", or a weekday morning | the daily rhythm |
| a pasted reply, or "handle replies" | `reply-handling` → `tracker-sync` |
| Monday, or "what's working" | `weekly-review` |
| emails landing in spam, bounces rising | `sending-guardrails`, pause triggers first |

## 2–7. Full pipeline
| # | Skill | Gate |
|---|---|---|
| 2 | `source-prospects`: Constants list + signal searches by audience (recent agency hiring → Princeton recruiters → Princeton BD → recruiters → BD), emails, rows into the tracker | — |
| 3 | `dedupe-enrich`: against the email tracker, Artur's tracker, the CRM sheet, users, do-not-contact; verify emails | — |
| 4 | `segment-and-prioritize`: rank; T1 = Princeton or posted a role; T2 = the rest; template, format, batch | Glance at the T1 list |
| 5 | `write-outreach`: E1 per person (template × format × Princeton), follow-ups loaded | **You approve each T1 email · you approve each T2 batch** |
| 6 | `sending-guardrails`: pre-flight, today's ramp limit, window | Sends start only after the approval above; T2 then goes automatically |
| 7 | `tracker-sync`: rows → `In sequence` | — |

Never skip a gate. Claude never sends without the user's approval for that specific batch or email.

## Daily rhythm (about 30 minutes of your time)
1. **Health (2 min):** bounces, complaints, pauses; today's limit.
2. **Replies (2–3× a day):** `reply-handling`. Positives first, within 30 minutes.
3. **T1 review:** read and approve today's T1 drafts (Princeton, posted a role).
4. **T2 approval:** any batch waiting. Read the summary and 5 samples, approve or drop names.
5. **End of day:** `tracker-sync` (sends, clicks, signups, demos; stop what must stop; Runs row).

## Output of every run
What ran, the counts, today's limit and how much of it is used, what's waiting on you (T1 drafts, batch approvals, replies), anything paused, and the next step.
