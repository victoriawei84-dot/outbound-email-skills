---
name: source-prospects
description: Run the daily Constants signal searches for recruiters and BD (tool askers, competitor complaints, sourcing or list-building pain, hiring, new in role, funding), keep only new people with real evidence, get their work emails, and write them to Notion. Also reports how each signal is performing. Use for the daily sourcing run, when the pipeline is thin, when a signal needs tuning, or when someone asks where new prospects come from.
---

# Source prospects (daily Constants run)

Constants is the only sourcing tool. Its MCP server (`constants-people-search`) finds people from a plain-English description, including people **by what they posted** on LinkedIn, Reddit or X, and returns the post as evidence. So sourcing is not "where do we pull lists from"; it's **run the signal searches every day and watch what they bring**.

## Setup (once)
```bash
claude mcp add --scope user --transport http constants-people-search https://www.constants.io/people-search/mcp
claude mcp login constants-people-search
```
The login opens the browser to sign in to Constants; searches spend that workspace's credits. Run `/mcp` to confirm it's connected (start a new session if the tools don't show). The repo's `.mcp.json` declares the same server, so installing the plugin brings it too.

Tools used: `search_people`, `find_contact`, `enrich_person` (only when a profile must be checked), `save_people` / `list_people` / `create_list` (free).

## The daily run
1. **Pick today's signals** from `references/signals.md`: every `daily` signal; on Mondays also the `weekly` ones and 4 `rotation` signals (the ones that ran longest ago, 2 per persona). Stay under `constants.daily_credit_budget` in config; if a run would go over, drop the weekly ones first, then the lowest-yield daily ones.
2. **Search.** Call `search_people` with the signal's query, `max_results` and `max_credits`. Searches take 20 s to 2 min; run them one after another.
3. **Keep only real evidence.** For post-based signals, keep a person only if their own post or reply shows the signal, inside the query's time window. Drop job seekers ("open to work"), vendors and consultants selling to the same buyers, students, and anyone working at a competitor.
4. **Skip people we already have.** Constants marks people already saved (`saved_person_id`); also check the Notion Email database by LinkedIn URL. Existing people get the new signal added to their row, not a new row.
5. **Save** the new people to the Constants list `Outbound · {signal ID}` (`save_people`, free), so the dashboard shows what each signal found.
6. **Reddit and X people:** keep them only if their public profile names a role and company; then run `search_people` for `who is {{name}} at {{company}}` to get the LinkedIn profile. No confident match → count them as "language only" (useful wording for copy), don't contact them, and never try to unmask an anonymous account.
7. **Emails:** `find_contact` for the LinkedIn URLs, 10 per call (about 15 lookups a minute). It only charges when it finds something, and repeats within 7 days are free. Work emails only.
8. **Write to Notion** (`tracker-sync`): one Email row per person, Status `Sourced`, with Source label, Signal (their exact words, at most 2 sentences), Signal link, the post date in Notes, `constants: {signal ID}` in Notes, and Email if found. Then hand the batch to `dedupe-enrich` (verify) and `segment-and-prioritize` (score and tier).

## Monitoring (end of every run)
Report one line per signal, plus totals:

```
signal | found | new | kept after evidence check | with work email | credits
R-S1   |  20   |  9  |  7                        |  5              |  18
...
total credits today / daily budget · credits left in the workspace
```
Flag:
- a signal with 0 new people for 7 runs in a row, or under 50% kept → retune it (`references/signals.md`);
- credits on track to run out before the month ends;
- anything Constants got wrong (wrong person, stale title, missing email) → `constants gap: …` in Notes. That's product feedback, and it's what prospects will hit too.

`weekly-review` later shows which signals turn into demos; signals that feed ~300 contacted people with no demo get retired.

## No per-person searches
Credits go to the daily signal searches and `find_contact`. A prospect's own search is run live in the demo, not before the email (`references/signals.md`, last section).

## Don't
- Don't pull personal data we don't need (home address, personal phone, family). `find_contact` returns work contacts only; keep it that way.
- Don't quote someone's post or review back to them in a way that reads as surveillance. The signal goes in Notion as context; the email paraphrases (`write-outreach/references/personalization.md`).
- Don't use the data for anything outside prospecting (Constants' acceptable-use terms forbid tracking or surveilling people).
