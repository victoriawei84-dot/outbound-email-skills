---
name: sending-guardrails
description: The deliverability, volume and compliance rules every send must pass. Two inboxes, 9 AM to 2 PM in the recipient's time zone on weekdays, a ramp of at most 10 emails a day for the first two weeks up to the safe ceiling, auto-stop on reply, decline, signup or booked demo, pause triggers, content rules and the legal footer. Use before approving or scaling any batch, when planning daily volume, when emails land in spam, or when someone asks how many emails we can safely send.
---

# Sending guardrails

These rules aren't optional, and no outreach goal overrides them. A burned domain costs more time than any batch saves. When a rule and a request conflict, follow the rule and say so.

## 1. Infrastructure (once, then weekly)
- **Never send cold email from `constants.io`.** Use lookalike domains whose root redirects to constants.io. Inbox 1 is `arturf@tryconstants.io` (Google Workspace).
- **2 inboxes** (config `sending.inboxes`), at most 2 per domain, both in Artur's name.
- **SPF, DKIM and DMARC** pass on every sending domain (`dig TXT domain`, `dig TXT _dmarc.domain`).
- **Warmup:** 14+ days before the first cold email, and warmup keeps running for the inbox's whole life.
- **Sending is Gmail** (Google Workspace), config `sending.tool: gmail`. "The sending tool" in these skills means Gmail plus the mail-merge add-on (`sending.gmail_addon`), which sends from the Google Sheet at scheduled times, tracks opens and clicks, adds the unsubscribe link, and stops follow-ups on reply. Without an add-on, every send, follow-up and stop is done by hand from the sheet (section 10).
- `inboxes.csv` (format in `examples/inboxes.csv`, real file stays out of git): inbox, domain, warmup start, status. Add `--first-send YYYY-MM-DD` to `send_plan.py` once cold sending starts.

## 2. Volume: the ramp
Run `python3 scripts/send_plan.py inboxes.csv --first-send YYYY-MM-DD --leads N` for today's limit.

| Week since the first cold send | Max emails a day, both inboxes together (E1 + follow-ups) |
|---|---|
| 1–2 | **10** (5 per inbox) |
| 3–4 | 25 |
| 5–6 | 50 |
| 7+ | 60 (2 inboxes × 30, the safe ceiling) |

- **Step up only if** last week had bounces under 2%, no spam complaint, and replies are still coming in. Otherwise stay on the current step.
- **80–100 a day needs 3–4 inboxes.** Never raise one inbox above 30 a day; add an inbox (and warm it 14 days) instead.
- Follow-ups due today go first; new E1s fill the rest (about 40% of the day once sequences are running).
- **At most 2 people per company** in active sequences; a reply from anyone stops the whole company.

## 3. When emails go out
- **Weekdays, 9:00 AM to 2:00 PM in the recipient's time zone** (config `sending.window`; the tracker's `Timezone` column). Unknown time zone: ET.
- Random gaps of at least 3 minutes between two sends from one inbox.
- **T1** (Princeton or posted a role) goes out only after the user approved that email. **T2** goes out only after the user approved the batch; then the sending tool sends automatically inside the window and the ramp.
- Claude never presses send outside an approval the user gave in chat for that specific batch or email.

## 4. Automatic stops
| Event | What stops | How |
|---|---|---|
| Any human reply (incl. "not now", questions) | That person's sequence, and everyone at their company | Sending tool's "stop on reply" (on), then `reply-handling` |
| Decline / "not interested" / "remove me" | Everything, for good | Do not contact, same day |
| Demo booked | The sequence | Calendar webhook into the sending tool, or `tracker-sync`'s daily check of the calendar (config `demo.calendar_tool`) |
| Signed up | The sequence (then one welcome note) | Daily signup match by `r=` code |
| Bounce | The person; counts toward the pause rules | Sending tool, then Do not contact |
| Out of office | Pauses until they're back + 1 business day | Sending tool |

## 5. Pause triggers (check daily)
| Signal | Threshold | Action |
|---|---|---|
| Bounce rate (per batch) | > 3% (act at 2%) | Pause the batch, re-verify, find the bad source |
| Spam complaints | any | Pause the inbox, review copy and targeting |
| Replies fall to 0 on an inbox that used to get them | 3 days | Check placement (seed test) and blacklists (MXToolbox) |
| Domain on a major blacklist | any | Retire the domain; replace and re-warm |
| Unsubscribe rate | > 2% | Targeting is off; back to `segment-and-prioritize` |

Log each pause in the tracker's Runs tab with the date and reason.

## 6. Content rules
- Plain text. No images, attachments or HTML templates.
- **Two links in the body, both in E1's last paragraph:** the tracked free-to-try link (`?r=ID`) and the demo link (`?utm_content=ID`). E2 has none; E3 has the demo link once. The footer's unsubscribe link is the only other link; none in the signature.
- **Open tracking on, through a custom tracking domain** (config `tracking`). The tool's shared tracking domain hurts deliverability. Opens are directional only (see section 9).
- **No identical bodies:** formats rotate, wordings rotate, and every E1 has a personal first line. No single body text more than once a day.
- **Subjects:** no "free", `$ % !`, numbers, first names, fake "re:". "Free to try" appears once in the body only.
- No unfilled merge fields: a row with a missing required variable is skipped.
- **No em dashes.**

## 7. Legal (not legal advice)
- **CAN-SPAM (US):** truthful From name (Artur), a non-deceptive subject, the **physical address** in the footer (`sender.physical_address`; a PO box or virtual mailbox works), and a **working unsubscribe** honored the same day (the law allows 10 business days).
- **Canada (CASL):** skip until reviewed. **EU/UK:** held.
- Every email ends with the sender's name, company, address and `sender.opt_out_line` (the sending tool adds the footer).

## 8. Pre-flight (before every batch)
- [ ] DNS passes; no blacklist hits; both inboxes 14+ days warm
- [ ] Today's ramp limit from `send_plan.py`; window 9–2 recipient time, weekdays
- [ ] Emails verified within 30 days; no Invalid; catch-alls in their own small batch
- [ ] Deduped against the email tracker, Artur's tracker, the CRM sheet, users and do-not-contact
- [ ] Formats rotated; no identical bodies; tracked link and demo link with the right ID on every row; signature has Artur's full name and title
- [ ] Stop on reply on; demo-booked and signup stops wired (or the daily check scheduled)
- [ ] Footer with address and the unsubscribe link; one-click unsubscribe header on; a test unsubscribe works
- [ ] Open tracking on through the custom tracking domain
- [ ] The user approved this batch (T2) or each email (T1) in chat

## 9. Technical setup: tracking and unsubscribe

### Open rate and reply rate
| Metric | How it's measured | How to read it |
|---|---|---|
| **Open rate** | Opened / sent, from the add-on's open pixel. **Plain Gmail can't track opens**; with no add-on, there is no open rate | **Directional only.** Apple Mail and security scanners "open" emails automatically, so it runs high. Use it to spot spam: under 20% after 50 sends from an inbox means it's probably landing in spam; pause and check placement. Never pick a format or template by opens |
| **Reply rate** | Human replies / sent (no out-of-office, no bounces), per format, template, tier and audience. Works with or without the add-on: the add-on marks replies in the sheet, or Gmail's `Outbound/Replied` label is counted | The real test, with positive replies, signups and demos |
| Click rate | People who opened the tracked link (`?r=ID`) / sent; PostHog sees it, no add-on needed | Interest |

### Unsubscribe
Every email (E1, E2, E3, welcome note) ends with the footer under the signature (`templates.md`, Signature and footer):
- **With the add-on:** `{physical address} · Unsubscribe`, where Unsubscribe is the add-on's link (one click, no login). The add-on suppresses the address in every later send.
- **Plain Gmail:** `{physical address} · Reply "unsubscribe" to opt out`. A reply is a valid opt-out under CAN-SPAM; one-click headers are required by Gmail and Yahoo only for bulk senders (5,000+ a day), far above our volume.

When someone opts out (link or reply), `tracker-sync` sets Status `Unsubscribed` and adds them to the do-not-contact list **the same day**, at person level (and domain if they ask). Test it before the first batch: send to yourself, opt out, and check the address is suppressed.

## 10. The tech stack: where each number comes from

| Layer | Tool | What it does | Where you look |
|---|---|---|---|
| Inboxes | Google Workspace Gmail: `arturf@tryconstants.io` (+ inbox 2, TODO) | Sends and receives as Artur; SPF, DKIM, DMARC set | Gmail, for replies |
| Sending | Gmail + a mail-merge add-on run from the Google Sheet (`sending.gmail_addon`, e.g. GMass or YAMM) | Sends each row's own email at a scheduled time inside 9 AM to 2 PM, tracks opens, adds the unsubscribe link, follow-ups that stop on reply | **Open rate and reply rate per send go straight into the sheet's columns** |
| Formats | The sheet's `Format` column (F1/F2/F3) | Every row carries its format, so rates split by format with a filter | The sheet, filtered by Format |
| Demos | Calendly or Cal.com (`demo.calendar_tool`) | The demo link carries `utm_content=ID`, so each booking matches a row | The calendar's bookings |
| Signups and clicks | PostHog (in Artur's tracker) | The free-to-try link carries `r=ID` | PostHog, then the sheet's `Clicked link` / `Signed up` |
| Sourcing and emails | Constants MCP; an email verifier | Finds people and work emails; verify before sending | `source-prospects`, `dedupe-enrich` |
| Tracker | Google Sheet "Constants Email Tracker" (`tracker.url`) | One row per person; Runs tab per day | **The single place for the whole funnel** |
| Readout | `weekly-review` (Mondays) | Reply rate, positives, signups, demos by format, template, tier, audience | The weekly table, logged to Learnings |

**Daily loop:**
1. Claude drafts into the sheet; the user approves (each T1, the T2 batch).
2. The add-on sends the approved rows from Gmail inside the window, at most the ramp's number for the day.
3. Replies: the add-on marks them (or label the thread `Outbound/Replied` in Gmail); `reply-handling` classifies them.
4. End of day: `tracker-sync` fills clicks, signups and demos by ID and stops anyone who must stop.
5. Monday: `weekly-review` reads the sheet.

**Without an add-on (plain Gmail):** the user sends each approved email from Gmail with **Schedule send** at the recipient's 9 AM to 2 PM; follow-ups go out by hand from the sheet's `Next send`, skipping anyone marked Replied. There's no open rate; reply rate comes from the sheet. This works for weeks 1 to 2 (10 a day) but not at 50+ a day.

**Quick answers:**
- *"Where's my open and reply rate?"* In the sheet (the add-on writes them), and in the weekly review by format.
- *"Who signed up or booked?"* The sheet.

Claude can't open Gmail or Google Sheets from here yet. Until a connector is set up, the user exports the sheet as CSV into `data/email-tracker/`, and Claude syncs and reviews from there.
