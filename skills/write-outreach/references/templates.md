# Email templates

One template per **signal**: what we know about the person decides which template they get. There are no versions to rotate (no V1–V3). Pick the template, fill it in, adjust the wording to the person, send.

Every claim comes from `config/outbound.config.yaml`, never from imagination. Every template must pass `copy-rules.md`.

## Which template
| What we know | Template | Usual tier | Signals (`source-prospects/references/signals.md`) |
|---|---|---|---|
| They asked which tool to use | **Ask** | T1 | R-S1, R-S12, B-S1, B-S7 |
| They posted about the pain (sourcing or prospecting is hard) | **Post** | T1/T2 | R-S3, R-S8, R-S9, R-S10, R-S13, B-S3, B-S10, B-S11 |
| They complained about or compared a competitor | **Competitor** | T1 | R-S2, R-S11, B-S2, B-S9 |
| New role or promotion | **New role** | T2 | R-S14, B-S5 |
| Company just raised | **Funding** | T2/T3 | R-S6, B-S6 |
| Company is hiring (open roles; BD: hiring SDRs) or growing fast, or is entering a new market | **Hiring** | T2/T3 | R-S4, R-S5, B-S4, B-S8, B-S12 |
| Nothing: a lead-gen list or a lookalike search, no research | **List only: Sourcing** or **List only: Use case** | T3 | R-S7, R-S15, R-S16, B-S13, any bought or exported list |

If two apply, use the stronger one, in this order: Ask, Competitor, Post, New role, Funding, Hiring, List only. Set it on the Notion row's `Template`. T1 rows can also be `Custom (T1)` when the draft doesn't fit any template.

## Subjects (one per template, plus a backup)
2–5 words, lowercase, no first name, no "quick question", no fake "re:". The first line of the email must pay off the subject. Rules and research: `copy-rules.md`.

| Template | Subject | Backup | Example, filled in |
|---|---|---|---|
| New role | `congrats on the new role` | `first 90 days?` | congrats on the new role |
| Funding | `congrats on the raise` | `hiring after the {{round}}?` | hiring after the series a? |
| Hiring (recruiter) | `hiring a {{open_role}}?` | `{{open_role}} search?` | hiring a backend engineer? |
| Hiring (BD) | `new SDRs?` · new market: `new market?` | `lists for the new reps?` | new SDRs? |
| Post | `your post on {{post_topic}}` | `{{post_topic}}?` | your post on sourcing |
| Competitor | `{{competitor}} alternative?` | `after {{competitor}}?` | seekout alternative? |
| Ask (T1) | `your {{tool_type}} question` | `on your {{tool_type}} question` | your sourcing tool question |
| List only: Sourcing | Recruiter `less time sourcing?` · BD `less time on lists?` | Recruiter `finding people faster?` · BD `lists still manual?` | less time sourcing? |
| List only: Use case | `{{use_case_subject}}` | (once the use case is in) | — |
| Custom (T1) | Written per person, same rules | | |

## Shape of every first email (E1)
Two short paragraphs, then the sign-off. 50–80 words.

1. **Them + what Constants is.** The signal line, the pain it usually brings, then the intro "I'm building Constants: you describe who you need in a sentence and get the people with contact info." (BD: "…and get the list with emails."), then "We can run a search live together and find some hidden gems."
2. **One short ask + the booking link.** "Open to a 20-minute call…?" or "Worth a 20-minute look?", then "Grab any time here: {{booking_link}}", the only link.

Then the sender's first name.

**Voice: first person.** Every email goes out from the CPO's own account, so the CPO is "I", never the CPO in the third person.

**Live search yes, promised results no.** The demo is 20 minutes where I show how Constants works and we run a search live together. We never promise a result for their role: no "I'll find your next {{open_role}}", "I'll build your list", "you keep the shortlist" or result counts. We haven't searched anything for them.

**Adjust, don't rebuild.** Change the wording so it fits the person (their exact role, their market, their words from the post). Keep the shape, the intro, the demo line and the booking line.

---

## New role
**When:** they started a new role or were promoted in the last 90 days.

Subject: `congrats on the new role`

*Recruiter*
> Hi {{first_name}},
>
> Congrats on the {{role_title}} role at {{company_name}}. The first months usually mean filling roles fast before there's a pipeline. I'm building Constants: you describe who you need in a sentence and get the people with contact info. We can run a search live together and find some hidden gems.
>
> Open to a 20-minute call while you're setting things up? Grab any time here: {{booking_link}}
>
> {{sender_first}}

*BD*
> Hi {{first_name}},
>
> Congrats on the {{role_title}} role at {{company_name}}. The first months usually mean building a target list from scratch. I'm building Constants: you describe who you need in a sentence and get the list with emails. We can run a search live together and find some hidden gems.
>
> Open to a 20-minute call while you're setting things up? Grab any time here: {{booking_link}}
>
> {{sender_first}}

## Funding
**When:** their company raised in the last 6 months.

Subject: `congrats on the raise`

*Recruiter*
> Hi {{first_name}},
>
> Saw {{company_name}} just closed its {{round}}. Growth usually means a lot of hiring at once, and sourcing becomes the bottleneck. I'm building Constants: you describe who you need in a sentence and get the people with contact info. We can run a search live together and find some hidden gems.
>
> Open to a 20-minute call as you scale the team? Grab any time here: {{booking_link}}
>
> {{sender_first}}

*BD*
> Hi {{first_name}},
>
> Saw {{company_name}} just closed its {{round}}. Growth usually means bigger pipeline targets before there's a list to work from. I'm building Constants: you describe who you need in a sentence and get the list with emails. We can run a search live together and find some hidden gems.
>
> Open to a 20-minute call as you scale outbound? Grab any time here: {{booking_link}}
>
> {{sender_first}}

## Hiring
**When:** recruiters: the company has open roles or is growing fast. BD: the company is hiring SDRs/BDRs, entering a new market, or looking for partners.

*Recruiter* · Subject: `hiring a {{open_role}}?`
> Hi {{first_name}},
>
> Saw {{company_name}} is hiring a {{open_role}}. Roles like that usually take hours of searching before the first good conversation. I'm building Constants: you describe who you need in a sentence and get the people with contact info. We can run a search live together and find some hidden gems.
>
> Open to a 20-minute call while the role is open? Grab any time here: {{booking_link}}
>
> {{sender_first}}

*BD* · Subject: `new SDRs?`
> Hi {{first_name}},
>
> Saw {{company_name}} is hiring SDRs. New reps usually spend their first weeks building lists instead of selling. I'm building Constants: you describe who you need in a sentence and get the list with emails. We can run a search live together and find some hidden gems.
>
> Open to a 20-minute call before they start? Grab any time here: {{booking_link}}
>
> {{sender_first}}

BD, new market: subject `new market?`, first line "Saw {{company_name}} is moving into {{new_market}}. A new market usually means a list you don't have yet."

## Post
**When:** they posted or commented about how hard sourcing or prospecting is. Mostly T1, so the user edits it.

Subject: `your post on {{post_topic}}`

> Hi {{first_name}},
>
> Your post about {{post_topic}} stuck with me, especially {{post_detail}}. I'm building Constants: you describe who you need in a sentence and get the people with contact info. We can run a search live together and find some hidden gems.
>
> Worth a 20-minute look? Grab any time here: {{booking_link}}
>
> {{sender_first}}

BD: "…and get the list with emails."

## Competitor
**When:** they complained about, compared or are trialing a competitor. Paraphrase it as something common in the market. **Never quote or point to their post or review.**

Subject: `{{competitor}} alternative?`

*Recruiter*
> Hi {{first_name}},
>
> A lot of recruiters say {{competitor}} {{pain_paraphrase}}. I'm building Constants: you describe who you need in a sentence and get the people with contact info. We can run a search live together and find some hidden gems.
>
> Worth a 20-minute look next to {{competitor}}? Grab any time here: {{booking_link}}
>
> {{sender_first}}

*BD*
> Hi {{first_name}},
>
> A lot of BD teams say contacts from {{competitor}} are stale by the time they send. I'm building Constants: you describe who you need in a sentence and get the list with emails. We can run a search live together and find some hidden gems.
>
> Worth a 20-minute look next to {{competitor}}? Grab any time here: {{booking_link}}
>
> {{sender_first}}

Add `{{differentiator}}` only when config has a true one.

## Ask (T1 only: they asked which tool to use)
Always drafted for the user to edit; never mass-sent. Answer first, Constants as one option among several; if Constants isn't a fit for what they asked, say so and stop.

**Public reply (comment on their post), 2–4 sentences:**
> Depends on {{the_thing_that_matters}}. For {{their_use_case}}: {{option_1}} if {{condition}}, {{option_2}} if {{condition}}. I'm building Constants for {{constants_fit}}, happy to show you how it works if that's useful.

**Email (day 0–1).** Subject: `your {{tool_type}} question`
> Hi {{first_name}},
>
> Saw you asking about {{their_question_paraphrased}}. Short answer from someone who builds in the space: {{one_honest_line}}. We can run a search live together and find some hidden gems, so you have one more option to compare.
>
> Worth a 20-minute look? Grab any time here: {{booking_link}}
>
> {{sender_first}}

## List only
**When:** no signal and nothing researched: a lead-gen export, a bought list, or a lookalike search. **Don't look anything up for these rows.** The first line is about their job, true for anyone in it, and makes no claim about them or their company.

There are two List only templates. Split a list-only batch between them, about half each, and set the row's `Template` to the one used, so `weekly-review` can compare them.

### List only: Sourcing
The problem everyone in the job has: finding the people takes too long.

*Recruiter* · Subject: `less time sourcing?`
> Hi {{first_name}},
>
> Sourcing is usually the slowest part of filling a role: hours of searching, then guessing at emails. I'm building Constants: you describe who you need in a sentence and get the people with contact info. We can run a search live together and find some hidden gems.
>
> Open to a 20-minute call to see it? Grab any time here: {{booking_link}}
>
> {{sender_first}}

*BD* · Subject: `less time on lists?`
> Hi {{first_name}},
>
> Building a prospect list usually means hours in a database, then emails that bounce. I'm building Constants: you describe who you need in a sentence and get the list with emails. We can run a search live together and find some hidden gems.
>
> Open to a 20-minute call to see it? Grab any time here: {{booking_link}}
>
> {{sender_first}}

Rotate the first line so a batch isn't identical (one per row):
- Recruiter: "Most of a recruiter's week seems to go into finding people, not talking to them." · "Good candidates are easy to describe and slow to find."
- BD: "Most of the time in outbound seems to go into deciding who to contact, not contacting them." · "A list of 50 real decision-makers usually takes longer to build than it should."

### List only: Use case (framework, not ready to send)
A different angle from Sourcing: it doesn't open on a pain. It opens on **one specific thing they could do with Constants** that they probably don't do today, then shows how in one line. **The use case itself is still TODO**: the user will supply it. Until the slots below are filled in here, don't assign this template; use List only: Sourcing.

Subject: `{{use_case_subject}}` (2–5 words, lowercase, names the outcome, e.g. `{{outcome}} in one search?`)

> Hi {{first_name}},
>
> One thing {{persona_plural}} can do with Constants that a database can't: {{use_case}}. {{use_case_how}}
>
> I'm building it, and I'd like to show you on a real example; we can run it live together and find some hidden gems. Worth 20 minutes? Grab any time here: {{booking_link}}
>
> {{sender_first}}

How it differs from Sourcing: no pain line, the use case comes first, the intro moves to paragraph 2, and the ask is about seeing the use case.

What each slot needs:
| Slot | What it is | Rule |
|---|---|---|
| `{{persona_plural}}` | "recruiters" or "BD teams" | From the row's Persona |
| `{{use_case}}` | The use case in a few words | Must be in config `product.use_cases`; no invented customers or numbers |
| `{{use_case_how}}` | One sentence: what they type and what they get back | Concrete, e.g. the actual sentence they'd describe; no result counts |
| `{{use_case_subject}}` | The subject | Subject rules in `copy-rules.md` |

Once filled in: add a second wording of the first line to rotate, add the use case to config (`product.use_cases`), and start splitting list-only batches about half and half.

If a list-only row also doesn't fit the ICP well (score under 10, no buyer title), don't send. Mark it `Disqualified` with reason "low fit".

---

## Follow-ups (the same for every template)

### Recruiter
- **E2 (+3 business days, same thread, no new subject, a new reason):**
  > Hi {{first_name}},
  >
  > One more reason it might be worth a look: filling roles faster without adding sourcer hours. {{proof_point}}.
  >
  > Happy to show you how it works in 20 minutes: {{booking_link}}
- **E3 breakup (+7 business days after E2, new thread):**
  > subject: last note
  >
  > Hi {{first_name}},
  >
  > Last note from me. Is this a no, a not-now, or should I talk to someone else about sourcing?
  >
  > If it's a yes after all: {{booking_link}}

### BD
- **E2 (+3 business days, same thread, a new reason):**
  > Hi {{first_name}},
  >
  > One more reason it might be worth a look: more first conversations each week from the same hours. {{proof_point}}.
  >
  > Happy to show you how it works in 20 minutes: {{booking_link}}
- **E3 breakup (+7 business days after E2, new thread):**
  > subject: last note
  >
  > Hi {{first_name}},
  >
  > Last note from me. Is this a no, a not-now, or should I talk to someone else about prospect lists?
  >
  > If it's a yes after all: {{booking_link}}

If `{{proof_point}}` is still TODO in config, drop that sentence rather than invent one.

A follow-up never repeats E1 and is never "just bumping this". It adds one of: a new data point, a different angle, or an easy out ("If this isn't a priority right now, just say so and I won't follow up again"). The breakup is the easy out.

## Adding or changing a template
- **New template:** start from a signal we can detect, not a feature. Same shape as above. Add it to the "Which template" table and as a `Template` option in Notion.
- **Changing one:** edit it here and note the date under its heading, so `weekly-review` compares before and after.

Variables: `{{first_name}}`, `{{company_name}}`, `{{role_title}}`, `{{round}}`, `{{open_role}}`, `{{new_market}}`, `{{post_topic}}`, `{{post_detail}}`, `{{competitor}}`, `{{pain_paraphrase}}`, `{{tool_type}}`, `{{use_case_hook}}`, `{{use_case_line}}`, `{{use_case_subject}}`, `{{sender_first}}`, `{{booking_link}}` (every email), `{{time_1}}`, `{{time_2}}` (replies only). Every variable needs a fallback that still reads naturally, e.g. `{{round|new round}}`; a row missing a required variable with no fallback is skipped.

---

## LinkedIn
LinkedIn notes, DMs and comments live in the LinkedIn repo ([outbound-linkedin-skills](https://github.com/victoriawei84-dot/outbound-linkedin-skills)) (`linkedin-messages`), with the same intro line and the same rule: a live search together, never a promised result.
