# Email templates, formats and follow-ups

## Technical recruiter first email

Subject: Finding engineers by project experience

Hi {{first_name}},

I came across your profile and saw you’re a technical recruiter at {{company}}.

We built Constants, an AI-powered people search platform where you can describe who you’re looking for in plain language: the projects they’ve worked on, the skills they’ve used, or the credentials they need. Constants searches across GitHub and LinkedIn and shows you why each person fits. You can also look up work emails for the people you shortlist, right in the same platform.

**Signup closing**

[Sign up for free](https://www.constants.io/signup?next=/people-search/app&r={{contact_id}}) and you’ll get 1,000 credits. Used entirely for search, that’s enough to find up to 66 people. You can also use some of those credits to look up work emails for your shortlist.

**Live search reply closing**

Reply to this email and I can run a live search with you for any role you’re currently working on.

**After either closing**

Let me know if you have any questions.

Use Artur’s standard signature, tracked Constants for Recruiters link, address and opt-out.

Current first email: three short paragraphs. First personalize from the verified hiring post or alumni background. Second explain Constants with one plain-English example relevant to the role. Both groups place “Constants People Search” under Artur’s title with the direct People Search URL tagged with the tracker contact ID. A invites a reply. B adds a direct Cal.com link in its CTA. Neither includes a sign-in or trial link. Balance assignments within audience and sender; keep each assignment on retry.


Every first email (E1) is built from three choices on the row:
- **Template** = what we know about them (their signal). It fills the opening.
- **Format** = how the email is built (`F1 Pain`, `F2 Question`, `F3 Example`). Rotated so no two emails in a day are the same, and so we can see which gets the most replies.
- **Princeton** = a greeting and subject overlay for real alumni.

Every claim comes from `config/outbound.config.yaml`. Every email passes `copy-rules.md`.

Use first-person plural for the team (we, our, us), with Artur's individual signature. Follow the greeting with three short paragraphs: the recipient's sourcing situation, a plain-English example tailored to their search and what they get back, then the assigned CTA. Use clickable anchor text in B. Use the alumni greeting only with verified education. Check the previous sending day's drafts and vary the opening, question and search example while preserving factual claims and the assigned CTA across days.

## Rules for every E1
- **Greeting on its own line**, then **3 short paragraphs**, then the signature. 60–100 words before the signature.
- **Artur's voice.** He sends from his own account: "we're building Constants", "happy to run it with you". Never Artur in the third person.
- **Say plainly it's a tool they run themselves.** They still do the outreach. Several early declines read our notes as a service that supplies people.
Both groups place “Constants People Search” under Artur’s title with the direct People Search URL tagged with the tracker contact ID. A invites a reply. B adds a direct Cal.com link in its CTA. Neither includes a sign-in or trial link. Balance assignments within audience and sender; keep each assignment on retry.
- **Name the role, nothing more.** The opening says only the role title, lowercase: "Saw you're looking for an account executive." No seniority details, stack, client type, city, "urgent" or what the post said about it.
- **Live search yes, promised results no.** "We can run it live together and find some hidden gems" is fine. "I'll find your next {{open_role}}", "I'll build your list" and result counts are not.
- **No em dashes.** Plain text.

## The 3 paragraphs
1. **Personal:** their signal (posted role, post, competitor, new role, funding) or, with no signal, a line about their job.
2. **What Constants is and why it's better:** we're building Constants; you describe who you need in one sentence of plain English, for example "{{example_query}}", and get the people with contact info, found by what they post and build, not just their title.
Both groups place “Constants People Search” under Artur’s title with the direct People Search URL tagged with the tracker contact ID. A invites a reply. B adds a direct Cal.com link in its CTA. Neither includes a sign-in or trial link. Balance assignments within audience and sender; keep each assignment on retry.

## Signature and footer
```
Best,
Artur Filipowicz
Co-founder & CPO, Constants


```
The first three lines are the signature (plain text, no logo, no extra links; `sender.signature` in config). The last line is the footer: the physical address, on every email.

## Princeton overlay
Only when the profile's education says Princeton University.
- Greeting: `Hi {{first_name}}, fellow Princeton alum here.` Always say "Princeton"; never "tiger" (too vague to a stranger).
- Subject: no fixed Princeton subject. Write it like any other subject: their role, or a benefit like finding candidates faster (never a bare company name). Only verified alum Erin in this campaign gets "Princeton alum" in the subject (e.g. `Princeton alum building for recruiters`); the greeting already carries it. Never the same subject twice in a day (`copy-rules.md`).
- Nothing else changes: never invent a shared class, dorm, club or professor.

## Formats
Each format arranges the same 3 paragraphs differently. `{{opening}}`, `{{pain}}`, `{{question}}`, `{{example_query}}` and `{{better_than}}` come from the template (next section).

### F1 Pain (signal + the pain it brings)
> Hi {{first_name}},
>
> {{opening}} {{pain}}
>
> We're building Constants: you describe who you need in one sentence, like "{{example_query}}", and get the people with contact info. {{better_than}}
>
> {{assigned_cta}}
>
> Best,
> Artur Filipowicz
> Co-founder & CPO, Constants

### F2 Question (signal + one question)
> Hi {{first_name}},
>
> {{opening}} {{question}}
>
> Asking because we're building Constants. You describe who you need in plain English, for example "{{example_query}}", and it finds the people by what they post and build, with contact info. It's a tool you run yourself, so you still do the outreach.
>
> {{assigned_cta}}
>
> Best,
> Artur Filipowicz
> Co-founder & CPO, Constants

### F3 Example (signal, then the search they'd type)
> Hi {{first_name}},
>
> {{opening}}
>
> We're building Constants for searches like that. You'd type something like "{{example_query}}" and get the people back with contact info, found by what they post and build, not just their title.
>
> {{assigned_cta}}
>
> Best,
> Artur Filipowicz
> Co-founder & CPO, Constants

**Rotation:** assign F1, F2, F3 in turn across the day's sends (`segment-and-prioritize`), and also rotate the wording of paragraphs 2 and 3 between the formats' versions, so no two emails of the day are identical. Never rotate the facts.

## Templates (what fills the slots)

### Hiring (posted a role, or hiring)
Subject: recruiter, rotate clear role subjects in sentence case: `Finding {{open_role}}s faster?`, `Searching for a {{open_role}}?`, `Hiring a {{open_role}}?`; BD `New SDRs?` (backup `Lists for the new reps?`)

| Slot | Recruiter | BD (hiring SDRs) |
|---|---|---|
| opening | Saw you're hiring a {{open_role}}. | Saw {{company_name}} is hiring SDRs. |
| pain | Roles like that usually mean hours of searching before the first good conversation. | New reps usually spend their first weeks building lists instead of selling. |
| question | How are you finding people for it, mostly LinkedIn search? | Who builds their lists, the reps or you? |
| example_query | {{open_role}}s in {{city}} who've {{what_they_build}} | heads of ops at 20 to 200 person {{their_market}} companies posting about {{problem_they_solve}} |
| better_than | Compared with title search, you see who's actually doing the work, so the shortlist is shorter and better. | Compared with filtering a database, you find people talking about the problem you solve right now. |

### Post (posted about sourcing or prospecting pain)
Subject: `Your post on {{post_topic}}` (backup `{{post_topic}}?`). Paraphrase their post; never quote it at length.

| Slot | Recruiter | BD |
|---|---|---|
| opening | Saw your post about {{post_topic}}. | Saw your post about {{post_topic}}. |
| pain | That one is everywhere right now, especially for {{their_niche}} roles. | Most founders I talk to say the list is the slow part, not the writing. |
| question | Is it the searching that eats the time, or getting contact info? | Is it finding the right people, or getting them to reply? |
| example_query | {{their_niche}} candidates who post about {{skill}} and are open to new roles | {{buyer_title}}s posting about {{problem_they_solve}} this month |
| better_than | It finds people by what they post and build, so you're not fishing in the same pool as every other recruiter. | It finds people who are posting about the problem right now, so you know why you're reaching out. |

### Competitor (complained about or compared a competitor)
Subject: `{{competitor}} alternative?` (backup `After {{competitor}}?`). Paraphrase as something common; never point to their post.

| Slot | Recruiter | BD |
|---|---|---|
| opening | A lot of recruiters say {{competitor}} {{pain_paraphrase}}. | A lot of teams say {{competitor}} contacts are stale by the time they send. |
| pain | Usually that means more hours on the same search. | Usually that means bounces and a lot of manual checking. |
| question | Is that still the case for you? | Is that still the case for you? |
| example_query | (from their niche, as in Post) | (from their market, as in Post) |
| better_than | {{config better_than for that competitor}}. No need to switch to try it. | {{config better_than for that competitor}}. No need to switch to try it. |

### New role (started in the last 90 days)
Subject: `Congrats on the new role` (backup `Your first months in the role?`)

| Slot | Recruiter | BD |
|---|---|---|
| opening | Congrats on the {{role_title}} role at {{company_name}}. | Congrats on the {{role_title}} role at {{company_name}}. |
| pain | The first months usually mean filling roles before there's a pipeline. | The first months usually mean building a target list from scratch. |
| question | What's the first role you're filling? | Who's the first list you're building? |

### Funding (company raised in the last 6 months)
Subject: `Congrats on the raise` (backup `Hiring after the {{round}}?`)

| Slot | Recruiter | BD |
|---|---|---|
| opening | Saw {{company_name}} just closed its {{round}}. | Saw {{company_name}} just closed its {{round}}. |
| pain | Growth usually means a lot of hiring at once, and sourcing becomes the bottleneck. | Growth usually means bigger pipeline targets before there's a list to work from. |
| question | Which roles are you hiring for first? | Who's doing outbound as you grow? |

### List only: Sourcing (no signal; most of the list)
Subject: recruiter, rotate clear benefit subjects in sentence case: `Spend less time sourcing?`, `Sourcing without boolean strings`, `Search by skills, not titles`, `Sourcing {{their_niche}} candidates?`; BD `Less time on lists?` (backup `Lists still manual?`). Princeton rows use the Princeton subject.

The opening is about their job, true for anyone in it. **No claim about them or their company.** Rotate the opening (one per row):

| Slot | Recruiter | BD |
|---|---|---|
| opening (rotate) | Sourcing is usually the slowest part of filling a role. · Good candidates are easy to describe and slow to find. · Most of a recruiter's week seems to go into finding people, not talking to them. | Building a prospect list usually takes longer than writing the emails. · A list of 50 real decision-makers usually takes longer to build than it should. · Most of outbound seems to be deciding who to contact. |
| pain | Hours of searching, then guessing at emails. | Hours in a database, then emails that bounce. |
| question | Is that true for you too, or is it something else? | Is that true for you too, or is it something else? |
| example_query | senior backend engineers in NYC who've shipped payments systems | heads of ops at 20 to 200 person logistics companies posting about manual scheduling |

### List only: Use case (framework, not ready to send)
A different angle from Sourcing: it opens on **one specific thing they could do with Constants** that they probably don't do today. **The use case is still TODO** (the user will supply it). Until the slots are filled here and in config `product.use_cases`, don't assign it.

Subject: `{{use_case_subject}}` (3 to 5 words, sentence case, names the outcome)

> Hi {{first_name}},
>
> One thing {{persona_plural}} can do with Constants that a database can't: {{use_case}}.
>
> {{use_case_how}} It's a tool you run yourself, so you still do the outreach.
>
> {{assigned_cta}}
>
> Best,
> Artur Filipowicz
> Co-founder & CPO, Constants

| Slot | What it is |
|---|---|
| `{{use_case}}` | The use case in a few words (from config) |
| `{{use_case_how}}` | One sentence: what they type and what they get back |
| `{{use_case_subject}}` | The subject, per `copy-rules.md` |

## A filled example (Princeton, Hiring, F2)
> Subject: Finding ML engineers faster?
>
> Hi Dana, fellow Princeton alum here.
>
> Saw you're hiring an ML engineer. How are you finding people for it, mostly LinkedIn search?
>
> Asking because we're building Constants. You describe who you need in plain English, for example "ML engineers in NYC who've shipped an LLM product", and it finds the people by what they post and build, with contact info. It's a tool you run yourself, so you still do the outreach.
>
> {{assigned_cta}}
>
> Best,
> Artur Filipowicz
> Co-founder & CPO, Constants
>
>

---

## Follow-ups (the lifecycle)

A sequence stops **the moment** any of these happens: a reply (any kind), a decline, a demo booked, a signup, a bounce or an unsubscribe. Then it follows the branch below instead.

| Step | When | Who gets it | What it says |
|---|---|---|---|
| **E1** | Day 0, 9 AM to 2 PM their time | Everyone | Template × format (above) |
| **E2 · No reply** | +3 business days, same thread | No reply or recorded stop | Share one or two verified search matches for the actual role, with a specific reason each fits. If no suitable sample is available, ask a short question about the brief. |
| **E3 · Breakup** | +7 business days after E2, new thread, subject `Last note` | No reply yet | "Last note from me. Is this a no, a not-now, or is someone else the right person for sourcing / lists?" Then the demo link once, for a late yes |
| **Welcome** | Next business day after a signup | Signed up | "Saw you signed up. If you want, send me the role and I'll run it with you live." No pitch, no more emails after |
| **Demo booked** | — | Booked | Stop. The calendar tool sends the reminder |

E2 fallback wording when a verified sample is unavailable:
- Recruiter: "One more thought: it works best for roles where good people show their work online, like engineering, ML, GTM or founders. Is that the kind you hire for?"
- BD: "One more thought: it works best when your buyers post about the problem you solve. Is that true in your market?"

E3:
> Subject: Last note
>
> Hi {{first_name}},
>
> Last note from me. Is this a no, a not-now, or should I talk to someone else about {{sourcing|prospect lists}}?
>
> If it's a yes after all: {{booking_link}}
>
> Best,
> Artur Filipowicz
> Co-founder & CPO, Constants

Never "just bumping this". Don't repeat the credits or the link inside a thread where they already are.

## Adding or changing
- **New template:** start from a signal we can detect, fill the same slots, add it to `segment-and-prioritize` and config.
- **New format:** replace the worst format only after each has 100+ sends (`results.md`); keep at most 3 running.
- **Changing one:** edit it here and note the date under its heading, so `weekly-review` compares before and after.

Variables: `{{first_name}}`, `{{company_name}}`, `{{open_role}}`, `{{city}}`, `{{role_title}}`, `{{round}}`, `{{post_topic}}`, `{{their_niche}}`, `{{competitor}}`, `{{pain_paraphrase}}`, `{{example_query}}`, `{{tracked_link}}`, `{{booking_link}}`, `Filipowicz`, `{{id}}`. Every one needs a fallback that still reads naturally (`{{ in city}}` disappears when blank); a row missing a required one with no fallback is skipped, never sent with a blank.

---

## Technical: footer and tracking
We send from Gmail (arturf@tryconstants.io) through a mail-merge add-on run from the Google Sheet; full setup in `sending-guardrails` sections 9 and 10.

- **Footer** on every email (E1, E2, E3, welcome), under the signature: ``. Anyone who replies asking to stop is stopped and put on do-not-contact the same day.
- **Open rate** = opened / sent (the add-on's pixel; plain Gmail has no open tracking). A deliverability check only; Apple Mail inflates it.
- **Reply rate** = human replies / sent. With positive replies, signups and demos, it decides which format and template win.
- **Clicks** = people who opened the tracked link (`?r=ID`) or the demo link.

### Recruiter E1 hardest-role cold introduction

**Subject:** Can I help with your hardest AI role?

Hey {{first_name}},

I saw you work at {{company}}. When so many profiles mention AI, how do you tell who’s actually built what your client needs?

I’m a co-founder of Constants. Our AI sourcing tool lets you describe who you’re looking for in plain English, without having to set up complex filters. It finds candidates based on their skills, programming languages, project experience, and even their work on Github. It can also return work emails when available.

What’s the hardest role on your desk right now? You can [book a demo with me](https://cal.com/artur-filipowicz-v5qdgn/meet) and I’ll run that search with you live.

Best,<br>
Artur Filipowicz<br>
Co-founder & CPO, [Constants](https://www.constants.io/)<br>
653 Magnolia Dr<br>
San Mateo, CA 94402

P.S. If you’d prefer not to hear from me again, just reply “stop.”

### Recruiter E1 with a verified shortlist

For E1 and E2, put individual social links on the stage-specific public shortlist only. Link the candidate name to their own LinkedIn profile and add a separate GitHub column for the verified profile or project. Deduplicate repeated URLs. In the email use “Found through GitHub.” only for confirmed sourcing provenance, or “GitHub profile on the shortlist.” when only the profile is verified. Prefer the relevant project and describe the actual contribution. Preserve the two columns. The shortlist link must open a standalone, anonymously accessible webpage. E2 may end with “Would either background be useful for your team?” followed by “If you’d like to learn more about Constants, you can [book a demo here](https://cal.com/artur-filipowicz-v5qdgn/meet).”

**Signature HTML for email.** Put this markup into the actual email body. Keep the address as two text lines, with invisible word breaks in both lines to discourage automatic map links. Inspect the received Gmail preview as mail clients can override styles.

```html
<p>Best,<br>Artur Filipowicz<br>Co-founder &amp; CPO, <a href="https://www.constants.io/">Constants</a><br><span style="color:#222;text-decoration:none">653 Mag&#8203;nolia Dr</span><br><span style="color:#222;text-decoration:none">San Ma&#8203;teo, CA 94&#8203;402</span></p>
```


Use the Steven format. Seek ten verified matches, show one row per actual match and use the same count throughout. Use “1 person” for a single match.

**Subject:** {{count}} people for your {{role}} role

Hey {{first_name}},

I saw your post about the {{role}} opening at {{company}}. I found {{count_in_words}} people with experience in {{verified_relevant_experience}}.

| Candidate | Relevant experience |
|---|---|
| **{{candidate_name}}** | {{one_sentence_of_verified_experience}} |

[View the shortlist with LinkedIn profiles]({{public_shortlist_url}})

I’m a co-founder of Constants. Our AI sourcing tool lets you describe who you’re looking for in plain English, without having to set up complex filters. It finds candidates based on their skills, programming languages, project experience, and even their work on Github. It can also return work emails when available.

If you’re interested, you can [book a demo with me](https://cal.com/artur-filipowicz-v5qdgn/meet). I can run any search you’re working on live with you.

Best,<br>
Artur Filipowicz<br>
Co-founder & CPO, [Constants](https://www.constants.io/)<br>
653 Magnolia Dr<br>
San Mateo, CA 94402

P.S. If you’d prefer not to hear from me again, just reply “stop.”

**Rendering and review.** Render the table as HTML in the email, with a dark green header, left-aligned columns, alternating white and pale green rows, and one person per row. Use plain text for names in the email. On the public result page, link each name directly to the verified individual's LinkedIn profile. Check the result page while signed out and confirm it matches the table. Use the configured Artur demo URL. Link the company name in the signature and render the two address lines as plain dark text without an address label or map link. Use the signature HTML above.
