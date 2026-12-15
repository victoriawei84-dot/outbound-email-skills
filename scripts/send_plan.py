#!/usr/bin/env python3
"""Today's email limit from the ramp and inbox warmup (the sending-guardrails skill's limits, as code).

Usage:
    python3 scripts/send_plan.py INBOXES.csv [--first-send YYYY-MM-DD] [--today YYYY-MM-DD] [--leads N]

INBOXES.csv columns: inbox, domain, warmup_start (YYYY-MM-DD), status (active|paused|burned)
The ramp is per day across all inboxes, by week since the first cold send:
weeks 1-2: 10, weeks 3-4: 25, weeks 5-6: 50, week 7+: inboxes x 30.
An inbox sends nothing until it has 14 days of warmup. Standard library only.
"""
import csv
import math
import sys
from datetime import date, datetime

RAMP = [(0, 10), (14, 25), (28, 50)]  # (days since first send, max per day, all inboxes)
PER_INBOX_CEILING = 30
WARMUP_DAYS = 14
STEPS = 3  # E1, E2, E3
FIRST_TOUCH_SHARE = 0.4


def main(argv):
    args, today, first, leads = [], date.today(), None, None
    it = iter(argv)
    for a in it:
        if a == "--today":
            today = datetime.strptime(next(it), "%Y-%m-%d").date()
        elif a == "--first-send":
            first = datetime.strptime(next(it), "%Y-%m-%d").date()
        elif a == "--leads":
            leads = int(next(it))
        else:
            args.append(a)
    if not args:
        print(__doc__)
        return 1
    ready = []
    with open(args[0], newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            days = (today - datetime.strptime(r["warmup_start"], "%Y-%m-%d").date()).days
            ok = r.get("status", "active").strip().lower() == "active" and days >= WARMUP_DAYS
            print(f"{r['inbox']:38} warmup {days:>3} days  {'ready' if ok else 'not ready'}")
            if ok:
                ready.append(r["inbox"])
    if not ready:
        print("\nNo inbox is ready: 0 cold emails today.")
        return 0
    ceiling = len(ready) * PER_INBOX_CEILING
    if first is None or today < first:
        limit, week = RAMP[0][1], 1
    else:
        d = (today - first).days
        week = d // 7 + 1
        limit = ceiling
        for start, cap in RAMP:
            if d >= start:
                limit = cap
        if d >= 42:
            limit = ceiling
    limit = min(limit, ceiling)
    if today.weekday() >= 5:
        print("\nWeekend: no sends today.")
        return 0
    print(f"\nWeek {week} of sending. Max today: {limit} emails across {len(ready)} inboxes "
          f"(~{math.ceil(limit / len(ready))} each), 9 AM to 2 PM recipient time.")
    print(f"Follow-ups due today go first; new E1s fill the rest (in steady state about "
          f"{int(limit * FIRST_TOUCH_SHARE)} new E1s a day).")
    print("Step up next week only if bounces < 2%, no complaints, replies still coming in.")
    if leads:
        print(f"{leads} people x {STEPS} emails = {leads * STEPS} sends -> ~{math.ceil(leads * STEPS / limit)} sending days at today's limit")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
