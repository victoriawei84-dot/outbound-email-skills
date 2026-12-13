# Angle library (v1)

These are starting drafts. They must pass `copy-rules.md` and be filled in from `config/outbound.config.yaml` before use. Every claim placeholder (`{{proof_point}}`, `{{differentiator}}`) comes from config, never from imagination.

Angle IDs match the `Angle` field in the Notion Email and LinkedIn databases. This file is the template library; Notion holds no copy. Each angle has three E1 variants (A/B/C). Follow-ups are shared per persona and rotate the offer.

## Slot map: how these angles fill the four step-1 slots
Each campaign (one source × one persona, see `experiment-design.md`) runs V1–V4 on step 1. The angle supplies the *framing*; the slot fixes the *offer and ask*. Rewrite the angle's opener into each slot's shape and keep the slot's ask exactly.

| Campaign source | Angle (framing) | V1 control | V2 signal + sample | V3 proof + call | V4 menu |
|---|---|---|---|---|---|
| Recruiter, open roles / lookalike | R1 Show the work | R4 body, interest CTA | R1-A or R1-B | V3 template below | R1-C |
| Recruiter, posted pain | R2 Post reply | R4 body | R2-A / R2-B | V3 template | V4 template |
| Recruiter, competitor review / engager | R3 Competitor pain | R4 body | R3-A, ending with the sample offer | V3 template | V4 template |
| BD, hiring SDRs / lookalike | B1 Show the work | B4 body | B1-A / B1-B | V3 template | V4 template |
| BD, new in role | B2 New role | B4 body | B2-B | V3 template | V4 template |
| BD, competitor review / engager | B3 Data-quality pain | B4 body | B3-A, ending with the sample offer | V3 template | V4 template |

The old A/B/C letters stay as names for the drafts. A rewrite of a running slot is `V2b`.

### V3 template: proof + call (only with a true `{{proof_point}}` from config)
Subject: `{{similar_company}} + sourcing` (BD: `{{similar_company}} + pipeline`)

> Hi {{first_name}}, {{signal_line}}.
>
> {{proof_point}}, mostly by {{differentiator}}.
>
> Worth 15 minutes to see if it'd work for {{company_name}}? I'm free {{time_1}} or {{time_2}}.

`{{time_1}}`/`{{time_2}}` come from the sender's real calendar. Never invent them. No proof point → no V3.

### V4 template: numbered menu
Subject: `{{open_role}} search` (BD: `{{company_name}} list`)

> Hi {{first_name}}, {{signal_line_short}}. Constants finds and contacts {{persona_targets}} in one search.
>
> Reply with a number:
> 1. send me the list for {{open_role_or_icp}}
> 2. send me a login
> 3. not for us

`{{persona_targets}}`: recruiters → "candidates"; BD → "decision-makers at your target accounts". Keep it to two lines plus the menu.


Variables: `{{first_name}}`, `{{company_name}}`, `{{open_role}}`, `{{city}}`, `{{n}}`, `{{similar_company}}`, `{{post_topic}}`, `{{post_detail}}`, `{{competitor}}`, `{{pain_paraphrase}}`, `{{ai_customer_type}}`, `{{buyer_title}}`, `{{customer_example}}`, `{{role_title}}`, `{{sender_first}}`.

---

## R0 / B0 · Answer the question (T1 only: they asked which tool to use)
Use when the signal is a question like "best sourcing tool?", "what's your recruiting/sales tech stack?", "alternative to {{competitor}}?". Always drafted for a human to edit; never mass-sent.

**Public reply (comment on their post), 2–4 sentences:**
> Depends on {{the_thing_that_matters}}. For {{their_use_case}}: {{option_1}} if {{condition}}, {{option_2}} if {{condition}}. We built Constants for {{constants_fit}}, happy to run one of your {{open_roles_or_icp}} through it so you can compare.

**Follow-up email or DM (day 0–1), 40–70 words:**
Subject: `your {{tool_type}} question`
> Hi {{first_name}}, saw you asking about {{their_question_paraphrased}}. Short answer from someone who builds in the space: {{one_honest_line}}.
>
> If it helps, I can run your {{open_role_or_icp}} through Constants and send what comes back, so you have something real to compare. Want me to?

Rules: name real alternatives honestly (never trash a competitor); keep Constants one option among several; if Constants isn't a fit for what they asked, say so and stop.

---

## Recruiters

### R1 · Show the work
**When:** they're hiring for a role we can search right now (open role trigger), usually T1/T2. **Requires** an actual Constants search run before sending, and `{{n}}` must be the real result count.

**A**
> subject: {{open_role}} search
>
> {Hi|Hey} {{first_name}}, saw {{company_name}} is hiring a {{open_role}} in {{city}}.
>
> I ran that search through Constants and it came back with {{n}} people who look like a fit, a few from {{similar_company}}.
>
> Want me to send the list over?

**B**
> subject: {{open_role}} shortlist
>
> {{first_name}}, your {{open_role}} req has been up a little while, so I tried it on our search.
>
> {{n}} matches with contact info, took about a minute. If I sent you the top 10, would that be useful?

**C**
> subject: candidates for {{company_name}}
>
> {Hi|Hey} {{first_name}}, guessing the {{open_role}} role is one of the harder ones to fill right now.
>
> I pulled {{n}} people for it with Constants. Easiest to reply with a number:
> 1. send the list
> 2. send me a login
> 3. not for us

### R2 · Post reply
**When:** they posted about sourcing pain. T1 only; Claude prepares a brief and the human writes the final version.

**A**
> subject: your post on sourcing
>
> {{first_name}}, your post about {{post_topic}} stuck with me, especially {{post_detail}}.
>
> That's the exact problem we built Constants for: you describe who you need in plain English and get matching people with contact info in about a minute.
>
> Open to trying it on your next search?

**B**
> subject: your sourcing post
>
> {Hi|Hey} {{first_name}}, read your take on {{post_topic}}. Agree on {{post_detail}}, and I might be off, but it sounds like most of the time goes into finding the people, not talking to them.
>
> If I ran your current hardest search and sent you what comes back, would that help?

### R3 · Competitor pain
**When:** a recent negative review or post about a recruiting tool. Paraphrase the complaint as something common in the market. **Never quote or reference their review directly.**

**A**
> subject: {{competitor}} alternative
>
> {Hi|Hey} {{first_name}}, a lot of recruiters I talk to say {{competitor}} {{pain_paraphrase}}.
>
> Constants takes a plain-English description and returns matching people with verified emails. {{differentiator}}.
>
> Worth comparing on one live role?

**B**
> subject: stale contact data
>
> {{first_name}}, if you're spending time on candidates whose emails bounce, that's the gap we focused on.
>
> {{proof_point}}.
>
> Want to test it against your current tool on one search?

### R4 · Billboard
**When:** fit only, no signal (T3). Short enough that the offer filters for interest.

**A**
> subject: sourcing in one sentence
>
> {Hi|Hey} {{first_name}}, what if you could type "senior backend engineers in Austin who've worked at a fintech" and get a shortlist with emails in a minute?
>
> That's Constants. Worth a look?

**B**
> subject: hours per req
>
> {Hi|Hey} {{first_name}}, how many hours does sourcing take per open role for you right now?
>
> Constants turns a plain-English description into a shortlist with contact info in about a minute. Open to trying it on your next req?

### Recruiter follow-ups (shared)
- **E2 (day 3, same thread, no subject, makes money):**
  > {{first_name}}, the part recruiters seem to like most is filling roles faster without adding sourcer hours. {{proof_point}}.
  >
  > Want me to run one of your open roles and send what comes back?
- **E3 (day 7, new thread, saves money):**
  > subject: recruiter seat costs
  >
  > {Hi|Hey} {{first_name}}, different angle. A lot of teams pay for {{competitor|a recruiter seat}} mainly to find and contact people. Constants does that part at {{price_point|a fraction of the cost}}.
  >
  > Is this something you'd look at, or does someone else own tooling?
- **E4 (day 14, new thread, close):**
  > subject: close the file?
  >
  > {{first_name}}, haven't heard back, so I'll assume sourcing is covered for now. Should I close the file on this?

---

## Business development

### B1 · Show the work
**When:** we can infer their ICP (from their site or what they sell) and can run the search, usually T1/T2.

**A**
> subject: {{buyer_title}}s at {{ai_customer_type}}
>
> {Hi|Hey} {{first_name}}, looks like {{company_name}} sells to {{ai_customer_type}}.
>
> I pulled {{n}} {{buyer_title}}s at companies like {{customer_example}} with Constants, emails included.
>
> Want them?

**B**
> subject: list for {{company_name}}
>
> {{first_name}}, guessing a big part of the week goes into building lists of {{buyer_title}}s.
>
> I ran one for {{company_name}}'s market and got {{n}} people with verified emails. If I sent the top 20, would you use them?

### B2 · New role
**When:** started a BD/partnerships role within the last 90 days.

**A**
> subject: first 90 days
>
> Congrats on the {{role_title}} role at {{company_name}}, {{first_name}}. The first few months usually mean building a target list from scratch.
>
> Constants turns "VPs of Ops at Series B logistics companies" into a contact list in about a minute.
>
> Want to try it on your first list?

**B**
> subject: new territory
>
> {Hi|Hey} {{first_name}}, saw you joined {{company_name}} recently. Guessing you're still mapping who to go after.
>
> If I sent you a list of {{n}} {{buyer_title}}s that fit, would that help?

### B3 · Data-quality pain
**When:** complaint about a sales-data tool (bounces, stale contacts, cost), or a post about it.

**A**
> subject: bounced lists
>
> {{first_name}}, a lot of BD teams tell me half the contacts they pull from {{competitor}} are stale by the time they send.
>
> Constants searches live, so you get people who are in the role today. {{differentiator}}.
>
> Worth a side-by-side on one list?

**B**
> subject: stale contacts
>
> {Hi|Hey} {{first_name}}, how many of your last 100 prospects bounced or had moved on?
>
> {{proof_point}}. Open to testing it on your next list?

### B4 · Billboard
**When:** fit only (T3).

**A**
> subject: list building
>
> {Hi|Hey} {{first_name}}, how long does it take you to build a list of 50 real decision-makers today?
>
> With Constants it's one sentence and about a minute. Worth a look?

**B**
> subject: routing question
>
> {Hi|Hey} {{first_name}}, who owns prospect lists at {{company_name}}, you or someone else on the team?
>
> We help BD teams go from "who should we target" to a verified contact list in a minute, and I want to reach the right person.

### BD follow-ups (shared)
- **E2 (day 3, same thread, makes money):**
  > {{first_name}}, the BD teams using Constants mostly use it to get more first conversations each week from the same hours. {{proof_point}}.
  >
  > Want me to build one list for you to try?
- **E3 (day 7, new thread, saves money):**
  > subject: data tool spend
  >
  > {Hi|Hey} {{first_name}}, other angle. If you're paying for {{competitor|a contact database}} seats mostly to build lists, Constants does that for {{price_point|less}}.
  >
  > Is this you, or someone else on the team?
- **E4 (day 14, close):**
  > subject: close the file?
  >
  > {{first_name}}, I'll assume lists are covered for now. Should I close the file?

---

## LinkedIn (T1 and T2 only)

Rules come from measured LinkedIn data (Kairon's analysis of 48,843 invitations) plus the thread-reply etiquette from sergebulaev's engager skills:

- **Who to invite first, inside a tier:** 2nd-degree connections with the most mutual connections, then people who posted in the last 30 days, then people new in role (0–3 months). Invite at most 1–2 people per company.
- **Warming up (a profile visit or a like) doesn't raise acceptance**, so skip it as a standalone step. A *genuine* comment on their post is still fine for T1, because it gives you a real reason to write.
- **Connection note:** a real reason, or no note at all. **A note that pitches lowers acceptance.** Keep it under 200 characters, with no product name and no link.
  > {{first_name}}, your post on {{post_topic}} made a good point about {{post_detail}}. Would be glad to connect.
- **Wait 24–72 hours after they accept, or after they engage with a post**, before the first DM. Never DM the same day.
- **First DM (40–60 words, sentences under 15 words, no link):** greeting, one specific reason, the offer, then one yes/no question. **Don't ask about their problem** ("is sourcing hard for you?" measured clearly worse). Ask about the offer instead.
  > Hi {{first_name}}, how are you? Saw you're hiring a {{open_role}}. I ran that search through Constants and it found {{n}} people who fit, with contact info. Want me to send you the list?
- **Follow-up DM (5–7 days later, only one):** repeat the offer in fewer words. Don't write "just checking in".
  > {{first_name}}, still happy to send those {{n}} {{open_role}} profiles. Want them?
- **Last message only:** make it easy to say no. "If it's not useful, no worries, just say so and I'll leave it."
- **Hygiene:** withdraw invitations still pending after 10 days. Stop after 3 unanswered messages in total. Stop for 7 days at the first limit warning.
