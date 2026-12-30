---
name: outbound-run
description: Use this skill for “跑今天的新100封，只做 Smartlead 草稿”. Start here. Runs the Constants email outbound end to end (source with Constants: recruiters who recently posted a hiring post first, then Princeton alumni, either one qualifies; dedupe; rank into T1 and T2; write template × format emails; send inside the ramp and the 9 AM to 3 PM window; handle replies; sync the Google Sheet tracker; weekly review) and tells you which step is next. Use when someone says "run outbound", "start a new batch", "what should I do today in email", or invokes /outbound-run.
---

# Outbound run (orchestrator)

## Shared Outbound Tracker access

For this spreadsheet, the following limits take precedence over every workflow below, including deduplication, cleanup and restoration. Read and reconcile only explicitly named ranges in `Email contact list` and `Email round record`. Never access `Backlog`, `Social Media Contacts` or any other colleague-owned tab, even for read-only checks. Avoid whole-workbook reads and exports.

Never delete or clear tracker content, rewrite a filtered range to drop records, or create, remove or otherwise restructure tabs. A request to clean up unsent contacts does not authorize removal. Clarify the exact tab, range and intended action before proceeding with any conflicting request. Leave Backlog restoration to its owners and do not initiate rollback of the user's intentional email cleanup.


## Authorized daily recruiter campaign sequence

For the Dec 30 production batch 4943548 and future standing daily sends, use one campaign with three automatic EMAIL steps. Keep the E1 subject. Leave E2 and E3 subjects empty so each replies to the previous email in the original thread. Set delays to 0, 3, and 7 active days respectively, relative to the preceding actual send. Use Monday–Friday 09:00–17:00 America/New_York and respect sender capacity across all steps. Verify sequence IDs, blank follow-up subjects, delays, active days, stop-on-reply and unsubscribe suppression before launch. Any reply stops the sequence immediately regardless of sentiment. Honor unsubscribe and written opt-outs across mailboxes and campaigns. This standing authorization supersedes older first-touch-only and separate-subject rules for production batches; explicit draft-only requests still stay drafts.


## 跑今天的新100封，只做 Smartlead 草稿

This exact request starts today's new recruiter batch. Use the user's local date for the batch label and UTC for the hiring-post discovery window. Count 100 distinct new recipients with verified work emails, one E1 each. Prepare E2 and E3 in the same sequence; neither adds to the quota. Keep unfinished earlier batches and their campaign IDs, recipients, progress and costs separate. On a same-day retry, resume today's recorded batch and inactive campaign instead of opening another. Dedupe against historical and in-flight recipients and suppressions before allocating a slot.

Follow the current daily steps below. Report the four sourcing-tier counts and continue directly to drafting under this standing instruction unless the user explicitly requests list review. For an agency listing use its original job URL. Source candidates through Constants in the verified Outbound workspace; GitHub is supporting evidence where relevant. Collect each completed brief while the remaining searches run. Only a genuinely zero-result search or a contact without a specific opening qualifies for cold copy. A blocked or unresolved search stays pending.

Use Smartlead only for drafts. Verify both integrations on the actual execution route, including the intended workspace and inactive campaign. Reuse existing lead IDs. Never activate, schedule or send under this trigger. Report today's target, completed, pending, confirmed Smartlead saves, per-role verified candidates and E1/E2 allocations, and actual credits. Count a recipient complete after all three steps and their rendered content have been checked in Smartlead. Label unverified saves and offline drafts separately. These rules take precedence over generic batch-resume, list-review and sending instructions below.

## Direct-to-Smartlead recruiter runs (local and cloud)

Highest-priority send gate: configure and read back REPLY_TO_AN_EMAIL on each sending campaign before activation or resumption. If this cannot be verified, keep the campaign paused. As soon as Smartlead receives a reply, stop the remaining sequence for that recipient regardless of sentiment. Do not wait for classification or the daily report. Keep separately queued follow-ups in draft unless reply suppression can be enforced at send time. Any reply ends that recipient’s current outreach sequence. An unsubscribe or a written opt-out (including “stop”) suppresses future outreach across sender mailboxes and campaigns. Cancel all pending follow-ups and goodbye emails for that recipient, including separately queued steps. Before importing, scheduling or releasing a follow-up batch, reconcile replies and opt-outs across connected mailboxes and Smartlead against its recipients; exclude suppressed recipients even if drafts already exist.

### Daily Smartlead-only engagement report

For each first-touch send-date cohort, report attempted, delivered (state how determined), bounced, unique opens and open rate; then unique recipients clicking each of the shortlist, booking link and signature homepage, divided by delivered first-touch recipients. Use per-message click_details and normalize URLs to the three destinations. Deduplicate by recipient and destination; exclude internal test messages and flag scanner artifacts when detectable. If destination-level telemetry is missing, report unavailable, not zero. A link click measures a click, not destination page load, booking or signup. Do not use PostHog for this report.

For a pre-send test gate, keep production paused. Verify Smartlead tracking exclusions and inspect delivered HTML. Associate click events with the exact test message and each destination. Resume the authorized production schedule only after all three destinations pass. Test sends can contain direct URLs; test delivery or aggregate clicks alone do not verify per-destination tracking.

### Daily carryover and dated greeting

Production recruiter sending is restricted to Monday through Friday, 09:00–17:00 America/New_York. Verify the saved Smartlead weekdays and timezone before launch. Weekend research, drafting and internal reporting can continue; roll unsent outreach into the next weekday after rechecking suppression and mailbox capacity.

Default daily discovery and first-touch volume are both uncapped by 100. An explicit batch size applies to that batch only. Reconcile prior sends to the original tracker and deduplicate eligible unsent inventory first. Independently search the entire target US Eastern posting date (America/New_York, midnight to next midnight converted to UTC); use the preceding complete date by default. Continue through available pages or documented service limits even if inventory is already sufficient. Preserve coverage and overflow in Constants. Prepare all eligible unique recipients, carryover first, then new posters. For authorized sends, schedule as many as available healthy sender capacity and approved windows allow after other queued sends and due follow-ups. Roll excess forward; preserve mailbox limits, suppressions and immediate stop-on-reply. Do not append extra recipients to an already authorized fixed-size campaign. Report eligible, drafted, scheduled, sent and carried forward separately. This takes precedence over older daily-100 and shortfall-only defaults.

At the start of each day, count distinct previously sourced personal hiring-post recruiters still awaiting a first send. Separate ready E1 drafts, eligible undrafted overflow and already scheduled recipients. Deduplicate across prior campaigns, sent history, Constants saved lists and suppressions. Use the eligible carryover first, reusing its drafts and lead IDs. Report confirmed E1 sends independently of E2 and E3. When authorized to send, clear carryover within approved capacity and verify sends before starting discovery. A draft-only run prepares the carryover and reports the pending send gate. After carryover is cleared, discover as many new eligible posters as possible and retain overflow for the next day. This changes run order, not scheduling or sending authorization.

For batches dated 2026-12-30 and 2026-12-31 only, put “Happy New Year!” immediately after the salutation in E1 only. Keep E2 and E3 unchanged. Preserve the greeting on retries without duplicating it.


Start with `$outbound-run 跑今天的新100封，只做 Smartlead 草稿`. Start immediately and reuse today's inactive campaign if it exists. The designated local or cloud executor owns the queue. Keep previous campaigns and stopped schedules separate.

During sourcing and drafting, read existing tracker tabs for historical deduplication and suppression. After actual production sends, reconcile Smartlead per-recipient receipts into the existing Email contact list and Email round record during daily reporting. Match by normalized work email; deduplicate by campaign, lead, step and receipt. Record sender, step and actual timestamp with timezone, adding missing contacts only after send. Preserve later reply, unsubscribe and bounce states. Exclude previews, tests, drafts and scheduled-only rows. Verify saved rows and batch counts; retry missing receipts on the next daily run. Do not create a tracker, add tabs, rebuild deleted inventories, download lists, or stage drafts in Gmail. Use Constants saved results for overflow. Create a separate audit sheet only if the user explicitly requests it. Put the original post, brief key, search ID or list URL, observed charge and E1/E2 assignments in the existing Smartlead lead's custom fields as each becomes available. Preserve existing fields and any in-flight identifiers on retries.

Verify the MCP connection with free get_lists on the same route before a paid call. Match a distinctive list ID to the dashboard under victoria@constants.io / Constants Outbound. OAuth success alone is insufficient. If MCP only shows R-S1 or identity is ambiguous, use the verified web sidebar, reusing the existing workspace tab. No tab per role.

Queue all authorized unique briefs. Poll accepted search IDs with get_people_search_result, fill each free slot immediately up to the provider-confirmed limit, and write completed results while other searches run. On throttling or a timeout, check saved results and the original search ID first. Batch independent free reads and independent Smartlead updates; reuse lead IDs and idempotency keys. Save the campaign sequence once and verify recipient-specific fields and rendered links. Keep the campaign DRAFTED. Send internal previews only when requested.

Apply the Steven template and allocation below. E1 and E2 each link to their own anonymous shortlist so follow-up names stay new. Put individual LinkedIn and GitHub URLs on the webpage. Use linked candidate names for LinkedIn, a Relevant experience column, and a separate GitHub column with one verified, normalized link or a dash. Only say “Found through GitHub.” when sourcing provenance supports it; otherwise use “GitHub profile on the shortlist.” when a verified profile exists. Keep the approved demo link, linked Constants signature, plain-text address and opt-out. Check counts, E1/E2 overlap, links, eligibility and actual charges before reporting.

## Daily recruiter outreach (current)

Start with `$outbound-run` and a daily recruiter target (default 100). Resume the existing online batch and inactive Smartlead campaign if present. Apply this section ahead of older daily recruiter routines. Keep other outreach workflows and templates available.

1. Find English LinkedIn hiring posts personally published by recruiters, starting with yesterday UTC, then the preceding six days, newest first. Prioritize technical roles, then legal and finance. Finish post discovery even after reaching quota and save overflow. Dedupe by LinkedIn identity, email and name/company against prior sheets and suppressions. Enrich individual work emails as needed. An email need not appear in the post. Domain differences alone do not disqualify a verified address. Fill a shortfall from agencies with official job listings, then verified technical recruiting contacts by title and company. Retain title/company inventory in Constants. Report the four counts before writing. Honor an existing approved batch and any posts-only instruction.
2. For each personal hiring post, use the original post URL and the relevant opening. Verify victoria@constants.io / Constants Outbound on the same route before use. Reuse results for an identical brief. If the connector cannot establish workspace identity, use the verified sidebar. Use the user's current credit authorization. Record per-search returned count, charge shown, balance before and after, and any unexplained difference. Separate recruiter discovery, work email enrichment and candidate search charges. Do not treat projections as spend. Avoid duplicate searches or candidate contact lookups.
3. Use the broad prompt: “Read [original hiring post] and find up to 12 people who could be a good fit for the [role] in [location if stated]. Search broadly across job titles, industries, and backgrounds. Consider what people have built or worked on, including GitHub projects where relevant. For each person, share a profile link and one concrete reason they could fit the role.” Use GitHub especially for LLM and post-training work. If short, expand to equivalent titles, transferable experience and nearby locations. Verify each person's own work and direct profile before including them. Do not infer availability.
4. Allocate distinct verified profiles per recipient. With zero, use the approved cold introduction. With one, put it in E1. With two, put one in each of E1 and E2. With three or more, reserve two for E2 and use up to ten others for E1. Keep research in Constants and the existing Smartlead lead fields. Preserve assignments on retries.
5. E1 uses the Steven original in write-outreach/references/templates.md. Fill its slots, including the actual subject count, two-column Candidate / Relevant experience table, and a role-specific public shortlist with linked names. Verify anonymous access. Do not add a search-method paragraph. Use the approved demo, signature and opt-out. E2 uses “New candidates for your [role] search” when it introduces distinct new names, with one concrete reason per person. Without new people, ask which requirement has been hardest to find and offer to run that search. E3 uses the approved goodbye below. Keep E2 at +3 business days and E3 at +7 business days after E2; verify campaign scheduling before launch.
6. Prepare all three steps via Smartlead MCP in a draft campaign. Check suppression, stop conditions, actual recipient-specific rendered HTML, links, subject counts, and E1/E2 overlap. Import the batch once and reuse lead IDs. Keep sends, launches and schedules separate from drafting. When requested, send internal previews only to victoria@constants.io. Log actual statuses, credits and outstanding checks. Do not download lead files.

### Resume candidate research and draft as results arrive

Use normal mode. Queue the entire authorized batch of distinct original-post briefs after reconciling receipts and in-flight search IDs. Keep the full queue in execution state backed by Constants receipts and Smartlead lead fields and fill execution slots up to the verified provider limit (Constants Outbound reported two concurrent calls on Dec 30). A submitted prompt or Stop response button is not proof the provider accepted the search. Check the final receipt, running ID or explicit throttle status before retrying. If the provider throttles submissions, keep pending briefs queued and honor its retry interval. Poll accepted searches by ID and draft each completed brief immediately, in completion order. Apply this workflow locally and in the cloud; only the designated writer may submit or update drafts. Check the online receipts and any outstanding search IDs before submitting. When either finishes, record its result and actual charge, and write the completed brief into its existing Smartlead draft lead immediately. A timeout leaves the search status unknown. Poll the same search ID or inspect its saved list before any retry. Never combine several openings into one search.

Verify Constants Outbound on the access route used. OAuth login confirms the account connection only. Compare a distinctive list ID with the authenticated dashboard using free get_lists. If MCP identity is ambiguous, verify the account and workspace in the web sidebar. At handoff, transfer the original post, search ID or list URL, candidate assignments, charges and Smartlead write status. Use one writer per campaign.

Report returned profiles, verified unique candidates, E1 and E2 counts, observed charges and saved draft status separately per brief. Count a successful lead-field update separately from a verified rendered email. Test the Steven table as campaign HTML with plain-text merge fields; check the anonymous shortlist and links. Keep the campaign in draft.

**Goodbye email**

Subject: Should I stop emailing?

Hi {{first_name}},

I've reached out a few times about this search and haven't heard back. I'm going to assume this isn't the right fit for you right now and will close out this conversation on my end.

If anything changes or you'd like to revisit this down the road, feel free to reach out. I'm happy to pick up where we left off.

Wishing you and the team well,  
Artur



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
