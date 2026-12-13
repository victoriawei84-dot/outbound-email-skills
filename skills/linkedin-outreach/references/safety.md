# LinkedIn safety: limits and rules

Researched December 2026. LinkedIn publishes few numbers. Where it doesn't, the figures below are the range most practitioners report, and we pick the safe end.

## What LinkedIn says (official)
- **Automation is banned.** Crawlers, bots, browser plug-ins and extensions that scrape or automate activity break the User Agreement (section 8.2), and accounts "risk being restricted or shut down". This covers AI browser agents that click send for you.
- **Automated-activity restriction:** turn the tool off; the account is re-enabled at the time the notice gives. Repeat cases can need an ID check, or end in a permanent ban.
- **Weekly invitation limit:** it exists for free and Premium accounts, and LinkedIn doesn't publish the number. Hitting it blocks invites for a week. It can't be lifted early, and withdrawing invites doesn't reset it.
- **Commercial use limit:** heavy searching on a free account gets capped until the next month. Our sourcing runs in Constants, so this rarely applies.
- **InMail:** Premium Business gets 15 a month, Sales Navigator Core 50, Recruiter Lite 30. Free accounts get none.

## What gets accounts restricted (reported on X, Reddit and vendor write-ups)
- Speed and patterns more than the tool: many invites in a short burst, identical messages, round-the-clock activity.
- Browser-session automation (extensions, cloud tools that log in as you, AI agents clicking through LinkedIn).
- Low acceptance. Lots of ignored or "I don't know this person" invites makes LinkedIn tighten the limit.
- LinkedIn has been enforcing harder through 2025–2026. Automation vendors' own pages and founders have been banned, and Apollo's and Seamless.ai's LinkedIn extensions were reported banned. Unverified, but consistent across sources.
- People get flagged by hand too. One researcher was restricted for a day after adding many people at a conference.

## Our limits (`config linkedin`)
| Action | Our cap | Why |
|---|---|---|
| Connection invites | 15 a day, 80 a week (20–30 a week for a new or recently restricted account) | Common safe range is about 100 a week; staying under it leaves room |
| DMs to people who accepted | 40 a day | Reported safe range is 50–100 |
| Profile views | Only the profiles you're about to invite or message | No warm-up visits (they don't raise acceptance anyway) |
| Pending invites | Withdraw after 10 days | Too many pending lowers trust |
| Messages per person | Track A: 2 DMs. Track B: 3 DMs. Then stop. | Stops before it becomes spam |
| Pace | Spread through the working day, with gaps between sends | Bursts look automated |

## What Claude may and may not do
| Claude may | Claude may not |
|---|---|
| Find people and posts with Constants (its own index, not your login) | Log in to LinkedIn, or drive a browser on LinkedIn (Claude in Chrome, computer use, Playwright) |
| Pick today's list, write notes, comments and DMs | Click send, invite, comment or like |
| Update Notion stages after you say what you sent | Use HeyReach, Expandi, PhantomBuster or any tool that sends as you |
| Remind you of caps and pending invites | Scrape profiles from your account |

If the user asks Claude to send on LinkedIn, say no once, plainly, with the reason (account restriction risk under section 8.2), and give them the send sheet instead.

## At the first warning
A CAPTCHA, "unusual activity", an ID check, or the weekly limit message: **stop all LinkedIn activity for 7 days.** Then restart at half the caps for a week and note it in the Weekly review.

## Sources
- [LinkedIn: Prohibited software and extensions](https://www.linkedin.com/help/linkedin/answer/a1341387)
- [LinkedIn: Automated activity](https://www.linkedin.com/help/linkedin/answer/90586)
- [LinkedIn: Invitation limit reached](https://www.linkedin.com/help/linkedin/answer/a550555)
- [LinkedIn: Commercial use limit](https://www.linkedin.com/help/billing/answer/52950)
- [LinkedIn: InMail credits in Sales Navigator](https://www.linkedin.com/help/linkedin/answer/57013)
- [X: restricted for suspected automation after a conference](https://x.com/sharenarice/status/1990431255457079584)
- [X: an automation SaaS founder on AI outbound](https://x.com/saguppa/status/2054917144715071795)
- [Claude in Chrome on LinkedIn: safe human-in-the-loop workflow](https://hassannazir.dev/blogs/linkedin-automation-claude-in-chrome-safe-workflow)
- [PhantomBuster: LinkedIn automation safe limits 2026](https://phantombuster.com/blog/social-selling/linkedin-automation-safe-limits/)
- [Overloop: LinkedIn limits and safety 2026](https://overloop.com/blog/linkedin-limits)
- Message structure adapted from [xx254/linkedin_skills](https://github.com/xx254/linkedin_skills), [lemlist linkedin-sequence](https://github.com/l3mpire/claude-skills) and [BeReach linkedin-prospecting-skills](https://github.com/bereach-ai/linkedin-prospecting-skills), plus Kairon's measured invite data already in this repo.
