---
name: write-outreach
description: When the user wants to write cold emails or LinkedIn messages for Constance prospects, build a campaign's four step-1 variants (V1–V4) and follow-ups, test which angle or ask gets more positive replies, write first lines from a signal, or prepare the Tier 1 manual queue. Also use for "write a cold email", "new angle", "which angle is winning", "rewrite this template" or "set up an A/B test". Rows arrive tiered from segment-and-prioritize; anything sent must pass sending-guardrails; results are read in weekly-review.
---

# Write outreach

Read first, every time:
- `config/outbound.config.yaml`: product facts, proof points, sender. **Use no claim that isn't in it.** If a `TODO` there blocks a claim, write around it, leave that slot out, or ask.
- The row's Tier, Campaign, Slot and Angle, set by `segment-and-prioritize`. This skill writes for that combination. It doesn't re-decide it.

## Principles
1. **Write to one person about one problem they have now.** The signal that put them on the list is the reason to write; use it.
2. **Earn the reply before asking for time.** Default to giving work first (the real search result for their role or ICP), then the ask.
3. **Every claim is true and in config.** No invented numbers, customers or `{{n}}`.
4. **Short, plain, human.** 50–80 words, no links in E1, one ask, lowercase 2–4 word subject. Details in `references/copy-rules.md`.
5. **Measure positives, not replies.** An angle that gets more "no thanks" isn't winning. See `references/experiment-design.md`.
6. **Test big things.** At our volume only differences of about 3× show up, so test source, offer and ask before wording.

## Which ask goes where
| Situation | Ask | Slot |
|---|---|---|
| Default cold, has a signal | Done-for-you sample: "Want me to send it?" | V2 |
| Baseline | Interest: "Worth a look?" | V1 |
| We have a true, similar proof point | Short call, two real times from the calendar | V3 |
| Low effort | Numbered 1/2/3 menu | V4 |
| Tier 1, posted the pain | Human-written; feedback or the sample | T1 |
| Unpaid signups (product-led) | Help with the job they're doing | play 2 in `references/plays.md` |
| Unsure who owns it | Routing: "who handles sourcing there?" | E3 |

Avoid a free-credits or free-trial offer on its own as the step-1 ask. Published data shows it can draw almost no takers, so it runs only as V1 against the others.

## Tier 1: you prepare the brief, the human writes
For each T1 row in the Notion **T1 manual queue** view, put a brief in the row's page body:
1. **Signal:** what they said or did, a link, and the date. Quote it exactly, at most 2 sentences.
2. **Read:** in one line, what problem that signal points to, and how sure we are.
3. **The give:** what we can hand them that costs them nothing to accept. Default: run their open role or ICP through Constance and note the real result count. If the search can't be run, say so.
4. **Two opening-line options**, tied to the signal, each passing the swap test.
5. **Suggested ask** from the table above, plus the LinkedIn plan if they have a LinkedIn URL.
6. **Watch-outs**, per `references/personalization.md`.

Then set Status to `Draft ready`. The human writes the final message, sends it, and sets Status to `In sequence`, Slot `T1`.

## Tier 2: AI first line on the campaign's slot, human approves
1. **Facts first:** write down the fact and its source. If none is specific and recent, write "no hook found" and use the slot's segment line.
2. Write **one first line** (under 25 words, about them, tied to the problem) and join it to the body of the row's slot (V1–V4) from `references/angles.md`.
3. Fill every variable; use fallbacks. If no fallback reads naturally, mark the row `Needs data` and skip it.
4. Score with the QA checklist in `copy-rules.md`. **Under 85 → rewrite once; still under 85 → flag for a human.**
5. Put the E1 in the row's page body and set Status to `Draft ready`. After approval it goes into the campaign with the first line as a custom variable.

Write in groups of 20 that share a slot, then read them together. Identical structures across the batch are a tell.

## Tier 3: one campaign, four slots
1. Make the campaign per `references/experiment-design.md`: one source × one persona, ~80 leads, named `CON-{R|B}-SRC-{nn} {signal}`.
2. Write **V1–V4 for this campaign's signal** from the matching angle in `references/angles.md`. Drop V3 if there's no true proof point.
3. **Steps 2–4 are shared** by all slots. Spintax goes on greeting, transitions and sign-off only.
4. Split leads at random; **turn off auto-optimize**.
5. Render 20 real rows: every variable, every spin, name capitalization, phone view. QA 85+ or it doesn't go live.
6. Create one Experiment ledger row per slot, status `running`.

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
6. Add it to the Notion **Angle library** as `Testing`. It goes `Live` after human approval.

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
| [experiment-design.md](references/experiment-design.md) | Campaigns, the four slots, naming, ledger, metric definitions |
| [readout-and-sample-size.md](references/readout-and-sample-size.md) | Expected positives, what a test can detect, keep / extend / kill, weekly readout |
| [personalization.md](references/personalization.md) | Personalization levels, AI first-line rules, signal → line patterns |
| [plays.md](references/plays.md) | Show the work, product-led, competitor displacement, founder-led |

## Output
- Drafts on the Notion row (page body) with Campaign, Slot and Angle set; templates in the Angle library; ledger rows per slot.
- Report drafts written per tier and slot, rows skipped for missing data, and QA failures.

## Related skills
`segment-and-prioritize` (tiers and campaigns) · `sending-guardrails` (limits, content rules) · `reply-handling` (classifying positives) · `weekly-review` (readouts) · `tracker-sync` (status)
