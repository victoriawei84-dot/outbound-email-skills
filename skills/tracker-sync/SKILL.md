---
name: tracker-sync
description: Read and write the Constants outbound workbook in Notion, covering the People tracker, Angle library, Sending inboxes, Sourcing log and Weekly review, using the allowed status transitions. Use whenever a workflow step needs to add prospects, move a status, log a send or reply, or reconcile Notion with the sending tool at the end of the day.
---

# Tracker sync (Notion)

Notion is the system of record. The sending tool knows what was sent; Notion knows *why* and *what's next*. Every other skill writes through the rules here.

## Workbook (Notion data sources)

| Database | Data source | One row per |
|---|---|---|
| People | `collection://43543742-d074-813e-87f6-000b0712304c` | prospect |
| Angle library | `collection://43543742-d074-81b4-84fd-000b4fe729d3` | angle × step × variant |
| Sending inboxes | `collection://43543742-d074-81e5-ab6a-000b1d5f9fc7` | inbox |
| Sourcing log | `collection://43543742-d074-819d-bdb6-000bd9d13992` | sourcing pull |
| Weekly review | `collection://43543742-d074-81b3-984b-000b4b211c58` | week |
| Experiment ledger | `collection://43543742-d074-81e2-a8dc-000befeee881` | campaign × slot |
| Skills library | `collection://43543742-d074-814e-9b72-000bfbbe1e8f` | reviewed external skill |

If these IDs stop resolving (the workbook was duplicated or moved), search Notion for "Outbound — People" and update this table.

Always fetch a data source's schema before writing, and use the exact property names. Select values must match existing options; add a new option only on purpose.

## People: status machine

```
Sourced → Qualified → Enriched → Draft ready → Approved → Queued → In sequence → Replied → Trial / demo → Paid
                                                                  ↘ Finished no reply (recycle after 90 days)
Any state → Disqualified | Do not contact | Bounced | Unsubscribed
```

| Transition | Who | Required fields at that point |
|---|---|---|
| → Qualified | segment-and-prioritize | Persona, Tier, Fit score, Source, Signal, Angle, Variant, Location, Country, Timezone; score reasons in Notes |
| → Enriched | dedupe-enrich | Email + Email status, or LinkedIn URL |
| → Draft ready | write-outreach | Draft (T2) or brief (T1) in the page body |
| → Approved | **human only**: per row for T1 (after sending), per batch for T2 and T3 (the launch approval) | — |
| → Queued / In sequence | sending sync | Sending inbox, Sequence step, Last touch, Next touch |
| → Replied | reply-handling | Reply type, Last touch, one-line note |
| → Trial / demo / Paid | human or product data | Notes with plan and date |
| → Unsubscribed / Bounced / Do not contact | reply-handling, sending sync | Also add to the do-not-contact list the same day |

Rules:
- **Never skip `Approved`.** Only a human sets it. For T2 and T3 it's set for the whole batch when the human approves the launch; never set it in bulk without that go-ahead.
- **Never move a row out of a terminal state** (`Paid`, `Unsubscribed`, `Do not contact`, `Bounced`), except moving `Bounced` → `Enriched` after a new address is verified.
- **Never delete rows.** Disqualify them with a reason, so the dedupe step remembers them.
- **Dedupe before insert:** search People by LinkedIn URL, then email, before creating a row. If the person exists, update that row: add the new source and signal and keep the old ones.

## Writing in bulk
- Create rows in batches of up to 100 per call. Leave `Owner` blank unless it's known.
- Dates are ISO (`date:Last touch:start`). Multi-select values go in as JSON arrays.
- Put long text (T1 briefs, T2 drafts, reply threads) in the **page body**, not in properties.

## End-of-day reconcile (daily)
1. Pull today's sends, replies, bounces and unsubscribes from the sending tool (export or API).
2. For each event, find the People row (email, then LinkedIn) and apply the transition above. Advance `Sequence step`, and set `Next touch` from the sequence schedule.
3. Update `Sends / Replies / Positive replies` on the Angle library rows for every angle × variant that sent today.
4. Update the Sending inboxes rows: bounce %, complaint %, status, last health check. Apply the pause rules from `sending-guardrails`.
5. Report: sends by tier, new replies by type, statuses changed, any inbox paused, and any row that couldn't be matched (list them; don't guess).

## Exports
- To feed `dedupe.py --existing`, export People (name, email, LinkedIn URL) to CSV first.
- The do-not-contact list is every People row whose Status is `Unsubscribed`, `Bounced` or `Do not contact`, plus any domain-level entries kept in that list's CSV.
