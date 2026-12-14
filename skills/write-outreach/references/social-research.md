# Social research (Tier 1 email, LinkedIn Track A)

Tier 1 people showed real buying intent, so their first message should read as if I wrote it after spending five minutes on them. That means more than their signal: something they wrote, said or care about, found on their public profiles. **Hobbies and personal interests: LinkedIn only** (see below). The Gong examples do this well. One rep found a prospect's snowboarding in his LinkedIn bio in seconds and carried it through the whole email. Another quoted the prospect's own LinkedIn article back to him and asked "thoughts on exploring further?".

**Who gets it:** T1 rows in email and Track A rows on LinkedIn (hot leads). About 15 people a day at most. Not T2/T3 or Track B: there the signal line is enough, and the time doesn't pay back at volume.

**Time box:** about 5 minutes of research per person. If nothing usable turns up in that time, step down to the signal and say so on the card.

## Where to look, in order
| # | Source | What to look for | How Claude gets it |
|---|---|---|---|
| 1 | Their LinkedIn profile | Headline, About, Featured, the "interests" and volunteer sections, recent posts and comments (last 90 days) | `enrich_person` (Constants MCP) for profile fields; web search for their public posts. Claude never logs in to LinkedIn. If the activity tab matters, ask the user to paste it |
| 2 | X / Twitter, Threads, Bluesky | What they post about work only. Never take a hobby or personal detail from here | Web search (`"{{full_name}}" {{company}}`, their handle) |
| 3 | Their own writing | Substack, Medium, personal blog, company blog posts with their byline | Web search |
| 4 | Talks and audio | Podcasts, webinars, conference talks, YouTube interviews | Web search; read the episode notes or transcript, not the whole thing |
| 5 | Company news that involves them | A launch they led, a team they're building, an award | Web search, the company's news page |
| 6 | Other public profiles they link themselves | GitHub, a personal site, a TikTok or Instagram **linked from their LinkedIn or X bio** | Only when they link it, and only for work content (code, talks, writing). Never take a hobby or personal detail from here |

## What makes a good hook, best first
1. **Something they said about work.** A post, comment, article or talk. Reply to the idea, not just "loved your post": agree, add one thing, or ask a real question about it. Best because it's about the problem and they chose to say it in public.
2. **A work milestone or project.** A launch, a new team, a hiring push, a promotion within the last 6 months.
3. **A shared professional context.** Same group, event, former company, school only if they feature it themselves.
4. **A personal interest they share on LinkedIn.** Snowboarding, running, a team they cheer for, a cause they volunteer for, **only if they put it on LinkedIn themselves**: their headline, About, interests or volunteer section, or their own LinkedIn posts. If a hobby shows up anywhere else (X, Instagram, TikTok, a blog, a podcast), don't mention it at all, even if it's public. Use it for one light line or a small analogy, never as the whole email. It works only alongside a business reason from 1–3 or their intent signal.

## Never use
- Family and children, health, religion, politics, relationships, money troubles, their home or neighbourhood, a job search.
- Anything from a private or locked account, or from someone else's post about them.
- A hobby or personal detail found anywhere except their own LinkedIn profile or posts. Don't record it on the card either.
- Anything older than 12 months for a personal detail (90 days for a work post, unless it's a pinned article).
- Anything that shows how deep we looked ("I went through your Instagram"). Name the source plainly when it helps ("your post on X about…"), and only the obvious public places.
- Flattery ("love your energy"), fake common ground ("I'm also a huge fan of…") unless it's true for the sender, or a guess presented as fact.

## The research card (goes in the row's page body, above the draft)
```
Research · {{date}} · {{minutes}} min
1. [work]     {{fact}} — {{source URL}}, {{date}}
2. [work]     {{fact}} — {{source URL}}, {{date}}
3. [personal] {{fact}} — {{LinkedIn URL}}, {{date}}   (optional; LinkedIn only)
Hook used: #{{n}}, because {{one line}}
Nothing usable? → "signal only" and why
```
Every fact has a link and a date. If a link can't be shown, the fact can't be used.

## Turning it into the message
- **One hook per message.** The opening line uses it; the rest is the normal T1 / Track A message (answer their question or name their signal, then the demo ask).
- **Tie it to the problem** where you can: "your post on writing JDs nobody reads" → hiring is hard → "interested in cutting the time you spend sourcing?". A personal hook can carry an analogy, as Gong's snowboard email did (the hobby came from his LinkedIn bio), but keep it to one sentence.
- **Pass the deletion test:** if the email reads the same without the hook, it isn't doing its job.
- **Save the second hook** from the card for a follow-up (E2 or DM2) so it brings something new.
- Mark anything uncertain `[check]` for the user. The user edits and sends every T1 / Track A message by hand, and can add what only they know.
