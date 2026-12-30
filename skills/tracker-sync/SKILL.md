---
name: tracker-sync
description: Read and write the Constants Email Tracker (a Google Sheet with Contacts, Runs and Unsubscribe tabs) using the allowed status moves, keep it in step with the sending tool every day (sends, clicks, replies, bounces), match signups and booked demos so sequences stop, and log each run. Use whenever a step adds people, moves a status, logs a send or reply, or at the end of the day.
---

# Tracker sync

## Shared Outbound Tracker access

For this spreadsheet, the following limits take precedence over every workflow below, including deduplication, cleanup and restoration. Read and reconcile only explicitly named ranges in `Email contact list` and `Email round record`. Never access `Backlog`, `Social Media Contacts` or any other colleague-owned tab, even for read-only checks. Avoid whole-workbook reads and exports.

Never delete or clear tracker content, rewrite a filtered range to drop records, or create, remove or otherwise restructure tabs. A request to clean up unsent contacts does not authorize removal. Clarify the exact tab, range and intended action before proceeding with any conflicting request. Leave Backlog restoration to its owners and do not initiate rollback of the user's intentional email cleanup.


## Follow-up and breakup email tracking

Maintain Proposed follow-up date separately from the actual E2 schedule. Calculate it three business days after confirmed E1 Sent at in the recipient’s local timezone. If a manually proposed date falls on a weekend or a known local holiday, move it to the first following business day. Leave the date blank while E1 has no confirmed sent date or the contact has replied, booked, opted out, or already had E2 sent/cancelled. Keep the proposal separate from any Gmail scheduling action.


In Email contact list use Follow-up time (with timezone) and Follow-up status for E2, and Breakup email time (with timezone) and Breakup email status for E3. After verifying the Gmail queue, record Scheduled and the scheduled time. Once Gmail confirms the send, record Sent and the actual send time. On a reply or confirmed booking, cancel affected pending emails and record Cancelled — reply or Cancelled — booked with the cancellation time after checking that the queued message was removed. For a planned email that was never queued, record cancellation when the step is suppressed. Leave sent steps intact. If Gmail cancellation fails, keep the scheduled state and log the issue. Use timezone-aware timestamps and update the matching step only.

## Current operating rule

For A use the direct People Search URL with ?r=<tracker contact ID>. Verify visits in PostHog project 604824 under Pageview → Current URL by exact r parameter and landing path. Exclude internal test IDs and deduplicate by contact. Keep B on the direct Cal.com booking URL.

Use the direct Cal.com event URL for B. Leave click metrics unavailable and reconcile confirmed bookings via the shared calendar.

Canonical spreadsheet is the colleague’s shared Constants Outbound Tracker (config tracker.url). Use only Email contact list for email pipeline records and Email round record for email runs. Its original Contacts tab is read-only history for dedupe. Keep email opt-outs in Email contact list using status Do not contact; preserve prior suppression sources. Record signal, signal source/date, verification result, planned and actual CTA, and scheduled time with timezone. Keep one Email round record row per run ID and update that row on reconciliation. At run start write Run date and Start time (Asia/Shanghai) as native date and time values from the same instant. Preserve both on retry. Record the ICP/query, usable inventory, approved capacity, shortfall, newly found candidates, reviewed and eligible counts, exclusions, credits, drafts, scheduled emails, confirmed Gmail sends, new replies, demos booked, and limits or errors. Count confirmed sends separately from scheduled messages. Leave unknown metrics blank and record verified zeroes explicitly.


Use dedicated Contacts columns Planned E1 CTA and Sent E1 CTA. Both groups place “Constants People Search” under Artur’s title with the direct People Search URL tagged with the tracker contact ID. A invites a reply. B adds a direct Cal.com link in its CTA. Neither includes a sign-in or trial link. Balance assignments within audience and sender; keep each assignment on retry. Leave unassigned contacts blank until drafting. When a draft changes, update its plan and remove unused draft links. On confirmed send, record the actual variant from the sent message and preserve it. Leave inapplicable visit metrics blank; report N/A rather than zero. Track confirmed signups and bookings for all variants, including bookings arranged by reply.


Use the single permanent email tracker in Victoria’s Drive at config tracker.url for every outbound email run. Keep the initial 56 contacts and append new unique prospects to Contacts. Before enrichment or adding a new prospect, compare against Contacts, Unsubscribe, and the separate LinkedIn/X Contacts history. Exclude anyone previously contacted on LinkedIn at any date. Match normalized profile URL or work email, then full name plus company; hold ambiguous identities. Keep historical records in their source tracker. Recheck exclusions before sending.


## Current direct Gmail workflow

Apply the direct Gmail pre-send check and tracking rules in sending-guardrails. Use the configured physical-address footer on every email. Record opens as unknown. Keep trial visits, demo-link visits and confirmed bookings separate; missing telemetry stays unknown. Report unique booked demos per 100 sent and show the underlying counts. Apply these rules whenever legacy examples assume an add-on.

## Constants workspace

Use only the Constants Outbound workspace under victoria@constants.io for Constants outreach. Before the first operation in each session and after any account, workspace, or connection change, verify the active workspace on the same access route. In the sidebar, check the account and selected workspace name. For MCP, use a read-only workspace identity check or compare distinctive saved lists with the verified dashboard (previously Princeton headhunters and Outbound). If the connector shows only R-S1 or its workspace is ambiguous, use the verified sidebar instead. If neither route can be verified, pause Constants operations. Credit balances and list counts change and are not identifiers.


Use the shared tracker and email tabs specified above. It's the source of truth for email; the sending tool is where emails go out.

**Access:** through a Google Drive / Sheets connector when one is connected. Until then, Claude keeps the tabs as CSVs in `data/email-tracker/` (git-ignored) and tells the user which rows to paste or import. The empty tabs are in `examples/tracker/` to import into a new sheet.

## Tabs
| Tab | One row per | Columns |
|---|---|---|
| **Contacts** | person | ID, Added, Audience, Persona, Tier, Princeton, First name, Last name, Title, Company, Company size, LinkedIn, Email, Email status, Location, Timezone, Signal, Signal link, Signal date, Template, Format, Subject, Batch, Tracked link, Inbox, Status, Step, E1 sent, E2 sent, E3 sent, Next send, Opened, Clicked link, Reply date, Reply type, Reply, Demo booked, Demo date, Signed up, Active, Paid, Notes |
| **Runs** | run (each sourcing or sending day) | Date, Run, Audience, Searched, Kept, With email, Disqualified, T1 drafted, T2 drafted, Approved, Sent, Opened, Replies, Positive, Demos booked, Signups, Bounces, Unsubscribed, Credits used, Stopped at, Notes |
| **Unsubscribe** | blocked person or explicitly blocked domain | Email, Domain, Scope, Requested at, Received by inbox, Contact ID, Gmail thread ID, Notes |

For each round append one Runs row with run ID, audience, sources, dedupe counts by reason, actions, results and pending checks. Use Notes for query quality and lessons.

**IDs:** `e1`, `e2`, … continuing from the highest in Contacts (LinkedIn uses `li`, X uses `x`, so IDs never clash). The ID is also the `r=` code in the tracked link.

## Status moves
```
Sourced → Qualified → Draft ready → Approved → In sequence → (Clicked) → Finished no reply
                                                    ↘ Replied → Demo booked → Demo held
                                                    ↘ Signed up
Any → Declined | Not now | Bounced | Unsubscribed | Do not contact | Disqualified | No email
```
- Only move forward, except `Not now` → `Qualified` when its date comes.
- `Approved` only after the user's approval in chat (each T1, or the T2 batch).
- `Declined`, `Unsubscribed`, `Bounced` and `Do not contact` also go on the do-not-contact list, the same day.
- Never delete rows. Use a status with a reason in Notes.

## Daily sync (end of every sending day)
1. **From the sending tool:** sends (E1/E2/E3 dates, inbox), opens, replies, bounces, opt-out replies (Status `Unsubscribed` + do-not-contact the same day), OOO.
2. **Clicks and signups:** clicks on the tracked link; signups matched by `r=` code (from the team's PostHog matching in Artur's tracker) or by name/email. Set `Clicked link`, `Signed up`, `Active`, `Paid`.
3. **Demos:** Use bookings already reconciled by the silent pre-send check in sending-guardrails. Read the calendar only once immediately before the day’s approved Gmail batch. Skip calendar reads during end-of-day reporting and the separate 15-minute B-link click sync.
4. **Stop what must stop:** anyone replied, declined, booked or signed up and still active in the sending tool → stop them there and record the outcome in the tracker. Keep routine booking checks silent.
5. **Runs row:** today's counts, credits used, where it stopped, any pause.
6. **Learnings:** add a row only for something lasting (what got replies, what to avoid), with the IDs as evidence.

## Report
"Synced N rows: X sent (opens unknown, reply rate R%), Y replies (Z positive), W clicks, V signups, U demos booked, T bounces. Stopped S sequences. Waiting on you: …"

For sign-in attribution, capture a tagged auth-page visit on arrival, preserve the opaque contact ID and sequence step through the auth flow, and emit login success only after a confirmed session. Count a new signup only when a new account is created. Deduplicate retries. Until the product implements and tests these events, leave them unknown.
