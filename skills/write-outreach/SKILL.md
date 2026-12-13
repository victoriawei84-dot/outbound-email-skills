---
name: write-outreach
description: When the user wants to write cold emails or LinkedIn messages that book demos with the Constants CPO, build an A/B test's four email-1 versions (V1–V4) and follow-ups, see which version books more demos, write first lines from a signal, or prepare the Tier 1 manual queue. Also use for "write a cold email", "new angle", "which angle is winning", "rewrite this template" or "set up an A/B test". Rows arrive tiered from segment-and-prioritize; anything sent must pass sending-guardrails; results are read in weekly-review.
---

# Write outreach

Read first, every time:
- `config/outbound.config.yaml`: product facts, proof points, sender. **Use no claim that isn't in it.** If a `TODO` there blocks a claim, write around it, leave that line out, or ask.
- The row's Tier, Test, V and Angle, set by `segment-and-prioritize`. This skill writes for that combination. It doesn't re-decide it.

## The goal
**Book as many demos on our CPO's calendar as possible.** Every email ends in a step toward that demo. A trial signup is nice; a demo is the target.

What the demo is (say it this way): **20 minutes where our CPO runs a live Constants search for one of their real open roles (recruiters) or target lists (BD).** They leave with real results either way. That makes the demo worth their time, and it's why we can ask for it early.

## Principles
1. **Write to one person about one problem they have now.** The signal that put them on the list is the reason to write; use it.
2. **Make the demo about their search, not our product.** "See it on your {{open_role}} role" beats "see a demo of Constants".
3. **Every claim is true and in config.** No invented numbers, customers or `{{n}}`.
4. **Short, plain, human.** 50–80 words, no links in E1, one ask, lowercase 2–4 word subject. Details in `references/copy-rules.md`.
5. **Count demos booked, not replies.** A version that gets more "no thanks" isn't winning. See `references/ab-test.md`.
6. **Test big things.** At our volume only big differences show up, so test the ask (V1–V4) and the source before wording.

## Which ask goes where
| Situation | Ask | V |
|---|---|---|
| Baseline | Direct: "Worth 20 minutes with our CPO to see it on your {{open_role}} search?" | V1 |
| Has a signal we can search | Sample first: "Want me to send it?", then the demo invite with the list | V2 |
| Ready to commit a time | Two real times from the CPO's calendar | V3 |
| Low effort | Numbered menu: 1 demo · 2 list first · 3 not for us | V4 |
| Tier 1, posted the pain or asked for a tool | Human-written; answer first, then the demo | T1 manual |
| Unsure who owns it | Routing: "who handles sourcing there?" | E3 |

The booking link never goes in email 1. It goes in E2 onward and in every reply to a positive.

## Tier 1: Claude drafts, you edit and send
T1 people showed real buying intent, so they get a message that reads as personally written. Claude does the research and the first draft; you make it yours. For each T1 row in the Notion **T1 manual queue** view, put a brief **and a full draft** in the row's page body:
1. **Signal:** what they said or did, a link, and the date. Quote it exactly, at most 2 sentences.
2. **Read:** in one line, what problem that signal points to, and how sure we are.
3. **The give:** what we can hand them that costs them nothing to accept. Default: run their open role or ICP through Constants and note the real result count. If the search can't be run, say so.
4. **Two opening-line options**, tied to the signal, each passing the swap test.
5. **Suggested ask** from the table above (usually the demo framed on their own search), plus the LinkedIn plan if they have a LinkedIn URL.
6. **Watch-outs**, per `references/personalization.md`.
7. **The draft:** a complete E1 (up to 100 words) built on the best opening line, plus a LinkedIn note or comment if relevant. Mark anything you're unsure of with `[check]`.

Then set Status to `Draft ready`. You edit the draft (add something only you'd know, fix tone), send it yourself, and set Status to `In sequence`, V `T1 manual`. Follow-ups for T1 are drafted the same way, never sent automatically.

**When they asked for a tool or stack recommendation** (angle R0/B0): answer the question first. Name 2–3 honest options for their situation, Constants among them, and say what each is good at. Reply in the thread or comment if the question was public, then follow up by DM or email offering a 20-minute session where our CPO runs their search live, so they can compare for real. Pitching hard at someone who asked for advice reads as spam; being the most useful answer wins.

## Tier 2: Claude writes each email, you approve the batch launch
1. **Facts first:** write down the fact and its source. If none is specific and recent, write "no hook found" and use the version's segment line.
2. Write **one first line** (under 25 words, about them, tied to the problem) and join it to the body of the row's version (V1–V4) from `references/angles.md`.
3. Fill every variable; use fallbacks. If no fallback reads naturally, mark the row `Needs data` and skip it.
4. Score with the QA checklist in `copy-rules.md`. **Under 85 → rewrite once; still under 85 → drop the row from this batch** and note why.
5. Put the E1 in the row's page body and set Status to `Draft ready`.
6. **Launch review:** give the human one summary for the batch: test name, row count, V split, 5 sample emails picked at random, and every row flagged `no hook found` or rewritten. They take a final look (any row in the **Ready to approve** view) and approve the launch once. Then all rows move to `Approved` and go into the test with the first line as a custom variable.

Write in groups of 20 that share a V, then read them together. Identical structures across the batch are a tell.

## Tier 3: templated, one A/B test, four versions
No per-person writing. Claude builds the test and runs the automated checks below; you take a final look at the launch summary and approve the launch, the same as T2.
1. Make the test per `references/ab-test.md`: one source × one persona, ~80 people, named `{R|B}-{nn} {signal}`.
2. Write **V1–V4 for this test's signal** from the matching angle in `references/angles.md`.
3. **Steps 2–4 are shared** by all versions. Spintax goes on greeting, transitions and sign-off only. Tag the booking link with test + V.
4. Split people at random; **turn off auto-optimize**; open + click tracking on.
5. Automated check before launch: render 20 real rows and check every variable, spin and name capitalization; anything scoring under 85 on QA, or any row with a missing variable, is fixed or dropped automatically.
6. Make sure every Email row has its Test and V set; results are counted from those.

## Reading results
- Compare V1–V4 **added up across all tests**. One 80-person test is too small to pick a version.
- The **angle** (how we frame the problem) mostly follows the source, so it isn't tested separately. To try two framings on one source, run `V2` against `V2b` and nothing else.
- Wait for step 2, count demos booked (positives while demos are few), and apply keep / extend / kill from `references/ab-test.md`. Don't touch copy on fewer than ~3 positives.

## Building a new angle
1. Start from a *situation* we can detect (a signal), not a feature.
2. Decide the give first, then write the line that earns it.
3. Write it as V1–V4 for its test. A rewrite of a running version is `V2b`, never `V5`.
4. Run the five tests from `copy-rules.md` and the QA score.
5. Humanize pass (`humanize-writing` or `humanizer`), then re-check that no claims were added.
6. Add it to `references/angles.md` marked `(testing)`, and remove the mark after human approval.

## Follow-up sequence (shared across V1–V4)
| Step | Day | Thread | Job | Length |
|---|---|---|---|---|
| E1 | 0 | new | the version's ask, no link | 50–80 words (T1 up to 100) |
| E2 | 3 | same thread | new reason + the demo with the CPO's booking link | 30–60 words |
| E3 | 7 | **new thread, new subject** | cost angle + routing question + booking link | 30–50 words |
| E4 | 14 | new thread | close the file, no link | 1–2 sentences |

LinkedIn for T1/T2 runs alongside: connect around day 1, first DM 24–72 hours after they accept (`angles.md`). Every follow-up brings something new; never "just bumping this".

## References
| File | Use it for |
|---|---|
| [copy-rules.md](references/copy-rules.md) | Structure, length, voice, CTAs, subjects, banned words, the five tests, QA rubric |
| [angles.md](references/angles.md) | Templates: V1–V4, angles by persona, follow-ups, LinkedIn |
| [ab-test.md](references/ab-test.md) | What a test is, V1–V4, what we count, open/click tracking, keep / extend / kill |
| [personalization.md](references/personalization.md) | Personalization levels, AI first-line rules, signal → line patterns |

## Output
- Drafts on the Notion row (page body) with Test, V and Angle set. Templates live in `references/angles.md` in this repo, not in Notion.
- Report drafts written per tier and V, rows skipped for missing data, and QA failures.

## Related skills
`segment-and-prioritize` (tiers and tests) · `sending-guardrails` (limits, content rules) · `reply-handling` (booking the demo) · `weekly-review` (readouts) · `tracker-sync` (status)
