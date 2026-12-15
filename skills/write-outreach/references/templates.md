# Email templates, formats and follow-ups

Every first email (E1) is built from three choices on the row:
- **Template** = what we know about them (their signal). It fills the opening.
- **Format** = how the email is built (`F1 Pain`, `F2 Question`, `F3 Example`). Rotated so no two emails in a day are the same, and so we can see which gets the most replies.
- **Princeton** = a greeting and subject overlay for real alumni.

Every claim comes from `config/outbound.config.yaml`. Every email passes `copy-rules.md`.

## Rules for every E1
- **Greeting on its own line**, then **4 short paragraphs**, then `Best,` and `Artur` on separate lines. 70–110 words.
- **First person.** Artur sends from his own account: "I built", never "we at Constants" or Artur in the third person.
- **Say plainly it's a tool they run themselves.** They still do the outreach. Several early declines read our notes as a service that supplies people.
- **One link in the body: the tracked free-to-try link** (`{{tracked_link}}` = landing page + `?r={{id}}`). No booking link in a cold email; a live run is booked from their reply. The footer's unsubscribe link is the only other link.
- **Live search yes, promised results no.** "We can run it live together and find some hidden gems" is fine. "I'll find your next {{open_role}}", "I'll build your list" and result counts are not.
- **No em dashes.** Plain text.

## The 4 paragraphs
1. **Personal:** their signal (posted role, post, competitor, new role, funding) or, with no signal, a line about their job.
2. **What Constants is:** you describe who you need in a sentence and get the people with contact info, found by what they post and build.
3. **Why it's worth a look, or what we offer back:** better than what they do now, or "send me the role and we'll run it live together".
4. **The ask:** free to try, 1,000 credits, no card, with the link; and/or the live run.

## Princeton overlay
Only when the profile's education says Princeton University.
- Greeting: `Hi {{first_name}}, fellow Tiger here.`
- Subject: `from a fellow tiger` (backup `fellow tiger here`), instead of the template's subject.
- Nothing else changes: never invent a shared class, dorm, club or professor.

## Formats
`{{opening}}`, `{{pain}}`, `{{question}}`, `{{example_query}}` and `{{better_than}}` come from the template (next section).

### F1 Pain (signal, the pain it brings, what it is, why it's better, ask)
> Hi {{first_name}},
>
> {{opening}} {{pain}}
>
> I built Constants: you describe who you need in a sentence and get the people with contact info. It finds them by what they post and build, not just their title. You still do the outreach.
>
> {{better_than}}
>
> It's free to try, 1,000 credits and no card: {{tracked_link}}. Or reply with the role and we can run it live together and find some hidden gems.
>
> Best,
> Artur

### F2 Question (signal, a question, what it is, offer back, ask)
> Hi {{first_name}},
>
> {{opening}} {{question}}
>
> Asking because I built Constants. You describe who you need in a sentence, like "{{example_query}}", and get the people with contact info, found by what they post and build.
>
> If you send me the role, we can run it live together and find some hidden gems. It's a tool you run yourself, so you still do the outreach.
>
> Or try it on your own, it's free (1,000 credits, no card): {{tracked_link}}
>
> Best,
> Artur

### F3 Example (signal, the search they'd type, what comes back, ask)
> Hi {{first_name}},
>
> {{opening}}
>
> I built Constants for searches like that. You'd type something like "{{example_query}}" and get the people back with contact info.
>
> It finds them by what they post and build, not just their title, so you see who's actually doing the work. You still do the outreach.
>
> Free to try, 1,000 credits and no card: {{tracked_link}}. Happy to run one live with you too if you'd rather see it first.
>
> Best,
> Artur

**Rotation:** assign F1, F2, F3 in turn across the day's sends (`segment-and-prioritize`), and also rotate the wording of paragraph 2 and the ask line between the options under each format, so no two emails of the day are identical. Never rotate the facts.

## Templates (what fills the slots)

### Hiring (posted a role, or hiring)
Subject: recruiter `hiring a {{open_role}}?` (backup `{{open_role}} search?`); BD `new SDRs?` (backup `lists for the new reps?`)

| Slot | Recruiter | BD (hiring SDRs) |
|---|---|---|
| opening | Saw you're hiring a {{open_role}}{{ in city}}. | Saw {{company_name}} is hiring SDRs. |
| pain | Roles like that usually mean hours of searching before the first good conversation. | New reps usually spend their first weeks building lists instead of selling. |
| question | How are you finding people for it, mostly LinkedIn search? | Who builds their lists, the reps or you? |
| example_query | {{open_role}}s in {{city}} who've {{what_they_build}} | heads of ops at 20 to 200 person {{their_market}} companies posting about {{problem_they_solve}} |
| better_than | Compared with title search, you see who's actually doing the work, so the shortlist is shorter and better. | Compared with filtering a database, you find people talking about the problem you solve right now. |

### Post (posted about sourcing or prospecting pain)
Subject: `your post on {{post_topic}}` (backup `{{post_topic}}?`). Paraphrase their post; never quote it at length.

| Slot | Recruiter | BD |
|---|---|---|
| opening | Saw your post about {{post_topic}}. | Saw your post about {{post_topic}}. |
| pain | That one is everywhere right now, especially for {{their_niche}} roles. | Most founders I talk to say the list is the slow part, not the writing. |
| question | Is it the searching that eats the time, or getting contact info? | Is it finding the right people, or getting them to reply? |
| example_query | {{their_niche}} candidates who post about {{skill}} and are open to new roles | {{buyer_title}}s posting about {{problem_they_solve}} this month |
| better_than | It finds people by what they post and build, so you're not fishing in the same pool as every other recruiter. | It finds people who are posting about the problem right now, so you know why you're reaching out. |

### Competitor (complained about or compared a competitor)
Subject: `{{competitor}} alternative?` (backup `after {{competitor}}?`). Paraphrase as something common; never point to their post.

| Slot | Recruiter | BD |
|---|---|---|
| opening | A lot of recruiters say {{competitor}} {{pain_paraphrase}}. | A lot of teams say {{competitor}} contacts are stale by the time they send. |
| pain | Usually that means more hours on the same search. | Usually that means bounces and a lot of manual checking. |
| question | Is that still the case for you? | Is that still the case for you? |
| example_query | (from their niche, as in Post) | (from their market, as in Post) |
| better_than | {{config better_than for that competitor}}. No need to switch to try it. | {{config better_than for that competitor}}. No need to switch to try it. |

### New role (started in the last 90 days)
Subject: `congrats on the new role` (backup `first 90 days?`)

| Slot | Recruiter | BD |
|---|---|---|
| opening | Congrats on the {{role_title}} role at {{company_name}}. | Congrats on the {{role_title}} role at {{company_name}}. |
| pain | The first months usually mean filling roles before there's a pipeline. | The first months usually mean building a target list from scratch. |
| question | What's the first role you're filling? | Who's the first list you're building? |

### Funding (company raised in the last 6 months)
Subject: `congrats on the raise` (backup `hiring after the {{round}}?`)

| Slot | Recruiter | BD |
|---|---|---|
| opening | Saw {{company_name}} just closed its {{round}}. | Saw {{company_name}} just closed its {{round}}. |
| pain | Growth usually means a lot of hiring at once, and sourcing becomes the bottleneck. | Growth usually means bigger pipeline targets before there's a list to work from. |
| question | Which roles are you hiring for first? | Who's doing outbound as you grow? |

### List only: Sourcing (no signal; most of the list)
Subject: recruiter `less time sourcing?` (backup `finding people faster?`); BD `less time on lists?` (backup `lists still manual?`). Princeton rows use the Princeton subject.

The opening is about their job, true for anyone in it. **No claim about them or their company.** Rotate the opening (one per row):

| Slot | Recruiter | BD |
|---|---|---|
| opening (rotate) | Sourcing is usually the slowest part of filling a role. · Good candidates are easy to describe and slow to find. · Most of a recruiter's week seems to go into finding people, not talking to them. | Building a prospect list usually takes longer than writing the emails. · A list of 50 real decision-makers usually takes longer to build than it should. · Most of outbound seems to be deciding who to contact. |
| pain | Hours of searching, then guessing at emails. | Hours in a database, then emails that bounce. |
| question | Is that true for you too, or is it something else? | Is that true for you too, or is it something else? |
| example_query | senior backend engineers in NYC who've shipped payments systems | heads of ops at 20 to 200 person logistics companies posting about manual scheduling |

### List only: Use case (framework, not ready to send)
A different angle from Sourcing: it opens on **one specific thing they could do with Constants** that they probably don't do today. **The use case is still TODO** (the user will supply it). Until the slots are filled here and in config `product.use_cases`, don't assign it.

Subject: `{{use_case_subject}}` (2 to 5 words, lowercase, names the outcome)

> Hi {{first_name}},
>
> One thing {{persona_plural}} can do with Constants that a database can't: {{use_case}}.
>
> {{use_case_how}}
>
> It's a tool you run yourself, and we can run it live together on a real example and find some hidden gems.
>
> Free to try, 1,000 credits and no card: {{tracked_link}}
>
> Best,
> Artur

| Slot | What it is |
|---|---|
| `{{use_case}}` | The use case in a few words (from config) |
| `{{use_case_how}}` | One sentence: what they type and what they get back |
| `{{use_case_subject}}` | The subject, per `copy-rules.md` |

## A filled example (Princeton, Hiring, F2)
> Subject: from a fellow tiger
>
> Hi Dana, fellow Tiger here.
>
> Saw you're hiring a founding ML engineer in NYC. How are you finding people for it, mostly LinkedIn search?
>
> Asking because I built Constants. You describe who you need in a sentence, like "ML engineers in NYC who've shipped an LLM product", and get the people with contact info, found by what they post and build.
>
> If you send me the role, we can run it live together and find some hidden gems. It's a tool you run yourself, so you still do the outreach.
>
> Or try it on your own, it's free (1,000 credits, no card): constants.io/people-search?r=e12
>
> Best,
> Artur
>
> ---
> Artur · Constants · {physical address}
> Don't want these emails? Unsubscribe

---

## Follow-ups (the lifecycle)

A sequence stops **the moment** any of these happens: a reply (any kind), a decline, a demo booked, a signup, a bounce or an unsubscribe. Then it follows the branch below instead.

| Step | When | Who gets it | What it says |
|---|---|---|---|
| **E1** | Day 0, 9 AM to 2 PM their time | Everyone | Template × format (above) |
| **E2a · Clicked, no signup** | +3 business days, same thread | Opened the tracked link, didn't sign up | Offer a sample: "Saw you had a look. Happy to run a quick search for your {{open_role\|current role}} and send you 2 or 3 people, so you can judge the results." T1 only, and only with your OK (it spends credits) |
| **E2b · No click** | +3 business days, same thread | Everyone else | A new angle, no link (it's already in the thread): a short question or the other format's paragraph 3 |
| **E3 · Breakup** | +7 business days after E2, new thread, subject `last note` | No reply yet | "Last note from me. Is this a no, a not-now, or is someone else the right person for sourcing / lists?" Then the link once, for a late yes |
| **Welcome** | Next business day after a signup | Signed up | "Saw you signed up. If you want, send me the role and I'll run it with you live." No pitch, no more emails after |
| **Demo booked** | — | Booked | Stop. The calendar tool sends the reminder |

E2b wording:
- Recruiter: "One more thought: it works best for roles where good people show their work online, like engineering, ML, GTM or founders. Is that the kind you hire for?"
- BD: "One more thought: it works best when your buyers post about the problem you solve. Is that true in your market?"

E3:
> subject: last note
>
> Hi {{first_name}},
>
> Last note from me. Is this a no, a not-now, or should I talk to someone else about {{sourcing|prospect lists}}?
>
> If it's a yes after all: {{tracked_link}}
>
> Best,
> Artur

Never "just bumping this". Don't repeat the credits or the link inside a thread where they already are.

## Adding or changing
- **New template:** start from a signal we can detect, fill the same slots, add it to `segment-and-prioritize` and config.
- **New format:** replace the worst format only after each has 100+ sends (`results.md`); keep at most 3 running.
- **Changing one:** edit it here and note the date under its heading, so `weekly-review` compares before and after.

Variables: `{{first_name}}`, `{{company_name}}`, `{{open_role}}`, `{{city}}`, `{{role_title}}`, `{{round}}`, `{{post_topic}}`, `{{their_niche}}`, `{{competitor}}`, `{{pain_paraphrase}}`, `{{example_query}}`, `{{tracked_link}}`, `{{id}}`. Every one needs a fallback that still reads naturally (`{{ in city}}` disappears when blank); a row missing a required one with no fallback is skipped, never sent with a blank.

---

## Technical: footer, tracking and unsubscribe
Set once in the sending tool; full rules in `sending-guardrails` section 9.

**Footer (every email: E1, E2, E3, welcome), added by the sending tool under the signature:**
```
Artur · Constants · {physical address}
Don't want these emails? Unsubscribe
```
"Unsubscribe" is the tool's one-click unsubscribe link, plus the one-click `List-Unsubscribe` headers. Anyone who unsubscribes is stopped and put on do-not-contact the same day.

**Tracking:**
- **Open rate** = opened / sent, from the open pixel on our custom tracking domain. A deliverability check only (Apple Mail inflates it).
- **Reply rate** = human replies / sent. With positive replies, signups and demos, this is what decides which format and template win.
- **Clicks** = people who opened the tracked link (`?r=ID`).
