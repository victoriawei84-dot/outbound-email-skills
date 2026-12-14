---
name: tracker-sync
description: Read and write the Constants outbound workbook in Notion, covering the Outbound page and its Email, LinkedIn, Weekly Review and Experiment pages, using the allowed status transitions. Use whenever a workflow step needs to add prospects, move a status, log a send or reply, or reconcile Notion with the sending tool at the end of the day.
---

# Tracker sync (Notion)

Notion is the system of record. The sending tool knows what was sent; Notion knows *why* and *what's next*. Every other skill writes through the rules here.

## Workbook (Notion data sources)

Notion has one main page, **Outbound**, with four pages under it. Each page holds its own databases. Everything else (templates, rules, inbox list, search queries) lives in this repo.

```
Outbound
├── Email          → Email database
├── LinkedIn       → LinkedIn database
├── Weekly Review  → Weekly review database
└── Experiment     → Experiment database
```

| Page | Database | Data source | One row per |
|---|---|---|---|
| Email | Email | `collection://43543742-d074-813e-87f6-000b0712304c` | prospect (email sequence) |
| LinkedIn | LinkedIn | `collection://43543742-d074-81fb-b073-000b02595cb9` | prospect on LinkedIn (T1/T2), linked to its Email row; run by the LinkedIn repo ([outbound-linkedin-skills](https://github.com/victoriawei84-dot/outbound-linkedin-skills)) |
| Weekly Review | Weekly review | `collection://43543742-d074-81b3-984b-000b4b211c58` | week |
| Experiment | Experiment | `collection://43543742-d074-8126-b45b-000b7675b907` | batch (one row per batch) |

Pages: Outbound `43543742d07481b78184c2fdec2a0409`; Email `43543742d074812c89f6f256b7d78ec3`; LinkedIn `43543742d074813c8441eb6028d47fc0`; Weekly Review `43543742d07481cf9525e35e2989de3b`; Experiment `43543742d07481b09d10e8add5e0824f`.

Every person sits on one ladder (rules in `segment-and-prioritize`): Intent, Signal, Fit or Skip. On Email rows it is `Tier` (T1 Intent / T2 Signal / T3 Fit); on LinkedIn rows it is `Track` (A Intent / B Signal; Fit-only people aren't added). Every row also has `Persona` (Recruiter / BD). Views sort recruiters first, then by Tier or Track, so the hottest recruiters are on top; Skips are never added.

A new database goes on the page it belongs to, never on the Outbound page itself. If these IDs stop resolving (the workbook was duplicated or moved), search Notion for the "Outbound" page and update this table.

Always fetch a data source's schema before writing, and use the exact property names. Select values must match existing options; add a new option only on purpose.

## Email: status machine

```
Sourced → Qualified → Enriched → Draft ready → Approved → Queued → In sequence → Replied → Demo booked → Demo held → Paid
                                                                                    ↘ No-show (rebook once, then stop)
                                                                  ↘ Finished no reply (recycle after 90 days)
Any state → Disqualified | Do not contact | Bounced | Unsubscribed
```

| Transition | Who | Required fields at that point |
|---|---|---|
| → Qualified | segment-and-prioritize | Persona, Tier, Fit score, Source, Signal, Template, Batch, Location, Country, Timezone; score reasons in Notes |
| → Enriched | dedupe-enrich | Email + Email status, or LinkedIn URL |
| → Draft ready | write-outreach | Personalized E1 in the page body (T1: plus the brief) |
| → Approved | **human only**: per row for T1 (after sending), per batch for T2 and T3 (the launch approval) | — |
| → Queued / In sequence | sending sync | Sending inbox, Sequence step, Last touch, Next touch |
| → Replied | reply-handling | Reply type, Last touch, one-line note |
| → Demo booked / Demo held / No-show / Paid | reply-handling, human | Demo date in Next touch; outcome and next step in Notes |
| → Unsubscribed / Bounced / Do not contact | reply-handling, sending sync | Also add to the do-not-contact list the same day |

Rules:
- **Never skip `Approved`.** Only a human sets it. For T2 and T3 it's set for the whole batch when the human approves the launch; never set it in bulk without that go-ahead.
- **Never move a row out of a terminal state** (`Paid`, `Unsubscribed`, `Do not contact`, `Bounced`), except moving `Bounced` → `Enriched` after a new address is verified.
- **Never delete rows.** Disqualify them with a reason, so the dedupe step remembers them.
- **Dedupe before insert:** search Email by LinkedIn URL, then email, before creating a row. If the person exists, update that row: add the new source and signal and keep the old ones.

## LinkedIn: stage machine

```
To connect → Commented on post / Invite sent → Connected → DM1 sent → DM2 sent → DM3 sent (Track B only) → Replied → Demo booked → Demo held → Paid
Any state → Not accepted | Withdrawn | No reply | Do not contact
```

- Create a LinkedIn row only for T1/T2 people you'll actually touch on LinkedIn, and link it to the Email row (`Email row` relation). Copy Persona, Tier, Batch, Template, Signal. Leave `Track` empty; the LinkedIn repo sets it and moves the stages.
- Set `Invite sent`, `Connected on`, `Last touch` and `Next touch` as stages move. A reply on either channel sets `Reply type` on both rows.
- LinkedIn stages move only after the user says what they sent by hand; Claude never sends on LinkedIn.
- Withdraw invites still pending after 10 days (`Withdrawn`). `Do not contact` on either row applies to both.

## Writing in bulk
- Create rows in batches of up to 100 per call. Leave `Owner` blank unless it's known.
- Dates are ISO (`date:Last touch:start`). Multi-select values go in as JSON arrays.
- Put long text (T1 briefs, E1 drafts, reply threads) in the **page body**, not in properties.

## End-of-day reconcile (daily)
1. Pull today's sends, replies, bounces and unsubscribes from the sending tool (export or API).
2. For each event, find the Email row (email, then LinkedIn URL) and apply the transition above. Advance `Sequence step`, set `Next touch` from the sequence schedule, and tick `Opened` / `Clicked` from the tool's tracking. New bookings from the CPO's booking tool set `Demo booked` (match by email).
3. Check bounce and complaint rates per inbox from the sending tool and update `inboxes.csv`. Apply the pause rules from `sending-guardrails`.
4. Experiment rows are written by `weekly-review`, not daily.
5. Report: sends by tier, new replies by type, statuses changed, any inbox paused, and any row that couldn't be matched (list them; don't guess).

## Exports
- To feed `dedupe.py --existing`, export Email (name, email, LinkedIn URL) to CSV first.
- The do-not-contact list is every Email row whose Status is `Unsubscribed`, `Bounced` or `Do not contact`, plus any domain-level entries kept in that list's CSV.
