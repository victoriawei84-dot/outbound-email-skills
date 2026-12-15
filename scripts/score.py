#!/usr/bin/env python3
"""Rank, tier and pick the template for email prospects (the segment-and-prioritize rules, as code).

Usage:
    python3 scripts/score.py IN.csv OUT.csv [--today YYYY-MM-DD]

Input columns (header names are case-insensitive; missing ones are treated as blank):
    persona (Recruiter|BD), title, company_size, country, email_status,
    princeton (Y/N, or any text starting with Y), signal_type, signal_date
    signal_type is one of: role, hiring, pain, competitor, new_role, funding, or blank.

Output adds: score, tier (T1|T2|Disqualified|Hold), template, score_reasons, hold_reason.
T1 = Princeton alumni or posted a role / hiring in the last 30 days (you review each).
T2 = everyone else who fits (you approve the batch; it sends automatically).
Rows are written in send order: tier, then recruiters before BD, then score.
Standard library only. Keep in step with skills/segment-and-prioritize/SKILL.md.
"""
import csv
import re
import sys
from datetime import date, datetime

POINTS = {"princeton": 40, "role": 40, "hiring": 30, "pain": 25, "competitor": 25,
          "new_role": 15, "funding": 15, "small_company": 15, "midsize_company": 5, "buyer_title": 10, "valid_email": 5}
ROLE_WINDOW_DAYS = 30
TOO_BIG = 1000  # small first; mid-size agencies like JetBridge are fine
TEMPLATE = {"role": "Hiring", "hiring": "Hiring", "pain": "Post", "competitor": "Competitor",
            "new_role": "New role", "funding": "Funding", "": "List only: Sourcing"}
ORDER = ["competitor", "pain", "role", "hiring", "new_role", "funding"]  # template priority if several
BUYER_TITLE = re.compile(r"\b(head|director|vp|vice president|chief|founder|co-founder|owner|partner|"
                         r"principal|lead|manager|recruiter|sourcer|talent|business development|partnerships|sales)\b", re.I)
DISQUALIFY_TITLE = re.compile(r"\b(student|intern|seeking|open to work|job seeker|retired)\b", re.I)
BUILDER_TITLE = re.compile(r"\b(software engineer|developer|gtm engineer|data engineer|ml engineer)\b", re.I)
HOLD = {"eu", "uk", "united kingdom", "germany", "france", "spain", "italy", "netherlands", "ireland",
        "sweden", "poland", "belgium", "austria", "denmark", "finland", "portugal"}


def g(row, k):
    return (row.get(k) or "").strip()


def to_int(s):
    m = re.search(r"\d+", s or "")
    return int(m.group()) if m else None


def days_since(s, today):
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%Y-%m-%dT%H:%M:%S"):
        try:
            return (today - datetime.strptime(s[:19], fmt).date()).days
        except ValueError:
            continue
    return None


def score(row, today):
    reasons, pts = [], 0
    title, persona = g(row, "title"), g(row, "persona") or "Recruiter"
    if DISQUALIFY_TITLE.search(title):
        return 0, "Disqualified", "", "student, intern or job seeker", ""
    if BUILDER_TITLE.search(title):
        return 0, "Disqualified", "", "builds own (engineer)", ""
    size = to_int(g(row, "company_size"))
    if size and size > TOO_BIG:
        return 0, "Disqualified", "", "too big", ""
    if g(row, "country").lower() in HOLD:
        return 0, "Hold", "", "", "EU/UK held"
    if g(row, "email_status").lower() == "invalid":
        return 0, "Disqualified", "", "invalid email", ""

    princeton = g(row, "princeton").lower().startswith("y")
    if princeton:
        pts += POINTS["princeton"]; reasons.append("Princeton +40")
    types = [t.strip() for t in g(row, "signal_type").lower().replace(";", ",").split(",") if t.strip()]
    age = days_since(g(row, "signal_date"), today) if g(row, "signal_date") else None
    recent_role = False
    for t in types:
        if t in POINTS:
            pts += POINTS[t]; reasons.append(f"{t} +{POINTS[t]}")
            if t in ("role", "hiring") and (age is not None and 0 <= age <= ROLE_WINDOW_DAYS):
                recent_role = True
    if size is not None and size <= 50:
        pts += POINTS["small_company"]; reasons.append("50 or fewer +15")
    elif size is not None and size <= 200:
        pts += POINTS["midsize_company"]; reasons.append("51 to 200 +5")
    if BUYER_TITLE.search(title):
        pts += POINTS["buyer_title"]; reasons.append("buyer title +10")
    if g(row, "email_status").lower() == "valid":
        pts += POINTS["valid_email"]; reasons.append("valid email +5")

    tier = "T1" if (princeton or recent_role) else "T2"
    picked = next((t for t in ORDER if t in types), "")
    return pts, tier, TEMPLATE[picked], "; ".join(reasons), ""


def main(argv):
    args, today = [], date.today()
    it = iter(argv)
    for a in it:
        if a == "--today":
            today = datetime.strptime(next(it), "%Y-%m-%d").date()
        else:
            args.append(a)
    if len(args) != 2:
        print(__doc__)
        return 1
    with open(args[0], newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = [{(k or "").strip().lower(): v for k, v in r.items()} for r in reader]
    out = []
    for r in rows:
        s, tier, tmpl, reasons, hold = score(r, today)
        r.update(score=s, tier=tier, template=tmpl, score_reasons=reasons, hold_reason=hold)
        out.append(r)
    rank = {"T1": 0, "T2": 1, "Hold": 2, "Disqualified": 3}
    out.sort(key=lambda r: (rank[r["tier"]], 0 if r.get("audience", "").lower() == "recent agency hiring" and r["tier"] == "T1" and g(r,"signal_link") and days_since(g(r,"signal_date"), today) in range(31) else 1, 0 if (r.get("persona") or "Recruiter") == "Recruiter" else 1, -r["score"]))
    fields = list(rows[0].keys()) if rows else []
    for k in ("score", "tier", "template", "score_reasons", "hold_reason"):
        if k not in fields:
            fields.append(k)
    with open(args[1], "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(out)
    counts = {}
    for r in out:
        counts[r["tier"]] = counts.get(r["tier"], 0) + 1
    print(" | ".join(f"{k}: {v}" for k, v in sorted(counts.items(), key=lambda kv: rank[kv[0]])))
    print(f"wrote {args[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
