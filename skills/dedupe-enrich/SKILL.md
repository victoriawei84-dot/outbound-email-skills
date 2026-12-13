---
name: dedupe-enrich
description: Merge prospect lists from every source into one deduplicated master list, find and verify work emails and LinkedIn URLs, and drop people who must not be contacted. Use after source-prospects and before segment-and-prioritize, or when someone has several CSVs of leads to clean up.
---

# Dedupe + enrich

The goal is one row per real person, with a contact route we can trust. Bad data is the main cause of bounces, and bounces get sending domains flagged.

## 1. Merge and dedupe

Run `python3 scripts/dedupe.py master.csv "posts.csv=A - Social post" "engagers.csv=A - Competitor engager" "lookalikes.csv=B - Lookalike" "reviews.csv=C - Competitor review" --dnc do_not_contact.csv --existing tracker_export.csv`.

- **Always label each input with its source** after `=`. The scoring step reads those labels.
- **Match keys, strongest first:** LinkedIn URL → work email → first + last name + company domain → first + last name + company name.
- **Merging:** filled-in values win over blanks. Sources and signals are combined, not overwritten. Someone found in two sources is worth more later.
- **Removed rows** go to `master_removed.csv` with a reason, so they can be audited.
- **`--existing`** takes an export of the Notion tracker, so nobody gets contacted twice across batches.

## 2. Fill gaps (enrichment waterfall)

For each kept row that's missing an email or LinkedIn URL, try these in order and stop at the first good result:

1. **Constants `find_contact`** (usually already done in the daily run): LinkedIn URL in, work email and phone out. Charged only when it finds something; free again within 7 days. Record `enrichment_source = constants`.
2. **A second finder** (Findymail, Hunter or similar) only for people Constants couldn't find, and log `constants gap: no email`.
3. **Still nothing:** leave the email blank. The person can still go to LinkedIn-only outreach if they're T1/T2.

Never guess addresses by pattern (`first@domain`) and send to them unverified. Guessing across a whole domain is the fastest way to burn a sending domain.

## 3. Verify every email

Run every address through a verifier (MillionVerifier, ZeroBounce or NeverBounce) and write `email_status`:

| Verifier result | email_status | Allowed use |
|---|---|---|
| deliverable / valid | `Valid` | Any tier |
| accept-all / catch-all | `Catch-all` | Separate small batch on one inbox; T1/T2 only if the signal is strong |
| undeliverable / invalid | `Invalid` | Never email. LinkedIn only. |
| unknown / risky / timeout | `Invalid` | Treat as invalid; re-verify after 7 days if it matters |

Re-verify any address older than 30 days before it goes into a sequence.

## 4. Compliance filter (before scoring)

- **Personal mailboxes** (gmail, yahoo, outlook, icloud and so on): `dedupe.py` already clears them. Find a work address or use LinkedIn only.
- **Country:** fill `country` and `timezone` from the location. EU/UK rows stay in the list but get held at the scoring step.
- **Do-not-contact list:** check every batch against it. The list includes everyone who ever unsubscribed, bounced hard, asked not to be contacted, or is already a customer, at person and domain level.

## Report back

Give rows in → unique people → kept / removed (by reason), the share in 2+ sources, email coverage (valid / catch-all / none), and the enrichment cost if a paid finder was used. Hand the file to `segment-and-prioritize`.
