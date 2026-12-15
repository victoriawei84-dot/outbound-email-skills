---
name: tracker-sync
description: Read and write the Constants Email Tracker (a Google Sheet with Contacts, Runs, Search quality and Learnings tabs) using the allowed status moves, keep it in step with the sending tool every day (sends, clicks, replies, bounces), match signups and booked demos so sequences stop, and log each run. Use whenever a step adds people, moves a status, logs a send or reply, or at the end of the day.
---

# Tracker sync

Create a fresh standalone three-tab tracker per batch. Use the colleague’s workbook as the format reference. Import only this batch. Check historical trackers and suppression lists solely for deduplication.


## Current direct Gmail workflow

Apply the direct Gmail pre-send check and tracking rules in sending-guardrails. Use the configured physical-address footer on every email. Record opens as unknown. Keep trial visits, demo-link visits and confirmed bookings separate; missing telemetry stays unknown. Report unique booked demos per 100 sent and show the underlying counts. Apply these rules whenever legacy examples assume an add-on.

## Constants workspace

Use only the Constants Outbound workspace under victoria@constants.io for Constants outreach. Before the first operation in each session and after any account, workspace, or connection change, verify the active workspace on the same access route. In the sidebar, check the account and selected workspace name. For MCP, use a read-only workspace identity check or compare distinctive saved lists with the verified dashboard (previously Princeton headhunters and Outbound). If the connector shows only R-S1 or its workspace is ambiguous, use the verified sidebar instead. If neither route can be verified, pause Constants operations. Credit balances and list counts change and are not identifiers.


The email tracker is a **Google Sheet, "Constants Email Tracker"** (config `tracker.url`), with the same tabs as Artur's Constants Outbound Tracker. It's the source of truth for email; the sending tool is where emails go out.

**Access:** through a Google Drive / Sheets connector when one is connected. Until then, Claude keeps the tabs as CSVs in `data/email-tracker/` (git-ignored) and tells the user which rows to paste or import. The empty tabs are in `examples/tracker/` to import into a new sheet.

## Tabs
| Tab | One row per | Columns |
|---|---|---|
| **Contacts** | person | ID, Added, Audience, Persona, Tier, Princeton, First name, Last name, Title, Company, Company size, LinkedIn, Email, Email status, Location, Timezone, Signal, Signal link, Signal date, Template, Format, Subject, Batch, Tracked link, Inbox, Status, Step, E1 sent, E2 sent, E3 sent, Next send, Opened, Clicked link, Reply date, Reply type, Reply, Demo booked, Demo date, Signed up, Active, Paid, Notes |
| **Runs** | run (each sourcing or sending day) | Date, Run, Audience, Searched, Kept, With email, Disqualified, T1 drafted, T2 drafted, Approved, Sent, Opened, Replies, Positive, Demos booked, Signups, Bounces, Unsubscribed, Credits used, Stopped at, Notes |
| **Search quality** | Constants query | Date, Audience, Query, Results, Relevant, With email, Credits, Issues, Best example, Worst example |
| **Learnings** | lesson | Date, Area, Learning, Evidence (IDs, counts), Rule now |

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
3. **Demos:** read the calendar (config `demo.calendar_tool`) for bookings by these people; set `Demo booked` and Demo date.
4. **Stop what must stop:** anyone replied, declined, booked or signed up and still active in the sending tool → stop them there, and say so.
5. **Runs row:** today's counts, credits used, where it stopped, any pause.
6. **Learnings:** add a row only for something lasting (what got replies, what to avoid), with the IDs as evidence.

## Report
"Synced N rows: X sent (open rate O%, reply rate R%), Y replies (Z positive), W clicks, V signups, U demos booked, T bounces. Stopped S sequences. Waiting on you: …"

For sign-in attribution, capture a tagged auth-page visit on arrival, preserve the opaque contact ID and sequence step through the auth flow, and emit login success only after a confirmed session. Count a new signup only when a new account is created. Deduplicate retries. Until the product implements and tests these events, leave them unknown.
