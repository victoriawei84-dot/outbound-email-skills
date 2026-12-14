# Angle library (v2)

These are starting drafts. They must pass `copy-rules.md` and be filled in from `config/outbound.config.yaml` before use. Every claim placeholder (`{{proof_point}}`, `{{differentiator}}`) comes from config, never from imagination.

Angle IDs match the `Angle` field in the Notion Email and LinkedIn databases. This file is the template library; Notion holds no copy.

## How an email is built
Every E1 is **three short paragraphs, never more**:

1. **Them + what Constants is.** The first line (about them, or about their job: see "Three kinds of first line"), then the intro in the same paragraph: "I'm building Constants: you describe who you need in a sentence and get the people with contact info." (BD: "…and get the list with emails.") The same intro LinkedIn uses.
2. **Demo line + the ask.** "We can run a search live together and find some hidden gems." (the same in every E1 and every V), then the row's V ask, word for word, so the test stays fair.
3. **Booking line:** "Or grab any time here: {{booking_link}}", the only link.

**Voice: first person.** Every email goes out from the CPO's own account, so the CPO is "I", never the CPO in the third person.

**Live search yes, promised results no.** The demo is 20 minutes where I show how Constants works and we run a search live together; the demo line says exactly that. We never promise a result for their role: no "I'll find your next {{open_role}}", "I'll build your list", "you keep the shortlist" or result counts. We haven't searched anything for them, and a promise we can't keep in the demo is worse than no promise.

## Three kinds of first line
| Kind | When | Where it comes from | Example |
|---|---|---|---|
| **Signal** | T1, T2 | Their post, question, open role, new job, competitor complaint | "Saw your post about sourcing for senior backend roles." |
| **Company fact** | T3, only when the fact is already on the row (from the lead tool or the source search) | What the company sells, who to, its size, their title | "Guessing most of the sourcing at a 20-person agency lands on you." |
| **List only** | T3 from a lead-gen list, nothing researched. **The default for bulk lists** | Their job, true for anyone in it. Never a fact about them or their company we haven't checked | "Sourcing is usually the slowest part of filling a role: hours of searching, then guessing at emails." |

- Never look up open roles, posts or news for a list-only row. Don't spend the time; use a list-only line.
- A list-only line makes no claim about the person ("you're hiring", "your team is growing"). It describes the job. The swap test doesn't apply to it.
- If a list-only row also doesn't fit the ICP well (score under 10, no buyer title), don't send. Mark it `Disqualified` with reason "low fit".

## The three asks (V1–V3), same as LinkedIn
| V | Recruiter | BD |
|---|---|---|
| **V1 efficiency** | "Interested in cutting the time you spend sourcing? Happy to show you how it works in 20 minutes." | "Interested in cutting the time you spend building lists? Happy to show you how it works in 20 minutes." |
| **V2 your role** (a question about how they work today) | "How are you sourcing for hard-to-fill roles right now? If it's mostly manual searching, I'd like to show you a faster way. 20 minutes?" | "How are you building prospect lists right now? If it's mostly manual, I'd like to show you a faster way. 20 minutes?" |
| **V3 interest** | "Would a 20-minute look be useful?" | "Would a 20-minute look be useful?" |

V3 follows Gong Labs (304K emails): asking about interest books the most meetings on a first cold touch; times come in the reply. On any yes: two real open slots (`{{time_1}}`, `{{time_2}}`, never invented) plus the booking link.

## Subject lines
Rules in `copy-rules.md` → Subject lines. Each V has a default subject per kind of first line:

| | Recruiter | BD |
|---|---|---|
| **V1, list only** | `less time sourcing?` | `less time on lists?` |
| **V2, list only** | `sourcing still manual?` | `lists still manual?` |
| **V3, list only** | `faster shortlists?` | `fresher prospect lists?` |
| **Signal or company fact** | The angle's subject below (it names their thing) | The angle's subject below |

## Full examples (list only, nothing researched: Angle R4 / B4)

**Recruiter · V1**
> subject: less time sourcing?
>
> Hi {{first_name}}, sourcing is usually the slowest part of filling a role: hours of searching, then guessing at emails. I'm building Constants: you describe who you need in a sentence and get the people with contact info.
>
> We can run a search live together and find some hidden gems. Interested in cutting the time you spend sourcing? Happy to show you how it works in 20 minutes.
>
> Or grab any time here: {{booking_link}}

**Recruiter · V2**
> subject: sourcing still manual?
>
> Hi {{first_name}}, sourcing is usually the slowest part of filling a role: hours of searching, then guessing at emails. I'm building Constants: you describe who you need in a sentence and get the people with contact info.
>
> We can run a search live together and find some hidden gems. How are you sourcing for hard-to-fill roles right now? If it's mostly manual searching, I'd like to show you a faster way. 20 minutes?
>
> Or grab any time here: {{booking_link}}

**Recruiter · V3**
> subject: faster shortlists?
>
> Hi {{first_name}}, sourcing is usually the slowest part of filling a role: hours of searching, then guessing at emails. I'm building Constants: you describe who you need in a sentence and get the people with contact info.
>
> We can run a search live together and find some hidden gems. Would a 20-minute look be useful?
>
> Or grab any time here: {{booking_link}}

**BD · V1**
> subject: less time on lists?
>
> Hi {{first_name}}, building a prospect list usually means hours in a database, then emails that bounce. I'm building Constants: you describe who you need in a sentence and get the list with emails.
>
> We can run a search live together and find some hidden gems. Interested in cutting the time you spend building lists? Happy to show you how it works in 20 minutes.
>
> Or grab any time here: {{booking_link}}

BD · V2 and V3 swap in the BD ask and subject from the tables above.

Other list-only first lines, to rotate so a batch isn't identical (pick one per row; keep the V's ask unchanged):
- Recruiter: "Most of a recruiter's week seems to go into finding people, not talking to them." · "Good candidates are easy to describe and slow to find."
- BD: "Most of the time in outbound seems to go into deciding who to contact, not contacting them." · "A list of 50 real decision-makers usually takes longer to build than it should."

---

## Signal angles (T1, T2, and T3 with a company fact)
Each angle gives the **subject** and the **first line**. The body is then the same three paragraphs as above: first line + intro, demo line + the row's V ask, booking line.

### R0 / B0 · Answer the question (T1 only: they asked which tool to use)
Use when the signal is a question like "best sourcing tool?", "what's your recruiting/sales tech stack?", "alternative to {{competitor}}?". Always drafted for a human to edit; never mass-sent.

**Public reply (comment on their post), 2–4 sentences:**
> Depends on {{the_thing_that_matters}}. For {{their_use_case}}: {{option_1}} if {{condition}}, {{option_2}} if {{condition}}. I'm building Constants for {{constants_fit}}, happy to show you how it works if that's useful.

**Email (day 0–1), 40–70 words** (LinkedIn DMs are written in the LinkedIn repo, with no link):
Subject: `your {{tool_type}} question`
> Hi {{first_name}}, saw you asking about {{their_question_paraphrased}}. Short answer from someone who builds in the space: {{one_honest_line}}.
>
> If it helps, I'm happy to show you how Constants works in 20 minutes, so you have one more option to compare.
>
> Or grab any time here: {{booking_link}}

Rules: name real alternatives honestly (never trash a competitor); keep Constants one option among several; if Constants isn't a fit for what they asked, say so and stop.

### Recruiters
| Angle | When | Subject | First line |
|---|---|---|---|
| **R1 · Open role** | They're hiring for a role (T1/T2) | `hiring a {{open_role}}?` | "Saw {{company_name}} is hiring a {{open_role}} in {{city}}." |
| **R2 · Post reply** | They posted about sourcing pain (T1) | `your post on {{post_topic}}` | "Your post about {{post_topic}} stuck with me, especially {{post_detail}}." |
| **R3 · Competitor pain** | A recent complaint about a recruiting tool. Paraphrase it as common in the market; **never quote or point to their review** | `{{competitor}} alternative?` | "A lot of recruiters say {{competitor}} {{pain_paraphrase}}." |
| **R4 · Fit only** | T3. With a company fact on the row, use this; with nothing researched, use the list-only subject and first line above | `sourcing at {{company_name}}?` | "Guessing a lot of your week at {{company_name}} goes into sourcing {{role_family}} roles." |

### Business development
| Angle | When | Subject | First line |
|---|---|---|---|
| **B1 · Their market** | We know who they sell to (T1/T2) | `{{buyer_title}} lists?` | "Looks like {{company_name}} sells to {{ai_customer_type}}." |
| **B2 · New role** | Started a BD/partnerships role in the last 90 days | `new territory?` | "Congrats on the {{role_title}} role at {{company_name}}. The first months usually mean building a target list from scratch." |
| **B3 · Data-quality pain** | Complaint about a sales-data tool (bounces, stale contacts, cost) | `bounced emails?` | "A lot of BD teams say contacts from {{competitor}} are stale by the time they send." |
| **B4 · Fit only** | T3. With a company fact on the row, use this; with nothing researched, use the list-only subject and first line above | `prospecting at {{company_name}}?` | "Guessing a lot of your week at {{company_name}} goes into building lists of {{buyer_title}}s." |

Optional extra line after the intro, only with a true value in config: `{{proof_point}}` or `{{differentiator}}`.

---

## Follow-ups (shared, every V)

### Recruiter
- **E2 (+3 business days, same thread, no new subject, a new reason):**
  > {{first_name}}, one more reason it might be worth a look: filling roles faster without adding sourcer hours. {{proof_point}}.
  >
  > Happy to show you how it works in 20 minutes: {{booking_link}}
- **E3 breakup (+7 business days after E2, new thread):**
  > subject: last note
  >
  > {{first_name}}, last note from me. Is this a no, a not-now, or should I talk to someone else about sourcing?
  >
  > If it's a yes after all: {{booking_link}}

### BD
- **E2 (+3 business days, same thread, a new reason):**
  > {{first_name}}, one more reason it might be worth a look: more first conversations each week from the same hours. {{proof_point}}.
  >
  > Happy to show you how it works in 20 minutes: {{booking_link}}
- **E3 breakup (+7 business days after E2, new thread):**
  > subject: last note
  >
  > {{first_name}}, last note from me. Is this a no, a not-now, or should I talk to someone else about prospect lists?
  >
  > If it's a yes after all: {{booking_link}}

If `{{proof_point}}` is still TODO in config, drop that sentence rather than invent one.

Variables: `{{first_name}}`, `{{company_name}}`, `{{open_role}}`, `{{role_family}}`, `{{city}}`, `{{post_topic}}`, `{{post_detail}}`, `{{competitor}}`, `{{pain_paraphrase}}`, `{{ai_customer_type}}`, `{{buyer_title}}`, `{{role_title}}`, `{{tool_type}}`, `{{booking_link}}` (every email, as the last line), `{{time_1}}`, `{{time_2}}` (replies only).

---

## LinkedIn

LinkedIn notes, DMs and comments live in the LinkedIn repo ([outbound-linkedin-skills](https://github.com/victoriawei84-dot/outbound-linkedin-skills)) (`linkedin-messages`). It uses the same V1–V3 asks, the same intro line and the same rule: show how it works, we run a search live together but never promise a result for their role.
