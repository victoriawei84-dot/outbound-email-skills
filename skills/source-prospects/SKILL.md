---
name: source-prospects
description: Build the email list with Constants. Recruiters who posted a hiring post in the last 30 days first, then Princeton alumni (with or without a post; either is enough), then everyone else in the ICP, check who in that audience recently posted a role, is hiring, or complained about sourcing or finding customers, get their work emails, and write the rows to the email tracker (Google Sheet). Also logs search quality. Use for "find people to email", "build a batch", "source Princeton alumni", when the queue is thin, or when someone asks where the list comes from.
---

# Source prospects (Constants → email tracker)

For daily recruiter batches, apply the current daily recruiter workflow in the installed outbound-run skill before historical guidance below.


For the daily Smartlead run, use existing tracker tabs only for deduplication and suppression. Keep eligible overflow in Constants and pass the selected recruiters directly to Smartlead. The direct-to-Smartlead instructions in outbound-run take precedence over tracker-writing instructions below.

For hiring-post and agency-listing outreach, select only confirmed full-time, non-internship openings. Verify employment type from the original post or official listing. Exclude internships (including full-time internships), part-time, freelance, and contract-only openings. Keep unconfirmed employment type out of the eligible queue. On mixed-role posts use only a qualifying opening. Apply this filter to carryover as well as new discovery.

For future daily recruiter batches, prioritize verified recruiter work locations in North America, then the United Arab Emirates (UAE) and Europe, then South America. Exclude recruiters whose verified work location is India or China from all new batches, including carryover and shortfall backfills. Use documented work location; do not infer nationality or ethnicity from names or profiles. Apply this to recruiter location, independent of the opening or candidate location. Skip ambiguous geography during prioritization and keep already authorized campaigns intact.

Daily research target: discover at least 100 distinct eligible recruiters with their own verified English-language full-time hiring post. Count a person once across posts and prior allocations. Finish the preceding US Eastern posting date even above 100. If short, backfill newest first from the preceding six dates; report target-date and backfill counts separately. Website-only leads do not count toward the poster target. Report any remaining shortfall and distinguish discovered, work-email verified and eligible to send.

Prioritize technical openings within each posting date. If technical posters fall short, include legal, finance and other eligible full-time hiring-post authors for that date before moving to older dates. Use role-specific search evidence; do not require GitHub for nontechnical roles.

## High-volume recruiter discovery

For a request to find as many recruiters as possible, use only Constants People Search. This mode takes precedence over yesterday-only sourcing, inventory shortfalls and audience rotation. In the verified Outbound workspace search: “Find as many agency recruiters or independent headhunters as possible who personally posted an English-language job opening on LinkedIn in the last 30 days. Return the original posts, newest first.”

Keep geography, company size, industry and email availability out of the initial query. Review saved results and possible matches. Page through results and split saturated date windows to cover the month under existing credit limits. Record completed windows and cursors. A full sending queue does not stop discovery.

Use a second, independent Constants query: “Find recruiters working at technical recruiting agencies or headhunting firms that currently list client openings on their own websites. Return the recruiter profile, agency, example role and official job URL.” This cohort does not require a personal LinkedIn post. Validate the current employer and the agency job, and mark role ownership only when evidenced. Apply the same person-level dedupe across both cohorts. Email is optional for both: after dedupe, enrich missing work emails in Constants within the approved caps. Record email provenance (post, professional profile or enrichment) and distinguish found from deliverability-verified.

After retrieval, verify authorship and extract role, date, original post link and any direct email actually written in the post. Rank technical openings first, then legal and finance; keep other relevant openings. Keep verified posters without an email in research inventory. Never guess an address. Deduplicate against the email tracker, social history, backlog and suppression records; keep the newest qualifying post per person. Report distinct new posters and the subset with direct emails separately. Keep existing sending eligibility rules. When local downloads are prohibited, use the online results and tracker without exporting files.

## Six-week boutique agency pilot

Search prompt: Find boutique recruiting agencies and independent headhunters in North America that place AI or software engineers. Identify one founder, owner, or hands-on recruiting lead per firm and link the public evidence of their recruiting focus.

Build the target pool from agency sites, recruiter profiles and hiring posts. Prefer teams of 2–15 and recent hiring signals; exact headcount, a dated post, seniority, a rare technical requirement and multiple mandates are optional ranking signals. Use yesterday-first ordering for the recent-post pass and also include relevant agencies without a recent post. Apply the same criteria to inventory and deduplicate across firms, people, trackers and mailboxes. With a verified vacancy, build a role-specific sample. Otherwise personalize from verified agency focus and ask which search they would like to test.

Week one: separate eligible reactivations from the cumulative goal of 30 new qualified firms. Test five distinct real briefs internally. For each, aim for three sample candidates, one source-backed fit sentence and an explicit remaining hard condition to confirm per person. Record match quality, duplicates, elapsed time and credits. Do not promise two more profiles unless already verified. Track which candidates recruiters would contact and whether the agency returns with a second real brief. Price and delivery terms remain hypotheses, not standing offers.

## Yesterday-first outreach sequence

From December 28, 2026, within each date and geography tier, prioritize authors who explicitly say a role is still open, invite candidate referrals for it, or have posted the same vacancy again. Record the dated post and the words supporting the signal; for a repeat, verify both dated posts refer to the same opening. A generic hiring announcement alone does not establish ongoing need.

Within each posting-date cohort, search and queue North America–based recipients first, then cover the remaining eligible posters. Use the recipient’s verified work location; a vacancy or client location alone is insufficient. Apply the same preference to inventory backfill. This geographic priority supersedes older US-only wording below.

On each requested recruiter outreach run, search the full previous UTC calendar day for recruiters and headhunters who personally published a relevant English LinkedIn hiring post. Prioritize agencies and independent recruiters and exclude very large employers. This pass takes precedence over inventory-first and gap-only sourcing below. Page through the available results even when inventory or the batch target is already full. Verify the author, opening and post date, keep the original URL, and deduplicate against both trackers before enriching work emails. If a credit limit or provider limit interrupts the search, record the cursor and mark coverage incomplete.

Assign every discovered eligible poster to the first-touch queue once. For approved sending, use yesterday’s queue first. Only if it falls short, fill the remaining slots from eligible unsent tracker contacts or earlier posting dates, newest first. Carry overflow ahead of older inventory. Record sent, queued, missing-email and excluded outcomes so every discovered poster is accounted for. Reconcile actual sends before marking Sent. Existing suppression, approval and mailbox limits apply. Run this sequence for daily draft preparation and on request.


## Current operating rule

Choose the specific buyer and signal query from references/audiences.md for both Recruiter and BD runs. Cover direct-hiring founders, owner-operators and HR generalists on the hiring side, and hands-on sales, growth, partnerships and agency client development on the BD side. Select queries to fill the measured shortfall.

In the Recruiters audience run the in-house searches in references/audiences.md as well as the agency searches. Include employer-side TA partners and internal sourcers with verified hiring or sourcing signals; keep the existing company-size and geography filters.

When inventory is short, search LinkedIn within the approved US cohorts. Combine buyer type, one signal below, and a rolling date window. For example: independent staffing owners posting in the past month about Recruiter seat renewals; agency recruiters reposting a named vacancy; technical recruiters discussing a client brief that returned irrelevant applicants. Verify each original post and date. For a repeated vacancy verify both dated posts or the author's explicit duration. A pain post alone does not count as a recent hiring post.

Record the primary observed signal in the contact's signal field, with the evidence, date and URL. Distinguish a new niche assignment, a repeated vacancy, a detailed client brief, irrelevant applicant volume, unanswered outreach, a seat renewal or support issue, search filters missing requirements, and recycled candidate lists. Funding, layoffs, seasonality and creator follows are discovery clues: verify the person's own hiring or sourcing activity before using them in copy. If only alumni status is verified, use that alone.

Apply outbound-run’s inventory check before spending credits. Following Recruiter ICP (Nov–Dec 2026), start with US independent headhunters and agency recruiters with a recent hard-to-fill role. Next consider owners repeatedly posting the same opening, then in-house sourcers. Keep the verified Princeton cohort. Use the current year and dated personal posts; search for a named niche role, unanswered InMails, irrelevant applicants, or a reposted vacancy. Exclude job seekers and career advice. Treat follower networks as discovery leads only. Record the actual signal, author, source URL, date and verification result.


First source US independent recruiters and headhunters, or recruiters at agencies (small agencies preferred; mid-size agencies like JetBridge are fine; no recruiters at large corporations like Apple), who personally posted a hiring opportunity within the past 30 days. Exclude large-company-backed recruiters from this cohort. Record the post URL, date, and evidence of independence or agency size and ownership. Then source verified Princeton alumni in the existing recruiter and BD audiences, including those without recent posts. Deduplicate overlapping contacts. Use the exact Audience value `Recent agency hiring` for verified first-cohort rows.


## Constants credit limit

Enforce constants.round_credit_budget (1,000 credits) per round across all paid operations, including search, pagination, contact lookup, enrichment and retries. The daily limit (150) and per-search limit (20) also apply. Before each paid call, reconcile the round ID and today's spending across rounds in Email round record. Include outstanding reservations. Reserve the call's maximum charge before execution and run one paid call at a time. Clamp the provider limit or reduce the batch to fit both remaining budgets. If the maximum cost cannot be bounded or prior spend is unknown, pause before calling. Replace reservations with confirmed charges; keep unresolved charges reserved. Resume under the same round ID across days and retries. Stop paid work at the round cap or once the list shortfall is filled; never start another round to bypass the cap. Report actual credits and the stopping reason.

## Constants workspace

Use only the Constants Outbound workspace under victoria@constants.io for Constants outreach. Before the first operation in each session and after any account, workspace, or connection change, verify the active workspace on the same access route. In the sidebar, check the account and selected workspace name. For MCP, use a read-only workspace identity check or compare distinctive saved lists with the verified dashboard (previously Princeton headhunters and Outbound). If the connector shows only R-S1 or its workspace is ambiguous, use the verified sidebar instead. If neither route can be verified, pause Constants operations. Credit balances and list counts change and are not identifiers.


Use the sourcing order above for each new batch.

Constants is the only sourcing tool (MCP server `constants-people-search`). Searches cover **LinkedIn only**.

## Setup (once)
```bash
claude mcp add --scope user --transport http constants-people-search https://www.constants.io/people-search/mcp
claude mcp login constants-people-search
```
Tools used: `search_people`, `get_people_search_result`, `find_contact` (10 LinkedIn URLs per call), `enrich_person` (T1 only, see step 4), `save_people` / `create_list` (free). Credits are the user's: stay under `constants.daily_credit_budget`. If a call says out of credits, stop and tell the user.

## The run
1. **Resume the rotation.** Read the Email round record before searching. Each numbered audience section in references/audiences.md is one queue; every identified list or signal prompt is one slot, including the in-house and additional buyer tables. In each coverage cycle visit the five audiences in config order, taking one untried prompt in document order from each nonempty queue per pass. Resume after the last completed audience even if a new day or run begins. Skip queues that have used all their prompts this cycle. Start another cycle only once every current prompt has a completed search, including successful searches with zero results. Newly added IDs join the current cycle. Where no prompt history exists, start cycle 1; do not infer prior coverage from contact counts.
2. **Run one slot at a time.** Stop when usable inventory fills the shortfall or credits run out. Never restart at the first audience just because a run stopped. Compare normalized query, filters, exact dates and page against earlier searches. On a later turn use an unvisited provider page, a new date interval or a single documented filter change. Log the exact dates for rolling windows. Store the run ID, cycle, prompt ID, actual query, filters, date window, search ID/page, status and next position in Email round record Notes, one entry per attempt on the existing run row. Reserve before calling Constants. On interruption reconcile the saved search/results before retrying; a failed call stays pending while other prompts proceed.
3. **Reconcile and checkpoint.** Normalize and dedupe all results within the page, across this run and against prior email contacts, historical LinkedIn/X contacts, CRM, users and suppression lists before paid enrichment. Use dedupe-enrich identity keys. Recheck after email lookup and immediately before writing; update the existing email row with any new verified signal and prompt ID, keeping its ID and outreach state. Review conflicting identities before merging. Never create a prospect row from a suppression or prior outreach match alone. Save the number returned, duplicates, excluded and net new for each prompt; mark complete only after row writes and counts reconcile. A retried run reuses its checkpoint. Report completed/total prompts, pending IDs and next prompt separately from unique contacts found.
4. **No post check for Princeton alumni.** Princeton alone makes someone T1; don't spend credits looking for a post. Posted OR Princeton qualifies, never both required.
5. **Keep only real fits.** Drop job seekers, students, vendors selling to the same buyers, competitor employees, companies over 1,000 people or in-house recruiters at large corporations (mid-size agencies like JetBridge are fine), and anyone who would build it themselves (engineers writing their own scrapers or agents). **Princeton is only claimed when the profile's education says Princeton University** (undergrad or grad both count); write the degree and class year if they're there. Skip a listed degree Princeton doesn't offer (for example an MBA): it can't be verified.
6. **Dedupe** (`dedupe-enrich`) against the email tracker, Artur's LinkedIn/X tracker, the CRM sheet, Constants users and do-not-contact, before spending on emails.
7. **Emails.** `find_contact` for the kept LinkedIn URLs, 10 per call. Work emails only. Repeats within 7 days are free; it only charges when it finds something.
8. **Write rows** to the tracker's Email contact list tab (`tracker-sync`): a new ID (`e1`, `e2`, … continuing from the highest), Added, Audience, Persona, Princeton, name, title, company, size, LinkedIn, Email, Location, Timezone, Signal, Signal link, Signal date, Status `Sourced`. Save the people to the Constants list `Email · {audience}` (free) so the team can see them in Constants too.
9. **Log search quality**: record query details in the current Email round record row (results, how many were relevant, with email, credits, issues, best and worst example).

## Report back
```
audience            | searched | kept | signal | with email | credits
Princeton recruiters|    40    |  31  |   6    |    24      |   61
total credits today / budget · credits left in the workspace
```
Flag: an audience with under 50% relevant results (retune the query), credits running out before the month ends, and anything Constants got wrong (`constants gap: …` in Notes). That's product feedback.

## Don't
- Don't search or message on LinkedIn by hand or through a browser; Constants only.
- Don't pull personal data we don't need (home address, personal phone, family). Work contacts only.
- Don't claim someone went to Princeton, posted a role or is hiring unless the row shows it with a link.
- Don't run a person's own search before emailing them (credits). A small sample search can be run for the approved E2 follow-up after no reply, within the existing credit limits.
