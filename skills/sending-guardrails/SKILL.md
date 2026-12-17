---
name: sending-guardrails
description: The deliverability, volume and compliance rules every send must pass. Two inboxes, 9 AM to 2 PM in the recipient's time zone on weekdays, a ramp of at most 10 emails a day for the first two weeks up to the safe ceiling, auto-stop on reply, decline, signup or booked demo, pause triggers, content rules and the legal footer. Use before approving or scaling any batch, when planning daily volume, when emails land in spam, or when someone asks how many emails we can safely send.
---

# Sending guardrails

## Follow-up and breakup email tracking

In Email contact list use Follow-up time (with timezone) and Follow-up status for E2, and Breakup email time (with timezone) and Breakup email status for E3. After verifying the Gmail queue, record Scheduled and the scheduled time. Once Gmail confirms the send, record Sent and the actual send time. On a reply or confirmed booking, cancel affected pending emails and record Cancelled — reply or Cancelled — booked with the cancellation time after checking that the queued message was removed. For a planned email that was never queued, record cancellation when the step is suppressed. Leave sent steps intact. If Gmail cancellation fails, keep the scheduled state and log the issue. Use timezone-aware timestamps and update the matching step only.

## Pre-send demo check

Only when an approved daily batch is ready to send or schedule, immediately before handing it to Gmail, read the shared Constants Demo calendar under victoria@constants.io and reconcile new bookings, reschedules and explicit cancellations against Email contact list by event ID and verified attendee email. Use that check for the day’s first emails and follow-ups. Record confirmed bookings, stop the sequence and cancel confirmed pending follow-ups in the assigned Gmail inbox. Verify cancellation; flag any still scheduled. If the calendar cannot be read, hold scheduling until checked. Skip calendar reads on non-sending days and during click sync. Keep this check silent; record outcomes in the tracker without a separate notification. A missing event is not proof of cancellation.

## Current operating rule

Before assigning times, read queued sends in both Gmail Scheduled folders and the shared email contact tab. Build one timeline across both inboxes, converting every time to UTC for collision checks. For each message choose a different minute, distribute sends over each recipient’s local weekday 09:00–14:00 window, and keep at least the configured minimum gap (3 minutes) from every reserved send in either direction across both inboxes. Vary the intervals. Reserve each slot before assigning the next; on retry reuse a verified existing reservation. If the window is full, use the next eligible weekday. Store the exact timezone-aware time per contact and confirm it in Gmail Scheduled.

For approved messages use Gmail Schedule send within the existing recipient-local weekday window, converting to the timezone displayed by Gmail. Reconcile replies, opt-outs and bookings across both inboxes first. Check the Scheduled folder for an existing copy before scheduling; verify recipient, date/time and mailbox there afterward, then record Scheduled and the timestamp in Email contact list. Mark Sent only after the message appears in Sent. Cancel any queued follow-up for a reply, opt-out or booking. If scheduling is unavailable, retain the draft and report it.


For draft generation, follow the current write-outreach two-arm rule over older examples. After Artur’s signature include the product link, configured postal address and a reply-to-opt-out line. Check A/B product and booking links.


## Constants workspace

Use only the Constants Outbound workspace under victoria@constants.io for Constants outreach. Before the first operation in each session and after any account, workspace, or connection change, verify the active workspace on the same access route. In the sidebar, check the account and selected workspace name. For MCP, use a read-only workspace identity check or compare distinctive saved lists with the verified dashboard (previously Princeton headhunters and Outbound). If the connector shows only R-S1 or its workspace is ambiguous, use the verified sidebar instead. If neither route can be verified, pause Constants operations. Credit balances and list counts change and are not identifiers.


These rules aren't optional, and no outreach goal overrides them. A burned domain costs more time than any batch saves. When a rule and a request conflict, follow the rule and say so.

## Direct Gmail pre-send check

Before each first email or follow-up, review new replies in both sender inboxes. If either inbox cannot be checked, hold the send. Record opt-out replies from either inbox in the shared local `data/do_not_contact.csv` (columns `email,domain`). Enter the address for a personal opt-out. Enter a domain-only row for an explicit company-wide request. Reconcile existing tracker opt-outs before first use. If replies or the tracker have not been reconciled, hold the send.

Run `python3 scripts/dedupe.py eligible.csv queued.csv` from the repository with the current recipients, including previously drafted follow-ups. Only send recipients from the freshly generated eligible file, with the footer in config. Use the approved Gmail scheduling procedure above.

## 1. Infrastructure (once, then weekly)
- **Never send cold email from `constants.io`.** Use lookalike domains whose root redirects to constants.io. Inbox 1 is `arturf@tryconstants.io` (Google Workspace).
- **2 inboxes** (config `sending.inboxes`), at most 2 per domain, both in Artur's name.
- **SPF, DKIM and DMARC** pass on every sending domain (`dig TXT domain`, `dig TXT _dmarc.domain`).
- **Warmup:** 14+ days before the first cold email, and warmup keeps running for the inbox's whole life.
- Send through the authorized Gmail mailbox after the direct Gmail pre-send check.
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
| Demo booked | The sequence | Silent pre-send calendar check above |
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
Both groups place “Constants People Search” under Artur’s title with the direct People Search URL tagged with the tracker contact ID. A invites a reply. B adds a direct Cal.com link in its CTA. Neither includes a sign-in or trial link. Balance assignments within audience and sender; keep each assignment on retry.
- **No identical bodies:** formats rotate, wordings rotate, and every E1 has a personal first line. No single body text more than once a day.
- **Subjects:** sentence case, clear about what the email is, never the same subject twice in a day, never a bare company name; no "free", `$ % !`, numbers, first names, fake "re:" (rules in `write-outreach/references/copy-rules.md`). "Free to try" appears once in the body only.
- No unfilled merge fields: a row with a missing required variable is skipped.
- **No em dashes.**

## 7. Legal (not legal advice)
- **CAN-SPAM (US):** truthful From name (Artur), a non-deceptive subject, the **physical address** in the footer (`sender.physical_address`; a PO box or virtual mailbox works), and opt-out requests honored the same day (the law allows 10 business days).
- **Canada (CASL):** skip until reviewed. **EU/UK:** held.
- Every email ends with the sender's name, company, address and `sender.opt_out_line` (the sending tool adds the footer).

## 8. Pre-flight (before every batch)
- [ ] DNS passes; no blacklist hits; both inboxes 14+ days warm
- [ ] Today's ramp limit from `send_plan.py`; window 9–2 recipient time, weekdays
- [ ] Emails verified within 30 days; no Invalid; catch-alls in their own small batch
- [ ] Deduped against the email tracker, Artur's tracker, the CRM sheet, users and do-not-contact
- [ ] Formats rotated; no identical bodies; Both have a signature People Search link, and B has a direct Cal.com booking CTA; signature has Artur's full name and title
- [ ] Stop on reply on; demo-booked and signup stops wired (or the daily check scheduled)
- [ ] Verify the footer (physical address) and shared suppression check.
- [ ] The user approved this batch (T2) or each email (T1) in chat

## 9. Direct Gmail tracking

Record the sender, contact ID and Gmail thread ID after each confirmed send. Reconcile the sent thread before retrying an uncertain send. Review both inboxes for human replies, bounces and opt-outs before any follow-up. Use the shared suppression file described above.

Leave opens unknown. Record a trial visit only from an observed PostHog landing-page event with the contact's r parameter. Record a demo visit only from an instrumented booking page or first-party redirect event. Adding utm_content to an external booking link alone cannot measure visits. Leave demo visits unknown until the event is available. Count distinct contacts; forwarded links and scanners can generate visits. Confirm bookings from calendar records, matching the contact ID or manually reconciling attendee email and thread. Count a reschedule once and track cancellations separately.
