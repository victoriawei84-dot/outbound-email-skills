# Search queries (starting points; save what works in the Experiment row's `Source query`)

## Asking for a tool or stack: search these first (they go straight to T1)
People asking peers what to use are shopping right now. Capture the poster **and** everyone in the comments who says "following", "same question" or "we're looking too". Search the last 14 days; these go stale fast.

Recruiters:
- LinkedIn: `("best sourcing tool" OR "sourcing tools" OR "recruiting tech stack" OR "recruiting stack") AND (recommend OR "what do you use" OR "?")`
- LinkedIn: `("LinkedIn Recruiter" OR hireEZ OR SeekOut OR Juicebox OR Gem OR ContactOut) AND (alternative OR "worth it" OR switching)`
- X: `("best sourcing tool" OR "recruiting tech stack" OR "what sourcing tool") -is:retweet lang:en`
- Reddit r/recruiting, r/RecruitmentAgencies: `best sourcing tool`, `tech stack`, `what do you use for sourcing`, `alternative to LinkedIn Recruiter`

BD:
- LinkedIn: `("best prospecting tool" OR "sales tech stack" OR "GTM stack" OR "outbound stack") AND (recommend OR "what do you use" OR "?")`
- LinkedIn: `(ZoomInfo OR Apollo OR Lusha OR Clay OR "Seamless.ai") AND (alternative OR "worth it" OR switching OR "vs")`
- X: `("ZoomInfo alternative" OR "Apollo alternative" OR "best lead database" OR "sales tech stack") -is:retweet lang:en`
- Reddit r/sales, r/salesdevelopment, r/SaaS: `best tool for finding emails`, `ZoomInfo alternative`, `what's your outbound stack`

Record the question verbatim in `signal` (scoring reads it) and the post link in `signal_link`.

## LinkedIn posts (content search, last 30 days)
Recruiters:
- `"sourcing" AND ("tool" OR "recommendations") AND (recruiter OR recruiting)`
- `"boolean search" AND (hate OR tired OR "hours")`
- `"LinkedIn Recruiter" AND (expensive OR price OR alternative)`
- `"InMail" AND ("response rate" OR "no replies")`
- `"hard to find" AND (engineers OR candidates) AND hiring`

BD:
- `"list building" AND (hours OR manual OR painful)`
- `("bad data" OR "stale data" OR bounced) AND (prospecting OR outbound)`
- `(ZoomInfo OR Apollo OR Lusha) AND (expensive OR alternative OR accuracy)`
- `"finding decision makers" OR "who to target"`

## X (Twitter) advanced search
- `(sourcing OR "boolean") (recruiter OR recruiting) (tool OR help) -is:retweet lang:en`
- `("zoominfo" OR "apollo.io") (bounced OR outdated OR "bad data") -is:retweet`
- `"any recommendations" (recruiting tool OR sourcing tool OR lead list) -is:retweet`

## Reddit
- r/recruiting, r/RecruitmentAgencies, r/humanresources: `sourcing tool`, `LinkedIn Recruiter alternative`, `hireEZ`, `SeekOut`, `contact info candidates`
- r/sales, r/salesdevelopment, r/startups: `ZoomInfo alternative`, `Apollo data accuracy`, `bounced emails list`, `build lead list`

## Competitor content to mine for engagers
- Company pages and founders/execs of: LinkedIn Talent Solutions, hireEZ, SeekOut, Juicebox, Gem, ContactOut, Apollo, ZoomInfo, Lusha, Seamless.ai, RocketReach, Clay.
- Category voices: recruiting and sourcing trainers, outbound/cold email creators (see the README credits). Prefer posts that ask a question; their commenters state their situation.

## Review sites
- G2 and Capterra pages for each competitor → filter 1–3 stars → last 180 days → reviewer title contains recruit/talent/sourc (Recruiter) or sales/business development/partnership/SDR/BDR (BD).
- Keep complaints Constants solves: data accuracy, outdated contacts, cost per seat, search quality, slow or clunky search.

## Lookalike filters (Constants / Prospeo / Apollo)
- Recruiter: titles from config, company size 11–1000, US, **and** (5+ open jobs OR a job open 60+ days OR funding in the last 180 days), OR agency recruiters of any size.
- BD: titles from config, company size 11–1000, US, **and** (started role in the last 90 days OR company hiring SDR/BDR OR funding in the last 180 days).
