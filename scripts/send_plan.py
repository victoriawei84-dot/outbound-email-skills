#!/usr/bin/env python3
"""Daily send budget from inbox warmup state (the sending-guardrails skill's limits, as code).

Usage:
    python3 scripts/send_plan.py INBOXES.csv [--today YYYY-MM-DD] [--leads N] [--cap 25]

INBOXES.csv columns: inbox, domain, warmup_start (YYYY-MM-DD), status (active|paused|burned)
Prints today's allowed new cold sends per inbox, the total, and how long N leads take
through a 3-email sequence (E1, E2, breakup). Standard library only.
"""
import csv
import math
import sys
from datetime import date, datetime

# ramp: (min days since warmup start, max cold sends/day)
RAMP = [(0, 0), (14, 5), (21, 10), (28, 20), (35, None)]  # None = full cap
MAX_INBOXES_PER_DOMAIN = 2
STEPS = 3
FIRST_TOUCH_SHARE = 0.4  # keep ~40% of daily volume for new E1s, the rest for follow-ups


def allowed(days, cap):
    out = 0
    for min_days, limit in RAMP:
        if days >= min_days:
            out = cap if limit is None else min(limit, cap)
    return out


def main(argv):
    args, today, leads, cap = [], date.today(), None, 25
    it = iter(argv)
    for a in it:
        if a == "--today":
            today = datetime.strptime(next(it), "%Y-%m-%d").date()
        elif a == "--leads":
            leads = int(next(it))
        elif a == "--cap":
            cap = min(int(next(it)), 30)  # hard ceiling: never above 30/inbox/day
        else:
            args.append(a)
    if not args:
        print(__doc__)
        return 1
    per_domain, total, rows = {}, 0, []
    with open(args[0], newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            per_domain[r["domain"]] = per_domain.get(r["domain"], 0) + 1
            start = datetime.strptime(r["warmup_start"], "%Y-%m-%d").date()
            days = (today - start).days
            n = allowed(days, cap) if r.get("status", "active").strip().lower() == "active" else 0
            rows.append((r["inbox"], days, r.get("status", "active"), n))
            total += n
    print(f"{'inbox':38} {'warmup days':>11} {'status':>8} {'cold/day':>8}")
    for inbox, days, status, n in rows:
        print(f"{inbox:38} {days:>11} {status:>8} {n:>8}")
    sending = sum(1 for _, _, _, n in rows if n > 0)
    new_leads = min(int(total * FIRST_TOUCH_SHARE), sending * 10)  # inbox-set ceiling: inboxes x 10
    print(f"\nTotal cold sends allowed today: {total}  (set new leads/day to: {new_leads}; inbox-set ceiling {sending} x 10)")
    for d, c in per_domain.items():
        if c > MAX_INBOXES_PER_DOMAIN:
            print(f"WARNING: {d} has {c} inboxes; max is {MAX_INBOXES_PER_DOMAIN}")
    if leads and total:
        days_needed = math.ceil(leads * STEPS / total)
        print(f"{leads} leads x {STEPS} steps = {leads * STEPS} sends -> ~{days_needed} sending days at today's capacity")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
