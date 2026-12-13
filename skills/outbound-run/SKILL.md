---
name: outbound-run
description: Start here. Orchestrates the whole Constants outbound workflow end to end (source, dedupe and enrich, segment, write, send within guardrails, handle replies, update Notion, weekly review) and tells you which step to run next. Use when someone says "run outbound", "start a new batch", "what should I do today in outbound", or invokes /outbound-run.
---

# Outbound run (orchestrator)

This skill doesn't do the work itself. It checks where things stand and runs the right step skill, in order, stopping for a human at the gates.

## 0. Pre-checks (every run)
1. Read `config/outbound.config.yaml`. If `demo.booking_link`, `demo.host_name`, `sender.name` or `sender.physical_address` is still `TODO`, **stop before any copy or sending step** and ask for it. Sourcing and scoring can still run.
2. Run `scripts/send_plan.py inboxes.csv`. If no inbox is `active` and past warmup, sending steps are off. Say how many days until the first inbox clears warmup.
3. Read the latest Weekly review row and carry over any open decision.

## 1. Pick the mode

| The user says / the situation | Run |
|---|---|
| "new batch", or the T1+T2 queue has fewer than 3 days of work | full pipeline: steps 2–7 |
| "what's today", or a weekday morning | the daily rhythm (below) |
| "LinkedIn", or who accepted | `linkedin-outreach` |
| a pasted reply, or "handle replies" | `reply-handling` → `tracker-sync` |
| Monday, or "what's working" | `weekly-review` |
| emails landing in spam, or bounces spiking | `sending-guardrails`, pause triggers first |

## 2–7. Full pipeline (each step is its own skill; read it before running it)

| # | Skill | Human gate after it |
|---|---|---|
| 2 | `source-prospects`: the daily Constants signal run (searches, evidence check, work emails, rows into Notion) + per-signal monitoring | Glance at the signal report; a signal with 0 new for 7 runs gets retuned |
| 3 | `dedupe-enrich`: `dedupe.py`, then the email waterfall and verification | — |
| 4 | `segment-and-prioritize`: `score.py`, then write rows to Email (and LinkedIn for T1/T2) as `Qualified` | Glance at the T1 list and its reasons |
| 5 | `write-outreach`: a personalized E1 for every person; T1 also gets a brief; T2/T3 go into V1–V4 tests | **You review, edit and send each T1** · T2 and T3: **you approve the batch launch** (no per-email review) |
| 6 | `sending-guardrails`: pre-flight checklist, `send_plan.py` budget, staged launch | **The human launches** the test in the sending tool |
| 7 | `tracker-sync`: rows → `Queued` / `In sequence` | — |

Never skip a gate, and never send on the user's behalf without an explicit go-ahead for that test.

## Daily rhythm (about 90 minutes of human time)
1. **Health (5 min):** inbox stats → apply the pause rules → `send_plan.py` for today's budget.
2. **Replies (3× a day):** `reply-handling`. Positives first, answered within 30 minutes.
3. **T1 queue:** open the Notion view "T1 review queue", edit today's 10–15 drafts and send them. Tool-recommendation askers first.
4. **Launch approvals:** any T2/T3 batch waiting for launch. Read the summary and samples, then approve.
5. **LinkedIn (15–20 min):** `linkedin-outreach`. Tell Claude who accepted, review each Track A message, approve the Track B batch, then send everything by hand from the send sheet (15 invites a day at most).
6. **End of day:** `tracker-sync` reconcile.

## Output of every run
A short status covering what ran, the counts, what's waiting on the human (approvals, T1 to write, replies to answer), anything paused, and the next step.
