---
name: write-outreach
description: When the user wants to write cold emails that book demos with the Constants CPO, build an A/B test's three email-1 versions (V1–V3) and follow-ups, see which version books more demos, write personalized first lines from a signal or company facts, or prepare the Tier 1 queue for the user to review. Also use for "write a cold email", "new angle", "which angle is winning", "make this sound more human" or "set up an A/B test". LinkedIn notes and DMs are written in the separate LinkedIn repo (linkedin-messages). Rows arrive tiered from segment-and-prioritize; anything sent must pass sending-guardrails; results are read in weekly-review.
---

# Write outreach

Read first, every time:
- `config/outbound.config.yaml`: product facts, proof points, sender. **Use no claim that isn't in it.** If a `TODO` there blocks a claim, write around it, leave that line out, or ask.
- The row's Tier, Test, V and Angle, set by `segment-and-prioritize`. This skill writes for that combination. It doesn't re-decide it.

## The goal
**Book as many demos on the CPO's calendar as possible.** Every email ends in a step toward that demo. A trial signup is nice; a demo is the target.

**Every email is sent from the CPO's own account, so it's written in the first person:** "I can run your search live with you", never the CPO in the third person. What the demo is (say it this way): **20 minutes where I run a live Constants search with them for one of their real open roles (recruiters) or target lists (BD).** They leave with real results either way. That makes the demo worth their time, and it's why we can ask for it early.

## Principles
1. **Write to one person about one problem they have now.** The signal that put them on the list is the reason to write; use it.
2. **Make the demo about their search, not our product.** "See it on your {{open_role}} role" beats "see a demo of Constants".
3. **Every claim is true and in config.** No invented numbers or customers. No search is run per person before sending, so email 1 never quotes a result count.
4. **Short, plain, human.** 50–80 words, one ask plus the booking link (every email), lowercase 2–4 word subject. Details in `references/copy-rules.md`.
5. **Count demos booked, not replies.** A version that gets more "no thanks" isn't winning. See `references/ab-test.md`.
6. **Test big things.** At our volume only big differences show up, so test the ask (V1–V3) and the source before wording.

## Which ask goes where
| Situation | Ask | V |
|---|---|---|
| Baseline | Direct: "Worth 20 minutes? I can run your {{open_role}} search live with you." | V1 |
| Offer, one-line reply | Your role: "Send me the role that's hardest to fill right now, and I'll run it live with you." On a reply: two real times + the booking link | V2 |
| Lowest friction (Gong: best for a first cold touch) | Interest: "Would it be useful to see this on your {{open_role}} search?" On a yes: two real times + the booking link | V3 |
| Tier 1, posted the pain or asked for a tool | Human-written; answer first, then the demo | T1 manual |
| Unsure who owns it | Routing: "who handles sourcing there?" | E2 or the breakup |

**Every email carries the booking link, E1 included**, as its last line ("Or grab any time here: {{booking_link}}"), tagged with test + V. It's the only link in the email. Every reply to a positive gets it too, with two real times.

## Tier 1: Claude drafts, you edit and send
T1 people showed real buying intent, so they get a message that reads as personally written. Claude does the research and the first draft; you make it yours. For each T1 row in the Notion **T1 review queue** view, put a brief **and a full draft** in the row's page body:
1. **Signal:** what they said or did, a link, and the date. Quote it exactly, at most 2 sentences.
2. **Research card** (about 5 minutes, [social-research.md](references/social-research.md)): look through their public LinkedIn, X, own writing, talks and company news for 2–3 facts, each with a link and date, at least one about work and optionally one personal interest, only if they share it on their own LinkedIn (never from X, Instagram or elsewhere). Pick the hook to use and keep the other for E2. If nothing usable turns up, write "signal only".
3. **Read:** in one line, what problem the signal points to, and how sure we are.
4. **Two opening-line options**, one built on the signal and one on the research hook, each passing the swap test. Nothing is searched in Constants before sending; the demo is where their search runs.
5. **Suggested ask** from the table above (usually the demo framed on their own search), plus whether they also go to LinkedIn (handled in the LinkedIn repo).
6. **Watch-outs**, per `references/personalization.md`.
7. **The draft:** a complete E1 (up to 100 words) built on the best opening line, Mark anything you're unsure of with `[check]`.

Then set Status to `Draft ready`. You edit the draft (add something only you'd know, fix tone), send it yourself, and set Status to `In sequence`, V `T1 manual`. Follow-ups for T1 are drafted the same way, never sent automatically.

**When they asked for a tool or stack recommendation** (angle R0/B0): answer the question first. Name 2–3 honest options for their situation, Constants among them, and say what each is good at. Reply in the thread or comment if the question was public, then follow up by DM or email offering a 20-minute session where I run their search live with them, so they can compare for real. Pitching hard at someone who asked for advice reads as spam; being the most useful answer wins.

## Tier 2 and Tier 3: Claude personalizes every email, you approve the batch launch
Every email, in every tier, reads like a person wrote it to this one person. The difference between T2 and T3 is only **what we personalize from**, not whether we do:
- **T2** (has a signal): the first line comes from **their signal**: the open role, the post they engaged with, the new job.
- **T3** (fits, no signal): the first line comes from **their company and role**: what the company sells and who it sells to, the roles it's hiring for, their team or title. Every company has this on its website or job page, so T3 is never a blank template.

Steps, per test (`references/ab-test.md`: one source × one persona, ~80 people, named `{R|B}-{nn} {signal}`, V1–V3 split at random):
1. **Facts first:** for each person, write down the fact and its source (T2: the signal; T3: the company or role fact). Never invent one.
2. **Write the first line** (under 25 words, about them, tied to the problem) and join it to the body of the row's V (V1–V3) from `references/angles.md`. Adjust the body's wording to fit the person where it helps; keep the V's **ask** exactly as written, so the test stays fair.
3. **Make it sound human:** run a humanize pass (`humanize-writing` or `humanizer`) on every email, then re-check that no claim was added. Read the batch in groups of 20 that share a V: identical sentence shapes across the batch are a tell, so vary them.
4. Fill every variable; use fallbacks. If not even a company-level fact can be found, mark the row `Needs data` and skip it rather than send a generic email.
5. Score with the QA checklist in `copy-rules.md`. **Under 85 → rewrite once; still under 85 → drop the row from this batch** and note why.
6. Put the E1 in the row's page body and set Status to `Draft ready`. E2 and E3 are shared by all V's in the test; tag the booking link with test + V.
7. **Launch review:** give the human one summary per batch: test name, tier, row count, V split, 10 sample emails picked at random (5 T2 + 5 T3 if both are in the batch), and every row rewritten or skipped. They take a final look (any row in the **Ready to approve** view) and approve the launch once. Then all rows move to `Approved` and load into the sending tool with the personalized E1 per person. Random split, **auto-optimize off**, open + click tracking on.

## Reading results
- Compare V1–V3 **added up across all tests**. One 80-person test is too small to pick a version.
- The **angle** (how we frame the problem) mostly follows the source, so it isn't tested separately. To try two framings on one source, run `V2` against `V2b` and nothing else.
- Wait for step 2, count demos booked (positives while demos are few), and apply keep / extend / kill from `references/ab-test.md`. Don't touch copy on fewer than ~3 positives.

## Building a new angle
1. Start from a *situation* we can detect (a signal), not a feature.
2. Decide the give first, then write the line that earns it.
3. Write it as V1–V3 for its test. A rewrite of a running version is `V2b`, never a new number.
4. Run the five tests from `copy-rules.md` and the QA score.
5. Humanize pass (`humanize-writing` or `humanizer`), then re-check that no claims were added.
6. Add it to `references/angles.md` marked `(testing)`, and remove the mark after human approval.

## Sequence: 3 emails (shared across V1–V3)
| Step | When | Thread | Job | Length |
|---|---|---|---|---|
| E1 | day 0 | new | the version's ask + booking link | 50–80 words (T1 up to 100) |
| E2 | +3 business days | same thread | one new reason + the demo + booking link | 30–60 words |
| E3 breakup | +7 business days after E2 (about 2 weeks in) | new thread, short subject | says it's the last note; yes / not now / someone else; booking link | 2–3 sentences |

- **Already contacted on LinkedIn** (an InMail or DMs with no reply, see the LinkedIn repo): **2 emails only**, E1 making a different point from the LinkedIn message, then the E3 breakup 7 business days later. Never "I messaged you on LinkedIn".
- **Any reply on any channel stops everything.** Out of office pauses it until they're back. "Not now" gets a check-back date; "no" means no further contact.
- Every follow-up brings something new and stands alone; never "just bumping this".

## References
| File | Use it for |
|---|---|
| [copy-rules.md](references/copy-rules.md) | Structure, length, voice, CTAs, subjects, banned words, the five tests, QA rubric |
| [angles.md](references/angles.md) | Templates: V1–V3, angles by persona, follow-ups |
| [ab-test.md](references/ab-test.md) | What a test is, V1–V3, what we count, open/click tracking, keep / extend / kill |
| [personalization.md](references/personalization.md) | Personalization levels, AI first-line rules, signal → line patterns |
| [social-research.md](references/social-research.md) | T1 research: where to look on their social profiles, what makes a good hook, what never to use, the research card |

## Output
- Drafts on the Notion row (page body) with Test, V and Angle set. Templates live in `references/angles.md` in this repo, not in Notion.
- Report drafts written per tier and V, rows skipped for missing data, and QA failures.

## Related skills
`segment-and-prioritize` (tiers and tests) · `sending-guardrails` (limits, content rules) · `reply-handling` (booking the demo) · `weekly-review` (readouts) · `tracker-sync` (status)
