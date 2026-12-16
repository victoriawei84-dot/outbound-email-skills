---
name: reply-handling
description: Classify every reply to Constants cold email, stop the sequence the moment someone replies, declines, books or signs up, answer positives fast with a live run or the booking link, and keep the tracker and the do-not-contact list current. Use when replies come in, when someone pastes a prospect's reply, or during the daily inbox sweep.
---

# Reply handling

## Follow-up and breakup email tracking

In Email contact list use Follow-up time (with timezone) and Follow-up status for E2, and Breakup email time (with timezone) and Breakup email status for E3. After verifying the Gmail queue, record Scheduled and the scheduled time. Once Gmail confirms the send, record Sent and the actual send time. On a reply or confirmed booking, cancel affected pending emails and record Cancelled — reply or Cancelled — booked with the cancellation time after checking that the queued message was removed. For a planned email that was never queued, record cancellation when the step is suppressed. Leave sent steps intact. If Gmail cancellation fails, keep the scheduled state and log the issue. Use timezone-aware timestamps and update the matching step only.

## Current direct Gmail workflow

Apply the direct Gmail pre-send check and tracking rules in sending-guardrails. Use the configured physical-address footer on every email. Record opens as unknown. Keep trial visits, demo-link visits and confirmed bookings separate; missing telemetry stays unknown. Report unique booked demos per 100 sent and show the underlying counts. Apply these rules whenever legacy examples assume an add-on.

## Constants workspace

Use only the Constants Outbound workspace under victoria@constants.io for Constants outreach. Before the first operation in each session and after any account, workspace, or connection change, verify the active workspace on the same access route. In the sidebar, check the account and selected workspace name. For MCP, use a read-only workspace identity check or compare distinctive saved lists with the verified dashboard (previously Princeton headhunters and Outbound). If the connector shows only R-S1 or its workspace is ambiguous, use the verified sidebar instead. If neither route can be verified, pause Constants operations. Credit balances and list counts change and are not identifiers.


**Any reply stops that person's sequence** (and everyone else's at their company). The sending tool does it on reply; this skill makes sure the tracker and the do-not-contact list match, and drafts the answer.

Replies go out from Artur's account in the first person. Claude drafts; **a person reads each reply before it's sent**. Anything only Artur can decide (pricing, partnerships, anything legal, a call he hasn't agreed to) goes to him with a suggested answer.

## Classify
**Rule: any negative reply, or any request to stop, goes on the do-not-contact list the same day** (`data/do_not_contact.csv` and the tracker), and every sequence for that person stops: email and LinkedIn. This covers declines, "not interested", "stop", "remove me", annoyed or hostile replies, and a bare "not right now" with no later date. Only a "not now" where they name a later time ("try me next quarter") stays off the list.

| Reply type | What it looks like | Response | Tracker |
|---|---|---|---|
| **Positive** | "Sure", "how does it work?", "I'll try it", sends a role | Within 30 minutes in work hours. If they sent a role: offer to run it live, 2 times + the booking link. If they said they'll try it: one line on how to start (describe who you need in a sentence), no repeat of the link or credits | Status `Replied`, Reply type `Positive` → `Demo booked` when it's on the calendar |
| **Question** | "How is this different from X?", "are they actively looking?" | Answer briefly from config facts only. If results would answer it better than words, offer to show it live | `Replied`, `Question` |
| **Not now** | They name a later time: "maybe next quarter" | Thank them; no pitch | `Not now`, Next send = their date. A "not now" with no time is a Decline |
| **Decline / negative** | "Not interested", "we're all good", "not right now", any negative reply | One polite line, no counter-pitch | `Declined`, do-not-contact the same day |
| **Wrong person** | "Talk to Y" | Thank them; ask for the right person; new row "referred by …" | `Declined` (+ new row) |
| **Out of office** | Auto-reply | No reply; pause until back + 1 business day | `OOO`, Next send = return + 1 |
| **Stop / hostile** | "Remove me", "stop emailing", "spam" | Stop everywhere the same day; one short confirmation, or none | `Do not contact`, do-not-contact list (person; domain if they ask for the company) |
| **Bounce** | Mailer-daemon | — | `Bounced`, do-not-contact; counts toward the pause rules |

## Rules
- Answer what they asked first, then one next step. Shorter than the original email. No em dashes.
- Never promise a result for their role. "We can run it live together" is the offer.
- Say plainly it's a tool they run themselves if they sound like they expect a service.
- **Competitor mentions:** "Makes sense. Where it tends to differ is {config better_than}. Happy to show you side by side." Then stop.
- **"Are they actively looking?"** (recruiters): answer by showing results with that filter, not by explaining.
- Don't repeat the credits or the link once they're in the thread.

## From yes to a held live run
1. **Book:** 2 specific times + `demo.booking_link`. Once booked: Status `Demo booked`, Demo date. The sequence is already stopped.
2. **Prep (day before):** if they sent the role, run it in Constants (with the user's OK, it spends credits) so Artur opens with their results.
3. **After:** held → `Demo held`, next step in Notes. No-show → one "want to grab another time?" with the link, one more try 3 days later, then stop.

## Signups
When a signup is matched to the row (`r=` code or name/email): Status `Signed up`, the sequence stops, and the next business day they get the one welcome note (`write-outreach/references/templates.md`).

## After every reply
Update the row (`tracker-sync`): Status, Reply type, Reply date, the reply (2 sentences at most) and the answer sent. Credit the result to the row's Template and Format (the E1 that earned it), even if they replied to E3.
