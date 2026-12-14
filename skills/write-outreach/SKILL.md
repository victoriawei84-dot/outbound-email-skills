---
name: write-outreach
description: When the user wants to write cold emails that book demos with the Constants CPO, pick the right template for each person's signal (new role, funding, hiring, post, competitor, asked for a tool, or list only), write the follow-ups, see which template or source books more demos, or prepare the Tier 1 queue for the user to review. Also use for "write a cold email", "new template", "which template is working", "make this sound more human". LinkedIn notes and DMs are written in the separate LinkedIn repo (linkedin-messages). Rows arrive tiered from segment-and-prioritize; anything sent must pass sending-guardrails; results are read in weekly-review.
---

# Write outreach

Read first, every time:
- `config/outbound.config.yaml`: product facts, proof points, sender. **Use no claim that isn't in it.** If a `TODO` there blocks a claim, write around it, leave that line out, or ask.
- The row's Tier, Batch and Template, set by `segment-and-prioritize`. This skill writes that template for that person. It doesn't re-decide it.

## The goal
**Book as many demos on the CPO's calendar as possible.** Every email ends in a step toward that demo. A trial signup is nice; a demo is the target.

**Every email is sent from the CPO's own account, so it's written in the first person:** "Happy to show you how it works", never the CPO in the third person. What the demo is (say it this way): **20 minutes where I show them how Constants works and we run a search live together** ("We can run a search live together and find some hidden gems.").

**Live search yes, promised results no.** Every E1 carries the demo line "We can run a search live together and find some hidden gems." It says what we'll do together, not what they'll get. Still banned: anything that promises a result for their specific role or list ("I'll find your next {{open_role}}", "I'll build your list", "you keep the shortlist", any result count). We haven't searched anything for them, and a result we promise but can't deliver does more harm than no promise.

## Principles
1. **Write to one person about one problem they have now.** The signal that put them on the list is the reason to write; use it.
2. **Make the email about their work, not our product.** Open on them or their job; the ask is about their time and their way of working, never a promised result.
3. **Every claim is true and in config.** No invented numbers or customers. No search is run per person before sending, so email 1 never quotes a result count.
4. **Short, plain, human.** Two short paragraphs, 50–80 words, one ask plus the booking link (every email), a short lowercase subject, often a question (`copy-rules.md`). Details in `references/copy-rules.md`.
5. **Count demos booked, not replies.** A template that gets more "no thanks" isn't working. See `references/results.md`.
6. **One template per signal, no versions.** The signal decides the template (`references/templates.md`). Change a template only when the numbers say so (`results.md`).

## Which template
| What we know | Template |
|---|---|
| Asked which tool to use (T1) | **Ask**: answer first, then the demo |
| Posted about the pain | **Post** |
| Complained about or compared a competitor | **Competitor** |
| New role or promotion | **New role** |
| Company just raised | **Funding** |
| Company hiring, growing, or entering a new market | **Hiring** |
| Nothing researched (lead-gen list, lookalike) | **List only** |
| Senior or saturated buyer (founder, head, VP) | **Question** (no pitch, one question) or **Short** (three sentences) |
| A real customer result exists in config | **Case study** |
| T1 that fits none of these | **Custom (T1)** |

Full templates, the order to use when two apply, and the shared follow-ups: `references/templates.md`. Unsure who owns it: use the routing question ("who handles sourcing there?") in E2 or the breakup.

**Every email carries the booking link, E1 included**, at the end of the last paragraph ("Grab any time here: {{booking_link}}"), tagged with batch + template. It's the only link in the email. Every reply to a positive gets it too, with two real times.

## Tier 1: Claude drafts, you edit and send
T1 people showed real buying intent, so they get a message that reads as personally written. Claude does the research and the first draft; you make it yours. For each T1 row in the Notion **T1 review queue** view, put a brief **and a full draft** in the row's page body:
1. **Signal:** what they said or did, a link, and the date. Quote it exactly, at most 2 sentences.
2. **Research card** (about 5 minutes, [social-research.md](references/social-research.md)): look through their public LinkedIn, X, own writing, talks and company news for 2–3 facts, each with a link and date, at least one about work and optionally one personal interest, only if they share it on their own LinkedIn (never from X, Instagram or elsewhere). Pick the hook to use and keep the other for E2. If nothing usable turns up, write "signal only".
3. **Read:** in one line, what problem the signal points to, and how sure we are.
4. **Two opening-line options**, one built on the signal and one on the research hook, each passing the swap test. Nothing is searched in Constants before sending, and no result is promised for their role.
5. **Template** from the table above (for Ask, the "one more option to compare" line), plus whether they also go to LinkedIn (handled in the LinkedIn repo).
6. **Watch-outs**, per `references/personalization.md`.
7. **The draft:** a complete E1 (up to 100 words) built on the best opening line, Mark anything you're unsure of with `[check]`.

Then set Status to `Draft ready`. You edit the draft (add something only you'd know, fix tone), send it yourself, and set Status to `In sequence`. Follow-ups for T1 are drafted the same way, never sent automatically.

**When they asked for a tool or stack recommendation** (template Ask): answer the question first. Name 2–3 honest options for their situation, Constants among them, and say what each is good at. Reply in the thread or comment if the question was public, then follow up by DM or email offering 20 minutes to show how Constants works, so they have one more option to compare. Pitching hard at someone who asked for advice reads as spam; being the most useful answer wins.

## Tier 2 and Tier 3: Claude personalizes every email, you approve the batch launch
Every email reads like a person wrote it. What the first line comes from depends on what we already know (`references/templates.md`):
- **T2** (has a signal): **their signal**: the open role, the post they engaged with, the new job.
- **T3 with a company fact already on the row** (from the lead tool or the source search): **their company and role**.
- **T3 from a lead-gen list, nothing researched** (the default for bulk lists): a **list-only line** about their job, true for anyone in it. Don't look up open roles, posts or news for these rows, and never state a fact about them or their company we haven't checked.

Steps, per batch (`references/results.md`: one source × one persona, ~80 people, named `{R|B}-{nn} {signal}`):
1. **Facts first:** for each person, write down the fact and its source (T2: the signal; T3: the company fact if the row has one, otherwise "list only"). Never invent one.
2. **Fill the row's template** from `references/templates.md`: the first line (under 25 words, about them or their job, tied to the problem), the intro, the demo line, the ask and the booking line. Adjust the wording to fit the person; keep the shape.
3. **Make it sound human:** run a humanize pass (`humanize-writing` or `humanizer`) on every email, then re-check that no claim was added. Read the batch in groups of 20 that share a template: identical sentence shapes across the batch are a tell, so vary them.
4. Fill every variable; use fallbacks. A row with no signal and no company fact gets a list-only line, rotated from `templates.md` so the batch isn't identical. If the row doesn't fit the ICP well either (score under 10, no buyer title), mark it `Disqualified` with reason "low fit" instead.
5. Score with the QA checklist in `copy-rules.md`. **Under 85 → rewrite once; still under 85 → drop the row from this batch** and note why.
6. Put the E1 in the row's page body and set Status to `Draft ready`. E2 and E3 are shared; tag the booking link with batch + template.
7. **Launch review:** give the human one summary per batch: batch name, tier, row count, count per template, 10 sample emails picked at random (5 T2 + 5 T3 if both are in the batch), and every row rewritten or skipped. They take a final look (any row in the **Ready to approve** view) and approve the launch once. Then all rows move to `Approved` and load into the sending tool with the personalized E1 per person. Open + click tracking on.

## Reading results
- Read **by template and by source, added up across batches**. One 80-person batch is too small to judge a template.
- Wait for step 2, count demos booked (positives while demos are few), and apply keep / extend / kill / rewrite from `references/results.md`. Don't touch a template on fewer than ~3 positives.

## Building a new template
1. Start from a *situation* we can detect (a signal), not a feature.
2. Use the same shape as the others (`templates.md`): signal line + pain + intro + demo line, then one short ask + booking link.
3. Run the five tests from `copy-rules.md` and the QA score.
4. Humanize pass (`humanize-writing` or `humanizer`), then re-check that no claims were added.
5. Add it to `references/templates.md` and as a `Template` option on the Notion Email table, after the user approves it.

## Sequence: 3 emails (the follow-ups are shared by every template)
| Step | When | Thread | Job | Length |
|---|---|---|---|---|
| E1 | day 0 | new | the person's template + booking link | 50–80 words (T1 up to 100) |
| E2 | +3 business days | same thread | one new reason + the demo + booking link | 30–60 words |
| E3 breakup | +7 business days after E2 (about 2 weeks in) | new thread, short subject | says it's the last note; yes / not now / someone else; booking link | 2–3 sentences |

- **Already contacted on LinkedIn** (an InMail or DMs with no reply, see the LinkedIn repo): **2 emails only**, E1 making a different point from the LinkedIn message, then the E3 breakup 7 business days later. Never "I messaged you on LinkedIn".
- **Any reply on any channel stops everything.** Out of office pauses it until they're back. "Not now" gets a check-back date; "no" means no further contact.
- Every follow-up brings something new and stands alone; never "just bumping this".

## References
| File | Use it for |
|---|---|
| [copy-rules.md](references/copy-rules.md) | Structure, length, voice, CTAs, subjects, banned words, the five tests, QA rubric |
| [templates.md](references/templates.md) | Which template for which signal, the templates, follow-ups |
| [results.md](references/results.md) | What a batch is, what we count, open/click tracking, keep / extend / kill / rewrite |
| [personalization.md](references/personalization.md) | Personalization levels, AI first-line rules, signal → line patterns |
| [social-research.md](references/social-research.md) | T1 research: where to look on their social profiles, what makes a good hook, what never to use, the research card |

## Output
- Drafts on the Notion row (page body) with Batch and Template set. Templates live in `references/templates.md` in this repo, not in Notion.
- Report drafts written per tier and template, rows skipped for missing data, and QA failures.

## Related skills
`segment-and-prioritize` (tiers, batches and templates) · `sending-guardrails` (limits, content rules) · `reply-handling` (booking the demo) · `weekly-review` (readouts) · `tracker-sync` (status)
