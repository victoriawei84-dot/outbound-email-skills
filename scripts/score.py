#!/usr/bin/env python3
"""Score, tier and route prospects (the segment-and-prioritize skill's rubric, as code).

Usage:
    python3 scripts/score.py IN.csv OUT.csv [--today YYYY-MM-DD] [--size-min 11] [--size-max 1000]

Input: the deduplicated, enriched master list (see scripts/dedupe.py FIELDS) plus any of
these optional columns: email_status, company_size, open_roles, role_start_date,
funding_date, role_open_days, engagement_count, fit_override.

Output adds: fit_score, intent_points, fit_points, tier, route, score_reasons, hold_reason.
The rubric lives here and in skills/segment-and-prioritize/SKILL.md; keep them in step.
Standard library only.
"""
import csv
import re
import sys
from datetime import date, datetime

# ---------------- rubric (edit here, then update the SKILL.md table) ----------------
PAIN_WORDS = {
    "Recruiter": [
        "sourcing", "can't find", "cant find", "hard to find", "no candidates", "pipeline is dry",
        "outdated emails", "bounced", "inmail", "response rate", "linkedin recruiter", "too expensive",
        "boolean", "hours searching", "need a tool", "any recommendations", "alternative to",
        "hiring is hard", "talent shortage", "contact info",
    ],
    "BD": [
        "list building", "prospecting", "bad data", "stale data", "bounced", "wrong contacts",
        "outdated", "too expensive", "need leads", "finding decision makers", "decision-maker",
        "need a tool", "any recommendations", "alternative to", "zoominfo", "apollo", "lusha",
        "data quality", "pipeline", "tam",
    ],
}
BUYER_TITLE = re.compile(
    r"\b(head|director|vp|vice president|chief|founder|co-founder|owner|partner|principal|"
    r"lead|manager|talent acquisition|recruiting manager|agency|bd|business development|partnerships)\b",
    re.I,
)
DISQUALIFY_TITLE = re.compile(r"\b(student|intern|seeking|open to work|job seeker|retired)\b", re.I)
HOLD_COUNTRIES = {"eu", "european union", "uk", "united kingdom", "germany", "france", "spain",
                  "italy", "netherlands", "ireland", "sweden", "poland", "belgium", "austria",
                  "denmark", "finland", "portugal"}
COMPETITOR_DOMAINS = {"linkedin.com", "hireez.com", "seekout.com", "juicebox.ai", "gem.com",
                      "contactout.com", "apollo.io", "zoominfo.com", "lusha.com", "seamless.ai",
                      "rocketreach.co", "clay.com"}
# Asking peers which tool / stack to use = actively shopping. Strongest signal we have: +60 puts them in T1 on its own.
BUYING_ASK = re.compile(
    r"(best|good|favou?rite|recommended?)\s+(\w+\s+){0,3}(tool|tools|stack|software|platform|app|database|extension|vendor)"
    r"|tech stack|recruiting stack|sales stack|gtm stack|any (tool|tools|recommendations|recs)"
    r"|(can|could) (you|anyone) recommend|recommendations? for|what (tool|tools|software|platform|do you|are you) (use|using)"
    r"|alternatives? (to|for)|switching (from|off)|replace (our|my)\s+\w+|looking for an? (tool|platform|software)"
    r"|is (\w+\s+){1,2}worth (it|the money)",
    re.I,
)
T1_MIN, T2_MIN = 60, 30
# -------------------------------------------------------------------------------------


def parse_date(s):
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%Y/%m/%d", "%d %b %Y", "%b %d, %Y"):
        try:
            return datetime.strptime((s or "").strip(), fmt).date()
        except ValueError:
            pass
    return None


def to_int(s):
    m = re.search(r"\d+", (s or "").replace(",", ""))
    return int(m.group()) if m else None


def score(row, today, size_min, size_max):
    src = (row.get("source") or "").lower()
    sig = (row.get("signal") or "").lower()
    persona = row.get("persona") or ("Recruiter" if re.search(r"recruit|talent|sourc", row.get("title", ""), re.I) else "BD")
    row["persona"] = persona
    intent, fit, reasons, hold = 0, 0, [], ""

    # intent
    pain_hit = [w for w in PAIN_WORDS.get(persona, []) if w in sig]
    asking = BUYING_ASK.search(sig) if ("social" in src or "post" in src or "engager" in src) else None
    if asking:
        # replaces the post points below: one post, one set of points
        intent += 60; reasons.append(f"asked for a tool/stack recommendation ({asking.group(0).strip()})")
    elif "social" in src or "post" in src:
        if pain_hit:
            intent += 40; reasons.append(f"posted about pain ({pain_hit[0]})")
        else:
            intent += 15; reasons.append("posted on topic")
    if "review" in src:
        d = parse_date(row.get("signal_date"))
        if d and (today - d).days <= 180:
            intent += 40; reasons.append("recent competitor complaint")
        else:
            intent += 15; reasons.append("older/undated competitor complaint")
    if "engager" in src:
        intent += 15; reasons.append("engaged with competitor content")
        if (to_int(row.get("engagement_count")) or 0) >= 2:
            intent += 10; reasons.append("engaged with 2+ posts")
    if src.count("|") >= 1:
        intent += 10; reasons.append("in 2+ sources")

    # fit
    title = row.get("title") or ""
    if BUYER_TITLE.search(title):
        fit += 10; reasons.append("buyer title")
    roles = to_int(row.get("open_roles"))
    if persona == "Recruiter" and roles is not None and roles >= 5:
        fit += 15; reasons.append(f"{roles} open roles")
    open_days = to_int(row.get("role_open_days"))
    if persona == "Recruiter" and open_days is not None and open_days >= 60:
        fit += 10; reasons.append(f"role open {open_days}d (hard to fill)")
    start = parse_date(row.get("role_start_date"))
    if persona == "BD" and start and (today - start).days <= 90:
        fit += 15; reasons.append("new in role (<90d)")
    fund = parse_date(row.get("funding_date"))
    if fund and (today - fund).days <= 180:
        fit += 10; reasons.append("recent funding")
    size = to_int(row.get("company_size"))
    if size is not None and size_min <= size <= size_max:
        fit += 10; reasons.append("company size in range")

    es = (row.get("email_status") or "").strip().lower()
    if es == "valid":
        fit += 5

    total = min(intent + fit, 100)
    if row.get("fit_override"):
        total = to_int(row["fit_override"]) or total
        reasons.append("manual override")

    # disqualify / hold
    dom = (row.get("email") or "").split("@")[-1].lower() if "@" in (row.get("email") or "") else ""
    if DISQUALIFY_TITLE.search(title):
        hold = "disqualified: not a buyer"
    elif dom in COMPETITOR_DOMAINS or (row.get("company_domain") or "").lower() in COMPETITOR_DOMAINS:
        hold = "disqualified: works at a competitor"
    elif (row.get("country") or "").strip().lower() in HOLD_COUNTRIES:
        hold = "hold: EU/UK, needs GDPR decision"

    tier = "T1 Manual" if total >= T1_MIN else "T2 Assisted" if total >= T2_MIN else "T3 Automated"

    if hold:
        route = "none"
    elif es in ("invalid", "unknown", "none", ""):
        route = "LinkedIn only" if tier != "T3 Automated" else "park (no email)"
    elif es == "catch-all":
        route = {"T1 Manual": "manual email + LinkedIn (catch-all: watch bounce)",
                 "T2 Assisted": "assisted sequence, catch-all batch",
                 "T3 Automated": "catch-all batch (small, separate inbox)"}[tier]
    else:
        route = {"T1 Manual": "manual email + LinkedIn",
                 "T2 Assisted": "AI first line + 4-step sequence + LinkedIn connect",
                 "T3 Automated": "mass sequence (angle rotation + spintax)"}[tier]

    row.update(fit_score=total, intent_points=intent, fit_points=fit, tier=tier,
               route=route, score_reasons="; ".join(reasons), hold_reason=hold)
    return row


def main(argv):
    args, today, smin, smax = [], date.today(), 11, 1000
    it = iter(argv)
    for a in it:
        if a == "--today":
            today = parse_date(next(it)) or today
        elif a == "--size-min":
            smin = int(next(it))
        elif a == "--size-max":
            smax = int(next(it))
        else:
            args.append(a)
    if len(args) != 2:
        print(__doc__)
        return 1
    with open(args[0], newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = [score(r, today, smin, smax) for r in reader]
        fields = list(reader.fieldnames or [])
    extra = ["fit_score", "intent_points", "fit_points", "tier", "route", "score_reasons", "hold_reason"]
    fields += [e for e in extra if e not in fields]
    rows.sort(key=lambda r: (bool(r["hold_reason"]), -r["fit_score"]))
    with open(args[1], "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    counts = {}
    for r in rows:
        k = r["hold_reason"].split(":")[0] if r["hold_reason"] else r["tier"]
        counts[k] = counts.get(k, 0) + 1
    print(" | ".join(f"{k}: {v}" for k, v in sorted(counts.items())))
    print(f"wrote {args[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
