---
name: sending-guardrails
description: The deliverability, daily-limit and compliance rules every send must pass, covering sending domains, warmup, per-inbox caps, LinkedIn limits, pause triggers, content rules and the legal footer. Use before launching or scaling any batch, when planning daily volume, when emails start landing in spam, or when someone asks how many emails we can safely send.
---

# Sending guardrails

These rules aren't optional, and no outreach goal overrides them. A burned domain costs more time than any single batch saves. When a rule and a request conflict, follow the rule and say so.

## 1. Infrastructure (set up once, check weekly)

- **Never send cold email from `constants.io`.** Use lookalike domains (`tryconstants.com`, `getconstants.co`, `constantshq.com`) whose root redirects to constants.io. Stick to `.com` / `.co`; avoid cheap TLDs (`.xyz`, `.top`, `.click`).
- **At most 2 inboxes per domain**, each tied to a real sender name from config.
- **SPF, DKIM and DMARC** must pass on every sending domain. Check with `dig TXT domain` and `dig TXT _dmarc.domain` before the first send.
- **Warmup:** at least 14 days of warmup before the first cold email, and warmup keeps running for the inbox's whole life.
- **One sending platform** (Instantly or Smartlead) handles inbox rotation, spintax, sending windows and unsubscribes.
- Keep the inbox list in a local `inboxes.csv` (format in `examples/inboxes.csv`; real file stays out of git): domain, warmup start, status (active / paused / burned). `scripts/send_plan.py` reads it.

## 2. Daily limits

Run `python3 scripts/send_plan.py inboxes.csv --leads N` to get today's budget.

| Days since warmup start | Cold sends per inbox per day |
|---|---|
| 0–13 | 0 (warmup only) |
| 14–20 | 5 |
| 21–27 | 10 |
| 28–34 | 20 |
| 35+ | `limits.cold_per_inbox_per_day` (default 25, **hard ceiling 30**) |

- To send more, **add inboxes; never raise the per-inbox cap.** For example, 10 domains × 2 inboxes × 25 = 500 cold sends a day.
- Keep about 40% of daily volume for new first emails; the rest goes to follow-ups already in flight.
- **Staged launch for every new batch:** 50 leads first (stop if bounces go above 2%), then 200, then full volume. Don't read reply results until step 2 has gone out.
- **At most 3 people per company** in active sequences at once. **A reply from anyone stops the sequence for the whole company.**
- **Catch-all pool:** its own batch (own sending-tool campaign) from a secondary inbox at half speed. Stop the pool if its bounce rate reaches 5%.
- **T1 manual emails** count against the same inbox caps, and also against `t1_manual_per_day`.
- **Send window:** weekdays, 8:00–17:00 in the recipient's timezone, with random gaps of at least 2 minutes between sends from one inbox.
- **LinkedIn, per account:** 15 connection requests a day and 80 a week (20–30 a week for a new or recently restricted account), messages only to accepted connections (40 a day at most), and spread across the day. **Every LinkedIn action is sent by hand by the user**; no automation tool, browser agent or extension (details in the LinkedIn repo's `linkedin-run/references/safety.md`). Stop for 7 days at the first warning, CAPTCHA or "unusual activity" prompt.

## 3. Pause triggers (check daily, act the same day)

| Signal | Threshold | Action |
|---|---|---|
| Bounce rate (per batch) | > 3% | Pause the batch, re-verify the list, find the bad source |
| Spam complaints | > 0.1% (Google's hard line is 0.3%) | Pause the inbox, review copy and targeting |
| Reply rate falls to ~0 on an inbox that used to get replies | 3 days | Test inbox placement; check blacklists (MXToolbox) |
| Domain on a major blacklist | any | Retire the domain, don't try to rescue it; replace and re-warm |
| Unsubscribe rate | > 2% | Targeting is off; go back to `segment-and-prioritize` |

**Stop-loss (stricter, per batch, from Corey Haines' sending-ops):** bounces over 2%, any spam complaint, or a warmup/health score under 90 stops that batch or inbox until the cause is found. Our 3% batch trigger above is the hard ceiling; 2% is the early warning to act on.

**Inbox-set ceiling:** new leads per day ≤ (active inboxes × 10). The rest of each inbox's allowance goes to follow-ups. Set new leads per day explicitly in the tool, and check daily that every running batch actually sent.

Record each pause in the inbox's row in Notion, with the date and reason.

## 4. Content rules that protect deliverability

- Plain text. No images, no attachments, no HTML templates.
- **One link per email: the CPO's booking link**, in every email (E1 included) and in replies. No website or other links. Use a custom tracking domain for click tracking, or turn click tracking off and rely on the UTM tags on the booking link. If a new domain's placement drops during warmup, pull the link from E1 for that domain until it recovers.
- **Open tracking off** (the tracking pixel hurts placement). Track replies, not opens.
- **No identical bodies at scale:** every email is personalized from its template, spintax on the greeting, connector and sign-off, and a personalized first line on every email. No single variant goes above ~200 sends a day across all inboxes.
- **Never write "free" in a subject or in E1.** Subjects contain no `$`, `%` or `!`, and no spam-tier words.
- **Avoid spam triggers:** money and urgency words ("free!!!", "guarantee", "act now", "limited time", "$$$"), ALL CAPS, more than one "!", and URL shorteners. Run every new template through a spam-word check before launch.
- Merge fields must be clean: no `{{first_name}}` left unfilled, no "Hi JOHN", no "Hi ," with a blank name. A row with a missing variable gets skipped, never sent with a blank.

## 5. Legal (not legal advice; confirm with counsel)

- **CAN-SPAM (US):** truthful From name, a non-deceptive subject (no fake "Re:"), the sender's physical address in the footer, a working opt-out, and opt-outs honored within 10 business days. We honor them **the same day** across every test.
- **Canada (CASL):** only addresses that are published publicly, with an outreach that's clearly relevant to their role. Default: skip Canada until it's reviewed.
- **EU/UK (GDPR / PECR):** held by default. If we turn it on: B2B, relevant to the role, a documented legitimate-interest note, a privacy link, an easy opt-out, and deletion on request within 30 days.
- **LinkedIn data and sending:** scraping profiles or automating invites and messages breaches LinkedIn's User Agreement (section 8.2) and gets accounts restricted. Find people through Constants; send on LinkedIn by hand only.
- Every email ends with the sender's name, company, address, and `sender.opt_out_line`.

## Tracking
- Open + click tracking on, through a **custom tracking domain** per sending domain (CNAME, set in the sending tool). The shared default tracking domain hurts deliverability.
- A batch under `tracking.low_open_alert_pct` (20%) opens after 100 sends is probably in spam: pause it and check placement before judging the copy.

## 6. Pre-flight checklist (before every new batch)

- [ ] DNS passes on every sending domain; no blacklist hits
- [ ] Every inbox has 14+ days of warmup, and caps are set per the ramp
- [ ] List verified within 30 days; no Invalid emails; catch-alls in their own batch
- [ ] Do-not-contact list and existing-customer list applied
- [ ] Every row's personalized E1 loaded; spintax renders correctly in the preview
- [ ] Test sends to a personal Gmail and an Outlook account land in Primary / Focused
- [ ] Footer with address and opt-out present; one link per email (the booking link); open tracking off
- [ ] Sending window set to the recipient's timezone, weekdays only
- [ ] Unsubscribe and bounce handling wired to the do-not-contact list and the tracker
