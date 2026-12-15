#!/usr/bin/env python3
"""Merge prospect CSVs from any source into one deduplicated master list.

Usage:
    python3 scripts/dedupe.py OUT.csv "IN1.csv=A - Social post" "IN2.csv=C - Competitor review" ... [--dnc do_not_contact.csv] [--existing email_tracker.csv --existing linkedin_tracker.csv --existing crm.csv --existing users.csv]

Each input CSV may use loose column names (see ALIASES). Rows are matched on,
in priority order: LinkedIn URL, work email, first+last name + company domain, then
first+last name + normalized company name. Label each input with its source after "="
(A - Social post, A - Competitor engager, B - Lookalike, C - Competitor review); the
scoring script reads those labels.
Matching rows are merged: non-empty values win, `source` and `signal` are unioned.
Rows that hit the do-not-contact list or already exist in the tracker are written
to a separate *_removed.csv with the reason, never silently dropped.

Standard library only.
"""
import csv
import re
import sys
from pathlib import Path

FIELDS = [
    "name", "first_name", "last_name", "title", "company", "company_domain",
    "persona", "linkedin_url", "email", "location", "country", "timezone",
    "source", "signal", "signal_link", "signal_date", "competitor", "constants_search", "notes",
]

ALIASES = {
    "name": ["full_name", "full name", "person", "contact"],
    "first_name": ["first", "firstname", "first name", "given_name"],
    "last_name": ["last", "lastname", "last name", "surname", "family_name"],
    "title": ["job_title", "job title", "headline", "position", "role"],
    "company": ["company_name", "organization", "org", "employer", "account"],
    "company_domain": ["domain", "website", "company_website", "company url"],
    "linkedin_url": ["linkedin", "linkedin profile", "profile_url", "li_url", "linkedin_profile_url"],
    "email": ["work_email", "email_address", "e-mail", "business_email"],
    "location": ["city", "metro", "region"],
    "signal": ["post", "post_text", "review", "review_text", "comment", "trigger"],
    "signal_link": ["post_url", "review_url", "url", "link"],
    "signal_date": ["post_date", "review_date", "date", "posted_at"],
    "competitor": ["vendor", "product_reviewed", "tool"],
    "source": ["lead_source", "list"],
}

PERSONAL_DOMAINS = {
    "gmail.com", "googlemail.com", "yahoo.com", "hotmail.com", "outlook.com",
    "live.com", "icloud.com", "me.com", "aol.com", "proton.me", "protonmail.com",
    "gmx.com", "mail.com", "yandex.com", "qq.com", "163.com",
}


def _k(h):
    return re.sub(r"[\s\-]+", "_", (h or "").strip().lower())


def norm_header(h):
    h = _k(h)
    for canon, alts in ALIASES.items():
        if h == canon or h in {_k(a) for a in alts}:
            return canon
    return h if h in FIELDS else None


def norm_linkedin(url):
    url = (url or "").strip().lower()
    m = re.search(r"linkedin\.com/(in|pub)/([^/?#]+)", url)
    return f"linkedin.com/in/{m.group(2)}" if m else ""


def norm_domain(d):
    d = (d or "").strip().lower()
    d = re.sub(r"^https?://", "", d)
    d = re.sub(r"^www\.", "", d)
    return d.split("/")[0]


def norm_email(e):
    return (e or "").strip().lower()


def split_name(row):
    if row.get("name") and not (row.get("first_name") and row.get("last_name")):
        parts = row["name"].split()
        if parts:
            if not row.get("first_name"):
                row["first_name"] = parts[0]
            if len(parts) > 1 and not row.get("last_name"):
                row["last_name"] = parts[-1]
    if not row.get("name"):
        row["name"] = f"{row.get('first_name', '')} {row.get('last_name', '')}".strip()
    return row


def keys_for(row):
    keys = []
    li = norm_linkedin(row.get("linkedin_url"))
    if li:
        keys.append("li:" + li)
    em = norm_email(row.get("email"))
    if em:
        keys.append("em:" + em)
    fn = (row.get("first_name") or "").strip().lower()
    ln = (row.get("last_name") or "").strip().lower()
    dom = norm_domain(row.get("company_domain")) or (em.split("@")[1] if "@" in em else "")
    if fn and ln and dom:
        keys.append(f"nm:{fn}|{ln}|{dom}")
    co = re.sub(r"[^a-z0-9]", "", (row.get("company") or "").lower())
    co = re.sub(r"(inc|llc|ltd|corp|co|gmbh)$", "", co)
    if fn and ln and co:
        keys.append(f"nc:{fn}|{ln}|{co}")
    return keys


def read_rows(path, default_source):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        mapping = {h: norm_header(h) for h in reader.fieldnames or []}
        for raw in reader:
            row = {}
            for h, v in raw.items():
                canon = mapping.get(h)
                if canon and v and v.strip():
                    row[canon] = v.strip()
            if not row:
                continue
            row.setdefault("source", default_source)
            yield split_name(row)


def merge(a, b):
    for f in FIELDS:
        va, vb = a.get(f, ""), b.get(f, "")
        if f in ("source", "signal", "constants_search", "notes"):
            parts = [p for p in (va.split(" | ") if va else []) + (vb.split(" | ") if vb else []) if p]
            seen = []
            for p in parts:
                if p not in seen:
                    seen.append(p)
            a[f] = " | ".join(seen)
        elif not va and vb:
            a[f] = vb
    return a


def load_keyset(path):
    ks = set()
    if path and Path(path).exists():
        for row in read_rows(path, ""):
            ks.update(keys_for(row))
            em = norm_email(row.get("email"))
            if em and "@" in em:
                ks.add("dom:" + em.split("@")[1])  # allows domain-level DNC entries
        with open(path, newline="", encoding="utf-8-sig") as f:
            for raw in csv.DictReader(f):
                d = norm_domain(raw.get("domain") or raw.get("company_domain") or "")
                if d:
                    ks.add("dom:" + d)
    return ks


def main(argv):
    args, dnc, existing = [], None, []
    it = iter(argv)
    for a in it:
        if a == "--dnc":
            dnc = next(it)
        elif a == "--existing":
            existing.append(next(it))  # repeatable: email tracker, LinkedIn/X tracker, CRM, users
        else:
            args.append(a)
    if len(args) < 2:
        print(__doc__)
        return 1
    out, inputs = args[0], args[1:]
    # an input can carry its source label: "file.csv=A - Social post"

    records, index = [], {}
    total_in = 0
    for spec in inputs:
        p, _, label = spec.partition("=")
        for row in read_rows(p, label or Path(p).stem):
            total_in += 1
            ks = keys_for(row)
            hit = next((index[k] for k in ks if k in index), None)
            if hit is None:
                records.append(row)
                hit = len(records) - 1
            else:
                merge(records[hit], row)
            for k in keys_for(records[hit]):
                index[k] = hit

    dnc_keys = load_keyset(dnc)
    existing_sets = [(Path(e).stem, load_keyset(e)) for e in existing]
    kept, removed = [], []
    for r in records:
        ks = set(keys_for(r))
        em = norm_email(r.get("email"))
        dom = em.split("@")[1] if "@" in em else norm_domain(r.get("company_domain"))
        reason = ""
        if ks & dnc_keys or ("dom:" + dom) in dnc_keys:
            reason = "do-not-contact"
        elif any(ks & keys for _, keys in existing_sets):
            reason = "already in " + next(name for name, keys in existing_sets if ks & keys)
        elif dom in PERSONAL_DOMAINS:
            r["notes"] = (r.get("notes", "") + " | personal email removed").strip(" |")
            r["email"] = ""
        if reason:
            r["removed_reason"] = reason
            removed.append(r)
        else:
            kept.append(r)

    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(kept)
    if removed:
        rp = str(Path(out).with_name(Path(out).stem + "_removed.csv"))
        with open(rp, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS + ["removed_reason"], extrasaction="ignore")
            w.writeheader()
            w.writerows(removed)
    multi = sum(1 for r in kept if " | " in r.get("source", ""))
    print(f"rows in: {total_in} | unique people: {len(records)} | kept: {len(kept)} | removed: {len(removed)} | in 2+ sources: {multi}")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
