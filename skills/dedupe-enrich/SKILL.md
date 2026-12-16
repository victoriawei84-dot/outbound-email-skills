---
name: dedupe-enrich
description: Make sure nobody gets the same email twice and nobody already in talks or already a Constants user gets a cold email. Deduplicates new rows against the email tracker, Artur's LinkedIn/X tracker, the CRM sheet, Constants users and the do-not-contact list, then finds and verifies work emails. Use after source-prospects and before segment-and-prioritize, or when someone has several lists to clean up.
---

# Dedupe + enrich

## Constants credit limit

Enforce constants.round_credit_budget (1,000 credits) per round across all paid operations, including search, pagination, contact lookup, enrichment and retries. The daily limit (150) and per-search limit (20) also apply. Before each paid call, reconcile the round ID and today's spending across rounds in Email round record. Include outstanding reservations. Reserve the call's maximum charge before execution and run one paid call at a time. Clamp the provider limit or reduce the batch to fit both remaining budgets. If the maximum cost cannot be bounded or prior spend is unknown, pause before calling. Replace reservations with confirmed charges; keep unresolved charges reserved. Resume under the same round ID across days and retries. Stop paid work at the round cap or once the list shortfall is filled; never start another round to bypass the cap. Report actual credits and the stopping reason.

## Constants workspace

Use only the Constants Outbound workspace under victoria@constants.io for Constants outreach. Before the first operation in each session and after any account, workspace, or connection change, verify the active workspace on the same access route. In the sidebar, check the account and selected workspace name. For MCP, use a read-only workspace identity check or compare distinctive saved lists with the verified dashboard (previously Princeton headhunters and Outbound). If the connector shows only R-S1 or its workspace is ambiguous, use the verified sidebar instead. If neither route can be verified, pause Constants operations. Credit balances and list counts change and are not identifiers.


One row per real person, with an email we can trust, and **never the same message to the same person twice**. Bad data causes bounces, and bounces get sending domains flagged.

## 1. Dedupe (before spending credits on emails)

Check every new person against all of these (names in `config tracker.dedupe_against`):

| List | Why | What happens |
|---|---|---|
| Email tracker, Contacts tab | Already in the email pipeline | Skip. If they have a new signal, add it to their row's Notes instead |
| Artur's Constants Outbound Tracker (LinkedIn/X Contacts) | Already contacted on another channel | Skip every previously contacted person, regardless of date, including replies, signups and do-not-contact records |
| Constants CRM sheet, Pipeline tab | Already in talks | Skip |
| Constants users (Supabase export) | Already a user | Skip |
| Do-not-contact list | Unsubscribed, bounced, declined, asked to stop | Skip, at person and domain level |

Run `python3 scripts/dedupe.py new_clean.csv "new.csv=Constants" --dnc do_not_contact.csv --existing tracker_contacts.csv` with an export of each list (the script takes `--existing` more than once). Match keys, strongest first: LinkedIn URL → work email → first + last name + company domain → first + last name + company name. Removed rows go to `new_clean_removed.csv` with a reason.

Inside one batch: **at most 2 people per company**, and a reply from anyone at a company stops the sequence for the whole company.

## 2. Emails
1. **Constants `find_contact`** (usually done in `source-prospects`): work email out.
2. **Nothing found:** leave Email blank and Status `No email`. Don't guess `first@domain`.

## 3. Verify every email
Run every address through a verifier (MillionVerifier, ZeroBounce or NeverBounce) and set `Email status`:

| Verifier result | Email status | Use |
|---|---|---|
| deliverable / valid | `Valid` | Any tier |
| accept-all / catch-all | `Catch-all` | Only in a small separate batch from one inbox; stop that batch at 5% bounces |
| undeliverable / invalid / unknown | `Invalid` | Never email |

Re-verify any address older than 30 days before it goes into a batch.

## 4. Compliance filter
- **Personal mailboxes** (gmail, yahoo, outlook, icloud…): skip; work addresses only.
- **Country and timezone** from the location (the timezone sets the 9 AM to 2 PM window). EU/UK rows are held.

## Report back
New rows in → kept / removed (by reason and by list) → with a valid email / catch-all / none. Hand the kept rows to `segment-and-prioritize`.
