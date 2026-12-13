---
name: linkedin-outreach
description: When the user wants to run LinkedIn outreach for Constants: decide who gets a LinkedIn invite today, split people into the two tracks (A · Demo now for people clearly looking for a sourcing or prospecting tool, B · Give first for everyone else), write connection notes and DMs that lead to a demo with the CPO, prepare today's send sheet for the user to send by hand, and move LinkedIn stages in Notion. Also use for "LinkedIn today", "who accepted", "write the DMs", "is this safe on LinkedIn" or "LinkedIn limits". Claude never sends anything on LinkedIn and never logs in to it.
---

# LinkedIn outreach

Read first, every time:
- `config/outbound.config.yaml`: `demo`, `linkedin` and the persona blocks. **Use no claim that isn't in config.**
- `references/safety.md`: the limits and what Claude may and may not do. They come from LinkedIn's own rules plus what people report getting restricted for.
- The person's row in the Notion **LinkedIn** database (IDs in `tracker-sync`), and their Email row if they have one.

## The goal and the one rule
**Goal:** demos booked on the CPO's calendar. The demo is the same one as in email: 20 minutes where our CPO runs the prospect's own search live, and they keep the results.

**Rule: Claude prepares, the user sends.** Claude finds people (Constants), picks today's list, writes every note and DM, and updates Notion. The user opens each profile and clicks send. No browser agent, no extension, no third-party sender, and no logging in to the user's LinkedIn. LinkedIn bans automated invites and messages, and accounts get restricted for it. See `references/safety.md`.

## Two tracks

Every LinkedIn row gets a `Track`. The question is: **did they show, in their own words, that they're looking for a tool like ours?**

| | **Track A · Demo now** | **Track B · Give first** |
|---|---|---|
| Who | Clear buying signal. They asked which sourcing, recruiting or prospecting tool to use (R-S1, B-S1). They said a competitor is too expensive, inaccurate or not worth it (R-S2, B-S2). Or a pain post says they need a better tool. | Everyone else worth a LinkedIn invite: T2 signals such as hiring push, new in role, just funded or a pain post with no tool ask (R-S3–R-S6, B-S3–B-S6) |
| Structure | Help first if they asked publicly, then **invite them to the CPO demo in DM1** | Invite with no note, **offer something free** in DM1 (we run their search and send the top 20). The demo comes after a yes, or in DM2 |
| Speed | Within 24 hours of the signal. Shopping posts go stale in days. | Within the week |
| Review | **You review each one** (like T1 email) | **You approve the day's batch** (like T2 email) |
| Messages | Comment (if public question) · note · DM1 · DM2. Stop. | No note · DM1 · DM2 · DM3. Stop. |
| Share of daily invites | All of them, first | The rest of the 15 |

T3 people don't get LinkedIn invites. Invites are scarce, so spend them where there's a signal.

If unsure, choose B. A demo ask without a clear signal reads as a pitch, and it costs us acceptance.

## Daily run (about 15–20 minutes of the user's time)

1. **Who accepted.** Claude can't see LinkedIn. Ask the user who accepted since yesterday, or have them set `Connected` in Notion. Then set `Connected on`.
2. **Pick today's invites** (15 a day, 80 a week at most, from `config linkedin`):
   - Track A first: every new Track A person from today's Constants run with a LinkedIn URL.
   - Then Track B: newest signal first, 2nd-degree with mutual connections before others, at most 1–2 people per company. Skip anyone already contacted on LinkedIn, in `Do not contact`, or who replied on email.
   - Leave room under the weekly cap. If this week already has 70+ invites, send only Track A.
3. **Write** per `references/messages.md`:
   - Track A: the comment (if they asked publicly), the note, DM1, and DM2. Put them in the row's page body, then set Stage `To connect`.
   - Track B: DM1 for everyone who accepted 1–3 days ago; DM2 or DM3 for those due (`Next touch` today).
   - Run the 6 checks in `messages.md` on the batch before showing it.
4. **The send sheet.** Show one table, in sending order: name, profile link, action (comment / invite / DM1 / DM2 / DM3), the exact text, and its character count. Track A rows are shown one by one for review; Track B rows get one question at the end: "Approve all N? Name any to drop."
5. **The user sends by hand.** Spread the sends through the day, not all at once. They tell Claude "sent" (or name exceptions). Claude then moves each Stage, sets `Invite sent` / `Last touch` / `Next touch`, and syncs a reply to the Email row.
6. **Hygiene:**
   - Withdraw invites pending 10 days and set them to `Withdrawn`.
   - At the first warning, CAPTCHA, "unusual activity" or ID check, stop all LinkedIn activity for 7 days and note it in the Weekly review.

## When they reply
Use `reply-handling` as for email. A positive reply gets the booking link and two real times. "Send the list" (Track B) means: run their search in Constants, send the top 20 as a short list or CSV, and ask in the same message whether they want the CPO to walk through the rest live. A reply on LinkedIn stops the email sequence for that person, and the reverse.

## With email
Most people are also in an email test. LinkedIn messages don't repeat the email: use a different point (Track A: their post; Track B: the free search), and never mention "I emailed you". If they reply anywhere, both channels stop.

## Reading results (Mondays, in `weekly-review`)
Count per Track and persona: invites sent, accepted %, replies, positives, demos booked.
- Acceptance under 25% after 50 invites: fix targeting first (who), then the note.
- Track A booking fewer than 1 demo per 10 accepted: look at the DM1 wording and how fast we reached them.
- Track B: if few say yes to the free search, try a different give before changing who.

No V1–V4 split on LinkedIn yet. Volume is too low for it to tell us anything; compare the two tracks instead.

## References
| File | What's in it |
|---|---|
| [messages.md](references/messages.md) | Notes, DMs and comments for each track and persona, the 6 checks |
| [safety.md](references/safety.md) | Limits, what gets accounts restricted, what Claude may do, sources |
