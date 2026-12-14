# Angle library (v1)

These are starting drafts. They must pass `copy-rules.md` and be filled in from `config/outbound.config.yaml` before use. Every claim placeholder (`{{proof_point}}`, `{{differentiator}}`) comes from config, never from imagination.

Angle IDs match the `Angle` field in the Notion Email and LinkedIn databases. This file is the template library; Notion holds no copy. Each angle has two E1 drafts (A/B). Every email ends with the booking line, "Or grab any time here: {{booking_link}}", the only link in it. Follow-ups (E2 and the E3 breakup) are shared per persona.

## How angles fill V1–V3
Each A/B test (one source × one persona, see `ab-test.md`) runs V1–V3 as email 1. The angle gives the *framing*; the V fixes the *ask*. Every V asks for the demo, in a different way.

**Voice: first person.** Every email goes out from the CPO's own account, so the CPO is "I": "I can run your search live with you", never the CPO in the third person.

| Test source | Angle (framing) | V1 direct | V2 your role | V3 interest |
|---|---|---|---|---|
| Recruiter, open roles / lookalike | R1 Open role | R1-A | V2 template | V3 template |
| Recruiter, posted pain | R2 Post reply | R2-A | V2 template | V3 template |
| Recruiter, competitor review / engager | R3 Competitor pain | R3-A | V2 template | V3 template |
| Recruiter, fit only | R4 Billboard | R4-A | V2 template | V3 template |
| BD, hiring SDRs / lookalike | B1 Their market | B1-A | V2 template | V3 template |
| BD, new in role | B2 New role | B2-A | V2 template | V3 template |
| BD, competitor review / engager | B3 Data-quality pain | B3-A | V2 template | V3 template |
| BD, fit only | B4 Billboard | B4-A | V2 template | V3 template |

A rewrite of a running version is `V2b`.

**The demo, in one line** (reuse it): "20 minutes where I run your {{open_role}} search live with you" (BD: "build your {{icp}} list live with you").

### V1 template: direct demo ask
Subject: `{{open_role}} search` (BD: `{{company_name}} list`)

> Hi {{first_name}}, {{signal_line}}.
>
> Constants turns a plain-English description into a shortlist with contact info in about a minute. Worth 20 minutes? I can run your {{open_role}} search live with you.
>
> Or grab any time here: {{booking_link}}

### V2 template: your role (offer)
An offer they can take with a one-line reply: they name the role, I run it with them live. Nothing is searched before sending, so it costs no prep per person.

Subject: `your hardest role` (BD: `your next list`)

> Hi {{first_name}}, {{signal_line}}.
>
> Constants turns one plain-English sentence into people who fit, with contact info, in about a minute. Send me the role that's hardest to fill right now, and I'll run it live with you. About 20 minutes.
>
> Or grab any time here: {{booking_link}}

*BD:* "…Tell me the buyer you most want to reach, and I'll build that list live with you, emails included. About 20 minutes."

On a reply (they name the role): thank them, two real open slots (`{{time_1}}`, `{{time_2}}`) plus the booking link, and run exactly that search in the demo.

### V3 template: interest
Gong Labs (304K emails): asking about **interest** books the most meetings on a first cold touch; asking for a time works better only after they're interested. So V3 asks whether it's worth seeing, and the times come in the reply.

Subject: `{{open_role}} search` (BD: `{{company_name}} pipeline`)

> Hi {{first_name}}, {{signal_line}}.
>
> {{proof_point|Constants finds people with contact info from one plain-English sentence}}. I could run your {{open_role}} search live with you, about 20 minutes.
>
> Would it be useful to see?
>
> Or grab any time here: {{booking_link}}

On a yes: two real open slots on my calendar (`{{time_1}}`, `{{time_2}}`, never invented) plus the booking link. Use the proof point only if config has a true one.

Variables: `{{first_name}}`, `{{company_name}}`, `{{open_role}}`, `{{city}}`, `{{similar_company}}`, `{{post_topic}}`, `{{post_detail}}`, `{{competitor}}`, `{{pain_paraphrase}}`, `{{ai_customer_type}}`, `{{buyer_title}}`, `{{customer_example}}`, `{{role_title}}`, `{{sender_first}}`, `{{booking_link}}` (every email, as the last line), `{{time_1}}`, `{{time_2}}`.

---

## R0 / B0 · Answer the question (T1 only: they asked which tool to use)
Use when the signal is a question like "best sourcing tool?", "what's your recruiting/sales tech stack?", "alternative to {{competitor}}?". Always drafted for a human to edit; never mass-sent.

**Public reply (comment on their post), 2–4 sentences:**
> Depends on {{the_thing_that_matters}}. For {{their_use_case}}: {{option_1}} if {{condition}}, {{option_2}} if {{condition}}. We built Constants for {{constants_fit}}, happy to run one of your {{open_roles_or_icp}} through it so you can compare.

**Email (day 0–1), 40–70 words** (LinkedIn DMs are written in the LinkedIn repo, with no link):
Subject: `your {{tool_type}} question`
> Hi {{first_name}}, saw you asking about {{their_question_paraphrased}}. Short answer from someone who builds in the space: {{one_honest_line}}.
>
> If it helps, I can run your {{open_role_or_icp}} through Constants live with you in 20 minutes, so you have something real to compare. Want to?
>
> Or grab any time here: {{booking_link}}

Rules: name real alternatives honestly (never trash a competitor); keep Constants one option among several; if Constants isn't a fit for what they asked, say so and stop.

---

## Recruiters

### R1 · Open role
**When:** they're hiring for a role Constants can search (open role trigger), usually T1/T2. No search is run before sending; the role is run live in the demo.

**A**
> subject: {{open_role}} search
>
> {Hi|Hey} {{first_name}}, saw {{company_name}} is hiring a {{open_role}} in {{city}}.
>
> Constants takes a role like that, written in plain English, and returns people who fit with contact info in about a minute. Worth 20 minutes? I can run it live with you.
>
> Or grab any time here: {{booking_link}}

**B**
> subject: {{open_role}} shortlist
>
> {{first_name}}, your {{open_role}} req has been up a little while.
>
> I could run it through Constants live with you, about 20 minutes, and you'd keep the shortlist. Would it be useful to see?
>
> Or grab any time here: {{booking_link}}

### R2 · Post reply
**When:** they posted about sourcing pain. T1 only; Claude prepares a brief and the human writes the final version.

**A**
> subject: your post on sourcing
>
> {{first_name}}, your post about {{post_topic}} stuck with me, especially {{post_detail}}.
>
> That's the exact problem we built Constants for: you describe who you need in plain English and get matching people with contact info in about a minute.
>
> Worth 20 minutes? I can run your next search live with you.
>
> Or grab any time here: {{booking_link}}

**B**
> subject: your sourcing post
>
> {Hi|Hey} {{first_name}}, read your take on {{post_topic}}. Agree on {{post_detail}}, and I might be off, but it sounds like most of the time goes into finding the people, not talking to them.
>
> Send me the search that's eating the most time right now, and I'll run it live with you. About 20 minutes.
>
> Or grab any time here: {{booking_link}}

### R3 · Competitor pain
**When:** a recent negative review or post about a recruiting tool. Paraphrase the complaint as something common in the market. **Never quote or reference their review directly.**

**A**
> subject: {{competitor}} alternative
>
> {Hi|Hey} {{first_name}}, a lot of recruiters I talk to say {{competitor}} {{pain_paraphrase}}.
>
> Constants takes a plain-English description and returns matching people with verified emails. {{differentiator}}.
>
> Worth 20 minutes to compare them live on one of your open roles?
>
> Or grab any time here: {{booking_link}}

**B**
> subject: stale contact data
>
> {{first_name}}, if you're spending time on candidates whose emails bounce, that's the gap we focused on.
>
> {{proof_point}}.
>
> Send me your hardest open role, and I'll run it live with you. About 20 minutes.
>
> Or grab any time here: {{booking_link}}

### R4 · Billboard
**When:** fit only, no signal (T3). Short enough that the offer filters for interest.

**A**
> subject: sourcing in one sentence
>
> {Hi|Hey} {{first_name}}, what if you could type "senior backend engineers in Austin who've worked at a fintech" and get a shortlist with emails in a minute?
>
> That's Constants. Worth 20 minutes? I can run one of your roles live with you.
>
> Or grab any time here: {{booking_link}}

**B**
> subject: hours per req
>
> {Hi|Hey} {{first_name}}, how many hours does sourcing take per open role for you right now?
>
> Constants turns a plain-English description into a shortlist with contact info in about a minute. Send me your next req, and I'll run it live with you. About 20 minutes.
>
> Or grab any time here: {{booking_link}}

### Recruiter follow-ups (shared)
- **E2 (+3 business days, same thread, no subject, a new reason):**
  > {{first_name}}, one more reason it might be worth a look: filling roles faster without adding sourcer hours. {{proof_point}}.
  >
  > I can run one of your open roles live with you in 20 minutes. Grab any time here: {{booking_link}}
- **E3 breakup (+7 business days after E2, new thread):**
  > subject: last note
  >
  > {{first_name}}, last note from me. Is this a no, a not-now, or should I talk to someone else about sourcing?
  >
  > If it's a yes after all: {{booking_link}}

---

## Business development

### B1 · Their market
**When:** we can infer their ICP from their site or what they sell, usually T1/T2. No search is run before sending.

**A**
> subject: {{buyer_title}}s at {{ai_customer_type}}
>
> {Hi|Hey} {{first_name}}, looks like {{company_name}} sells to {{ai_customer_type}}.
>
> Constants turns "{{buyer_title}}s at companies like {{customer_example}}" into a list with emails in about a minute. Worth 20 minutes? I can build it live with you.
>
> Or grab any time here: {{booking_link}}

**B**
> subject: list for {{company_name}}
>
> {{first_name}}, guessing a big part of the week goes into building lists of {{buyer_title}}s.
>
> I could build one for {{company_name}}'s market live with you, emails included, about 20 minutes. Would it be useful to see?
>
> Or grab any time here: {{booking_link}}

### B2 · New role
**When:** started a BD/partnerships role within the last 90 days.

**A**
> subject: first 90 days
>
> Congrats on the {{role_title}} role at {{company_name}}, {{first_name}}. The first few months usually mean building a target list from scratch.
>
> Constants turns "VPs of Ops at Series B logistics companies" into a contact list in about a minute.
>
> Worth 20 minutes? I can build your first list live with you.
>
> Or grab any time here: {{booking_link}}

**B**
> subject: new territory
>
> {Hi|Hey} {{first_name}}, saw you joined {{company_name}} recently. Guessing you're still mapping who to go after.
>
> Tell me the buyer you most want to reach first, and I'll build that list live with you. About 20 minutes.
>
> Or grab any time here: {{booking_link}}

### B3 · Data-quality pain
**When:** complaint about a sales-data tool (bounces, stale contacts, cost), or a post about it.

**A**
> subject: bounced lists
>
> {{first_name}}, a lot of BD teams tell me half the contacts they pull from {{competitor}} are stale by the time they send.
>
> Constants searches live, so you get people who are in the role today. {{differentiator}}.
>
> Worth 20 minutes to compare them live on one of your lists?
>
> Or grab any time here: {{booking_link}}

**B**
> subject: stale contacts
>
> {Hi|Hey} {{first_name}}, how many of your last 100 prospects bounced or had moved on?
>
> {{proof_point}}. Tell me who your next list is for, and I'll build it live with you. About 20 minutes.
>
> Or grab any time here: {{booking_link}}

### B4 · Billboard
**When:** fit only (T3).

**A**
> subject: list building
>
> {Hi|Hey} {{first_name}}, how long does it take you to build a list of 50 real decision-makers today?
>
> With Constants it's one sentence and about a minute. Worth 20 minutes? I can run it on your market live with you.
>
> Or grab any time here: {{booking_link}}

**B**
> subject: routing question
>
> {Hi|Hey} {{first_name}}, who owns prospect lists at {{company_name}}, you or someone else on the team?
>
> We help BD teams go from "who should we target" to a verified contact list in a minute, and I want to reach the right person.
>
> Or grab any time here: {{booking_link}}

### BD follow-ups (shared)
- **E2 (+3 business days, same thread, a new reason):**
  > {{first_name}}, one more reason it might be worth a look: more first conversations each week from the same hours. {{proof_point}}.
  >
  > I can build one of your lists live with you in 20 minutes: {{booking_link}}
- **E3 breakup (+7 business days after E2, new thread):**
  > subject: last note
  >
  > {{first_name}}, last note from me. Is this a no, a not-now, or should I talk to someone else about prospect lists?
  >
  > If it's a yes after all: {{booking_link}}

---

## LinkedIn

LinkedIn notes, DMs and comments live in the LinkedIn repo ([outbound-linkedin-skills](https://github.com/victoriawei84-dot/outbound-linkedin-skills)) (`linkedin-messages`): every DM asks for the demo, in the CPO's first person; people asking for a tool are flagged as hot leads (Track A · Intent), everyone else is Track B · Signal.
