---
name: write-outreach
description: When the user wants to write cold emails or LinkedIn messages for Constants prospects, build a campaign's four step-1 variants (V1–V4) and follow-ups, test which angle or ask gets more positive replies, write first lines from a signal, or prepare the Tier 1 manual queue. Also use for "write a cold email", "new angle", "which angle is winning", "rewrite this template" or "set up an A/B test". Rows arrive tiered from segment-and-prioritize; anything sent must pass sending-guardrails; results are read in weekly-review.
---

# Write outreach

Read first, every time:
- `config/outbound.config.yaml`: product facts, proof points, sender. **Use no claim that isn't in it.** If a `TODO` there blocks a claim, write around it, leave that slot out, or ask.
- The row's Tier, Campaign, V and Angle, set by `segment-and-prioritize`. This skill writes for that combination. It doesn't re-decide it.

## Principles
1. **Write to one person about one problem they have now.** The signal that put them on the list is the reason to write; use it.
2. **Earn the reply before asking for time.** Default to giving work first (the real search result for their role or ICP), then the ask.
3. **Every claim is true and in config.** No invented numbers, customers or `{{n}}`.
4. **Short, plain, human.** 50–80 words, no links in E1, one ask, lowercase 2–4 word subject. Details in `references/copy-rules.md`.
5. **Measure positives, not replies.** An angle that gets more "no thanks" isn't winning. See `references/experiment-design.md`.
6. **Test big things.** At our volume only differences of about 3× show up, so test source, offer and ask before wording.

## Which ask goes where
| Situation | Ask | V |
|---|---|---|
| Default cold, has a signal | Done-for-you sample: "Want me to send it?" | V2 |
| Baseline | Interest: "Worth a look?" | V1 |
| We have a true, similar proof point | Short call, two real times from the calendar | V3 |
| Low effort | Numbered 1/2/3 menu | V4 |
| Tier 1, posted the pain | Human-written; feedback or the sample | T1 |
| Unpaid signups (product-led) | Help with the job they're doing | play 2 in `references/plays.md` |
| Unsure who owns it | Routing: "who handles sourcing there?" | E3 |

Avoid a free-credits or free-trial offer on its own as the step-1 ask. Published data shows it can draw almost no takers, so it runs only as V1 against the others.

## Tier 1: Claude drafts, you edit and send
T1 people showed real buying intent, so they get a message that reads as personally written. Claude does the research and the first draft; you make it yours. For each T1 row in the Notion **T1 manual queue** view, put a brief **and a full draft** in the row's page body:
1. **Signal:** what they said or did, a link, and the date. Quote it exactly, at most 2 sentences.
2. **Read:** in one line, what problem that signal points to, and how sure we are.
3. **The give:** what we can hand them that costs them nothing to accept. Default: run their open role or ICP through Constants and note the real result count. If the search can't be run, say so.
4. **Two opening-line options**, tied to the signal, each passing the swap test.
5. **Suggested ask** from the table above, plus the LinkedIn plan if they have a LinkedIn URL.
6. **Watch-outs**, per `references/personalization.md`.
7. **The draft:** a complete E1 (up to 100 words) built on the best opening line, plus a LinkedIn note or comment if relevant. Mark anything you're unsure of with `[check]`.

Then set Status to `Draft ready`. You edit the draft (add something only you'd know, fix tone), send it yourself, and set Status to `In sequence`, V `T1 manual`. Follow-ups for T1 are drafted the same way, never sent automatically.

**When they asked for a tool or stack recommendation** (angle R0/B0): answer the question first. Name 2–3 honest options for their situation, Constants among them, and say what each is good at. Reply in the thread or comment if the question was public, then follow up by DM or email. Pitching hard at someone who asked for advice reads as spam; being the most useful answer wins.

## Tier 2: Claude writes each email, you approve the batch launch
1. **Facts first:** write down the fact and its source. If none is specific and recent, write "no hook found" and use the slot's segment line.
2. Write **one first line** (under 25 words, about them, tied to the problem) and join it to the body of the row's slot (V1–V4) from `references/angles.md`.
3. Fill every variable; use fallbacks. If no fallback reads naturally, mark the row `Needs data` and skip it.
4. Score with the QA checklist in `copy-rules.md`. **Under 85 → rewrite once; still under 85 → drop the row from this batch** and note why.
5. Put the E1 in the row's page body and set Status to `Draft ready`.
6. **Launch review:** give the human one summary for the batch: campaign, row count, slot split, 5 sample emails picked at random, and every row flagged `no hook found` or rewritten. They take a final look (any row in the **Ready to approve** view) and approve the launch once. Then all rows move to `Approved` and go into the campaign with the first line as a custom variable.

Write in groups of 20 that share a slot, then read them together. Identical structures across the batch are a tell.

## Tier 3: fully automated, one campaign, four slots
No per-person writing. Claude builds the campaign and runs the automated checks below; you take a final look at the launch summary and approve the launch, the same as T2.
1. Make the campaign per `references/experiment-design.md`: one source × one persona, ~80 leads, named `CON-{R|B}-SRC-{nn} {signal}`.
2. Write **V1–V4 for this campaign's signal** from the matching angle in `references/angles.md`. Drop V3 if there's no true proof point.
3. **Steps 2–4 are shared** by all slots. Spintax goes on greeting, transitions and sign-off only.
4. Split leads at random; **turn off auto-optimize**.
5. Automated check before launch: render 20 real rows and check every variable, spin and name capitalization; anything scoring under 85 on QA, or any row with a missing variable, is fixed or dropped automatically.
6. Make sure every Email row has its Campaign and V set; results are counted from those.

## Testing which angle wins
- **Slots** (offer and ask) are compared pooled across all campaigns.
- **Angles** (problem framing) mostly follow the source, so compare them across campaigns with the same slot.
- To test two framings within one source, run `V2` against `V2b` and nothing else.
- Read results with `references/readout-and-sample-size.md`: wait for step 2, count positives, and apply keep / extend / kill. Don't touch copy on fewer than ~3 positives. "Inconclusive" is a result.

## Building a new angle
1. Start from a *situation* we can detect (a signal), not a feature.
2. Decide the give first, then write the line that earns it.
3. Write it as V1–V4 for its campaign. A rewrite of a running slot is `V2b`, never `V5`.
4. Run the five tests from `copy-rules.md` and the QA score.
5. Humanize pass (`humanize-writing` or `humanizer`), then re-check that no claims were added.
6. Add it to `references/angles.md` marked `(testing)`, and remove the mark after human approval.

## Follow-up sequence (shared across slots)
| Step | Day | Thread | Job | Length |
|---|---|---|---|---|
| E1 | 0 | new | the slot's offer and ask | 50–80 words (T1 up to 100) |
| E2 | 3 | same thread | new angle: make money / speed | 30–60 words |
| E3 | 7 | **new thread, new subject** | save money, plus a routing question | 30–50 words |
| E4 | 14 | new thread | close the file | 1–2 sentences |

LinkedIn for T1/T2 runs alongside: connect around day 1, first DM 24–72 hours after they accept (`angles.md`). Every follow-up brings something new; never "just bumping this".

## References
| File | Use it for |
|---|---|
| [copy-rules.md](references/copy-rules.md) | Structure, length, voice, CTAs, subjects, banned words, the five tests, QA rubric |
| [angles.md](references/angles.md) | Angle library by persona, follow-ups, LinkedIn |
| [experiment-design.md](references/experiment-design.md) | Campaigns, the four slots, naming, how results are counted |
| [readout-and-sample-size.md](references/readout-and-sample-size.md) | Expected positives, what a test can detect, keep / extend / kill, weekly readout |
| [personalization.md](references/personalization.md) | Personalization levels, AI first-line rules, signal → line patterns |
| [plays.md](references/plays.md) | Show the work, product-led, competitor displacement, founder-led |

## Output
- Drafts on the Notion row (page body) with Campaign, V and Angle set. Templates live in `references/angles.md` in this repo, not in Notion.
- Report drafts written per tier and slot, rows skipped for missing data, and QA failures.

## Related skills
`segment-and-prioritize` (tiers and campaigns) · `sending-guardrails` (limits, content rules) · `reply-handling` (classifying positives) · `weekly-review` (readouts) · `tracker-sync` (status)
