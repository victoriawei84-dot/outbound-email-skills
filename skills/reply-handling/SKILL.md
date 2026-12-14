---
name: reply-handling
description: Classify every reply to outbound email or LinkedIn, turn positives into demos booked on the CPO's calendar, handle no-shows, and update the prospect's status and the do-not-contact list. Use when replies come in, when someone pastes a prospect's reply, or during the daily inbox sweep.
---

# Reply handling

The goal of every positive reply is **a demo on the CPO's calendar**. Positive replies get an answer fast, in a human voice, with a way to book. Replies go out from the CPO's account in the first person ("Happy to, I'll show you how it works"). Negative ones get a clean, polite exit.

## Classify

| Reply type | What it looks like | Response | Tracker update |
|---|---|---|---|
| **Positive** | "Sure", "send it", "how does it work?", asks for access | **A person replies within 30 minutes during work hours.** Offer 2 specific times from the CPO's calendar **and** the booking link. If they answered the Question template (how they source or build lists today), thank them and say the demo will show how that would look in Constants, with the same times and link. We can run a search live together, but never promise a result for their role. | `Replied`, Reply type `Positive` → `Demo booked` when it's on the calendar |
| **Question** | "How is this different from X?", "where's the data from?" | Answer in 2–3 sentences using only facts from config, then offer the demo: "easiest to see on your own search, 20 min?" + 2 times | `Replied`, `Question` |
| **Not now** | "Maybe next quarter", "no budget" | Thank them, set a date to check back, and don't pitch again | `Finished no reply`, Next touch +90 days, `Not now` |
| **Negative** | "Not interested", "we use X and like it" | One polite line, no argument, no counter-pitch | `Disqualified`, `Negative` |
| **Wrong person** | "Talk to Y", "I don't handle this" | Thank them and ask for the right person; add that person as a new row, sourced from the referral | `Disqualified` (+ new row with Notes "referred by …") |
| **Out of office** | Auto-reply | Don't reply. Pause the sequence until their return date + 1 business day. | stays `In sequence`, `OOO`, Next touch = return + 1 |
| **Unsubscribe / hostile** | "Remove me", "stop", "spam" | Stop **everywhere** the same day; one short confirmation, or none if hostile | `Unsubscribed`, add to do-not-contact (person, and domain if they ask) |
| **Bounce** | Mailer-daemon | No reply | `Bounced`, add to do-not-contact; count toward the 3% pause rule |

## Response rules

- **Write positive and question replies by hand.** Claude can draft, but a person reads and edits each one before it goes out, and the reply is shorter than the original email.
- Answer what they asked first. Then give one next step: the link, the list, or two times to meet.
- Only claim what `product.proof_points` and `product.differentiators` support. If we don't know, say we'll check.
- **Price questions:** give the real number from config, or say exactly what the trial includes. Don't dodge.
- Handle **competitor mentions** with respect: "Makes sense. Where Constants tends to differ is {differentiator}. Happy to show you how it compares." Then stop.
- **Objection patterns** (use the facts in config, not invented ones):
  - *"We already have LinkedIn Recruiter / Apollo"* → offer a 20-minute look at how it compares; no need to switch to try it.
  - *"Data accuracy?"* → explain where the data comes from and that emails are verified; offer to show how it works in a demo.
  - *"Too busy"* → offer to do the first search for them and send the results.

## From yes to a held demo
1. **Book:** two specific times + the booking link (tagged with the row's batch and template). Once booked, set Status `Demo booked` and the demo date in `Next touch`.
2. **Prep (day before):** run their actual search (open role or ICP) in Constants and put the result count and top 5 in the calendar invite notes, so the CPO opens with *their* results.
3. **Reminder:** one short email the morning of the demo, with the time and what they'll see.
4. **After:** held → Status `Demo held`, with next step in Notes (trial, proposal, paid). No-show → Status `No-show`, a same-day "want to grab another time?" with the link, one more try 3 days later, then stop.

## After handling

- Update the tracker row (`tracker-sync`): Status, Reply type, Last touch, Next touch, and a one-line note.
- Remove the person from every other active sequence, whatever the reply was.
- Credit the demo to the row's Batch and Template (the email that earned it), even if they replied to step 3. `weekly-review` counts it.
