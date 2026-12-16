---
name: source-prospects
description: Build the email list with Constants. Recruiters who posted a hiring post in the last 30 days first, then Princeton alumni (with or without a post; either is enough), then everyone else in the ICP, check who in that audience recently posted a role, is hiring, or complained about sourcing or finding customers, get their work emails, and write the rows to the email tracker (Google Sheet). Also logs search quality. Use for "find people to email", "build a batch", "source Princeton alumni", when the queue is thin, or when someone asks where the list comes from.
---

# Source prospects (Constants → email tracker)

## Current operating rule

Choose the specific buyer and signal query from references/audiences.md for both Recruiter and BD runs. Cover direct-hiring founders, owner-operators and HR generalists on the hiring side, and hands-on sales, growth, partnerships and agency client development on the BD side. Select queries to fill the measured shortfall.

In the Recruiters audience run the in-house searches in references/audiences.md as well as the agency searches. Include employer-side TA partners and internal sourcers with verified hiring or sourcing signals; keep the existing company-size and geography filters.

When inventory is short, search LinkedIn within the approved US cohorts. Combine buyer type, one signal below, and a rolling date window. For example: independent staffing owners posting in the past month about Recruiter seat renewals; agency recruiters reposting a named vacancy; technical recruiters discussing a client brief that returned irrelevant applicants. Verify each original post and date. For a repeated vacancy verify both dated posts or the author's explicit duration. A pain post alone does not count as a recent hiring post.

Record the primary observed signal in the contact's signal field, with the evidence, date and URL. Distinguish a new niche assignment, a repeated vacancy, a detailed client brief, irrelevant applicant volume, unanswered outreach, a seat renewal or support issue, search filters missing requirements, and recycled candidate lists. Funding, layoffs, seasonality and creator follows are discovery clues: verify the person's own hiring or sourcing activity before using them in copy. If only alumni status is verified, use that alone.

Apply outbound-run’s inventory check before spending credits. Following Recruiter ICP (Nov–Dec 2026), start with US independent headhunters and agency recruiters with a recent hard-to-fill role. Next consider owners repeatedly posting the same opening, then in-house sourcers. Keep the verified Princeton cohort. Use the current year and dated personal posts; search for a named niche role, unanswered InMails, irrelevant applicants, or a reposted vacancy. Exclude job seekers and career advice. Treat follower networks as discovery leads only. Record the actual signal, author, source URL, date and verification result.


First source US independent recruiters and headhunters, or recruiters at agencies (small agencies preferred; mid-size agencies like JetBridge are fine; no recruiters at large corporations like Apple), who personally posted a hiring opportunity within the past 30 days. Exclude large-company-backed recruiters from this cohort. Record the post URL, date, and evidence of independence or agency size and ownership. Then source verified Princeton alumni in the existing recruiter and BD audiences, including those without recent posts. Deduplicate overlapping contacts. Use the exact Audience value `Recent agency hiring` for verified first-cohort rows.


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
1. **Pick the audience** in the order in `config audiences.order` (`references/audiences.md`): recent agency hiring first, then Princeton recruiters, Princeton BD, recruiters and BD. Move to the next audience only when the current one stops bringing new people.
2. **List search.** Run the audience's list query (`max_results: 20`, `max_credits: 20`). Page through with new searches, changing one thing (city, title, company size), not the same query again.
3. **Signal search on the same audience.** Run the audience's signal queries (posted a role, hiring, sourcing or prospecting pain, competitor complaint). A person who shows up here gets the signal on their row: what they posted (at most 2 sentences, paraphrased in the email later), the link and the date. Someone who only shows up here (not in the list search) is still added if they fit.
4. **No post check for Princeton alumni.** Princeton alone makes someone T1; don't spend credits looking for a post. Posted OR Princeton qualifies, never both required.
5. **Keep only real fits.** Drop job seekers, students, vendors selling to the same buyers, competitor employees, companies over 1,000 people or in-house recruiters at large corporations (mid-size agencies like JetBridge are fine), and anyone who would build it themselves (engineers writing their own scrapers or agents). **Princeton is only claimed when the profile's education says Princeton University** (undergrad or grad both count); write the degree and class year if they're there. Skip a listed degree Princeton doesn't offer (for example an MBA): it can't be verified.
6. **Dedupe** (`dedupe-enrich`) against the email tracker, Artur's LinkedIn/X tracker, the CRM sheet, Constants users and do-not-contact, before spending on emails.
7. **Emails.** `find_contact` for the kept LinkedIn URLs, 10 per call. Work emails only. Repeats within 7 days are free; it only charges when it finds something.
8. **Write rows** to the tracker's Contacts tab (`tracker-sync`): a new ID (`e1`, `e2`, … continuing from the highest), Added, Audience, Persona, Princeton, name, title, company, size, LinkedIn, Email, Location, Timezone, Signal, Signal link, Signal date, Status `Sourced`. Save the people to the Constants list `Email · {audience}` (free) so the team can see them in Constants too.
9. **Log search quality**: record query details in the current Runs row (results, how many were relevant, with email, credits, issues, best and worst example).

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
- Don't run a person's own search before emailing them (credits). The live search happens on the call, or as a sample after they ask.
