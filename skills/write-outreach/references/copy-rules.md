# Copy rules

These rules came from reading 10+ published cold-email skill sets (see the README's credits) and keeping what most of them agree on. Where they disagree, the choice we made is noted. Every draft must pass the QA checklist at the end before it is sent or approved.

## What moves replies, in order
1. **List and signal (~40%)**: the right person, at a moment when the problem is live. That's the job of `segment-and-prioritize`.
2. **Offer (~40%)**: what they get for replying. Our strongest offer is a *piece of the result* (a short list of real people Constants found for them). That beats any description of the product.
3. **Copy (~20%)**: the rules below.

## Structure of a first email: three short paragraphs, never more
1. **Their situation + what Constants is.** Line 1 is a trigger or signal tied to the problem we solve (or, for list-only rows, a line about their job); it doubles as the inbox preview text. The one-line intro follows in the same paragraph. A proof point from `product.proof_points` can go here only if config has a true one; never invent numbers, customer names or results.
2. **Demo line + the ask.** "We can run a search live together and find some hidden gems." then the V's ask: one low-effort question.
3. **Booking line** (every email): "Or grab any time here: {{booking_link}}". The only link in the email.

The footer (name, company, address, opt-out line) is added by the sending tool and doesn't count as a paragraph. Follow-ups (E2, the breakup) are two paragraphs at most.

## Length
- **E1:** 50–80 words for T2/T3, up to 100 for T1 when the personal detail earns it. Sources ranged from under 75 to 125; most landed at 50–90.
- **Follow-ups:** E2 is shorter than E1. The E3 breakup is 2–3 sentences.
- **Reading level:** short words and short sentences, about grade 5–6. The email should read well on a phone without scrolling.

## Voice
- Write from a named person (`sender.name`) in the first person singular: "I", not "we at Constants".
- Don't start the email with "I". Start with them.
- "You/your" should outnumber "I/we".
- Use hedged wording, which reads as human and honest: "looks like", "guessing", "might be off here".
- A peer talking to a peer. No fake enthusiasm, no flattery, no "loved your post!".
- Personalize only on signals that relate to the problem. Never on schools, hobbies, sports teams or location small talk. One exception, T1 only: a hobby they share on their own LinkedIn ([social-research.md](social-research.md)).

## CTAs (pick one per email; every one leads to the demo)
| Type | Example | When to use |
|---|---|---|
| Efficiency | "Interested in cutting the time you spend sourcing? Happy to show you how it works in 20 minutes." | V1 |
| Your role (a question) | "How are you sourcing for hard-to-fill roles right now? If it's mostly manual searching, I'd like to show you a faster way. 20 minutes?" | V2. Answerable in one line |
| Interest | "Would a 20-minute look be useful?" | V3. Gong Labs (304K emails): interest asks book the most meetings on a first cold touch |
| Two times | "{{time_1}} or {{time_2}}, 20 minutes?" | Only in replies, after they show interest. Real open slots on my calendar only |
| Routing | "Is this you, or someone else on the team?" | BD lookalikes where ownership is unclear; E2 or the breakup |
| Booking link | "Or grab any time here: {{booking_link}}" | **Every email (E1, E2, E3)**, after the ask, and every reply to a positive |

The demo is "I'll show you how it works", in the first person (the email comes from the CPO's account). Never refer to the CPO in the third person. Every E1 carries the demo line: "We can run a search live together and find some hidden gems." **Live search yes, promised results no**: "I'll find your next {{open_role}}", "I'll build that list", "you keep the shortlist" and result counts are banned. We haven't searched anything for them, and a promise the demo doesn't keep hurts more than it helps.

**Links:** the booking link is the only link in any email. No website link, no other links, no attachments.

## Subject lines
Researched December 2026. Mostly vendor data, so read it as direction:
- **Short wins.** Gong (85M emails): under 4 words did best. Belkins (5.5M B2B cold emails): 2–4 words opened at 46% vs 34% for 10 words. Lavender: going from 2 to 4 words cut replies about 17.5%.
- **Questions work.** In Belkins' data, question subjects matched personalized ones (about 46% opens).
- **A specific pain beats a vague one.** "struggling with growth?" gets deleted; a pain the reader recognizes for their role gets opened.
- **Curiosity alone backfires.** One summary of Gong's data: curiosity-bait subjects raised opens about 30% but cut replies about 12%. The subject has to be paid off by the first line.
- **Salesy wording costs opens** (Gong: about 18% fewer). "Quick question" is disputed: Hunter found it below average on opens and replies.
- **Opens are a weak measure** (Apple Mail Privacy Protection inflates them), so subjects are judged by replies and demos, not opens.

Our rules:
1. **2–5 words, lowercase.** Six at most.
2. **A question about a problem they'd recognize** is the default for list-only emails: `less time sourcing?`, `lists still manual?`. With a signal, name their thing: `your post on {{post_topic}}`, `hiring a {{open_role}}?`.
3. **The first line pays it off.** If the subject asks "less time sourcing?", the first line is about sourcing time.
4. **Never a vague or bait subject:** no "your hardest role", "a thought", "idea for you", "this caught my eye".
5. **Banned:** "quick question", "checking in", "following up", "touching base", a fake "re:" or "fwd:", the recipient's first name, numbers, `$ % !`, and spam-tier words such as "free", "guarantee" or "offer".
6. **One subject per V within a test** (from `angles.md`), so the A/B result isn't muddied by subjects. Subjects get their own test later, once volume allows.

## Banned words and phrases (auto-reject)
- **Openers:** "I hope this finds you well", "I came across your profile", "I wanted to reach out", "My name is…", "I know you're busy", "Quick question".
- **Follow-up openers:** "Just following up", "Bumping this", "Circling back", "Checking in", "Did you see my last email", "I never heard back", "As per my last email".
- **Buzzwords:** leverage, synergy, seamless, robust, cutting-edge, revolutionary, game-changer, best-in-class, innovative, unlock, empower, supercharge, streamline, holistic, solutions.
- **AI tells:** em or en dashes (use a period or a comma), "It's not X, it's Y", colon reveals ("The result: …"), a question the email then answers itself, three-item lists in sentences, "In today's fast-paced world".
- **Sign-offs:** "Best regards", "Warm regards", "Cheers!". Use the sender's first name, or "Thanks," then the name.
- **Spam-tier words** in a subject or E1: free, guarantee, risk-free, act now, limited time, urgent, winner, $, 100%, no cost, credit card.

## Variation (so no two sends are identical)
- **Angles:** at least 2 live per persona per week; each angle has variants A/B/C that differ in line 1 and the CTA.
- **Spintax** only on the greeting, transitions and sign-off, with 3–5 options each: `{Hi|Hey|Hello} {{first_name}},`. Never spin the value line or the proof. Those words are the ones being tested.
- **Personalized first lines** (every tier) make every send unique by construction.
- **Every merge variable needs a fallback** that still reads naturally, e.g. `{{open_role|the roles you're hiring for}}`. If a required variable is missing and has no fallback, skip the row. Never send a blank.

## Follow-ups (E2 and the E3 breakup)
- Each one **stands alone** (a new reader should understand it) and adds something new: a different angle, a proof point, a resource or a question. Never repeat the E1 argument.
- E2 goes in the same thread with no subject, 3 business days after E1.
- E3 is the **breakup**: a new thread with a short subject, 7 business days after E2. It says plainly it's the last note, offers one-word replies (no / not now / someone else), and keeps the booking link for a late yes. No guilt, no fake deadline, no "close the file".
- If they answer "no", no further contact. "Not now": ask when, set `Next touch` to that date.

## Tests before anything ships
1. **Swap test:** put a different person's name and company in. If it still makes sense, the personalization isn't doing anything. Rewrite line 1. (Doesn't apply to list-only lines, which are about the job by design.)
2. **Segment swap:** read the recruiter email as if a BD person received it. If it still fits, it's too generic.
3. **Deletion test:** delete line 1. If nothing is lost, line 1 was filler.
4. **Phone test:** it fits one phone screen, and the preview (first ~90 characters) makes sense on its own.
5. **Claim test:** every number or claim traces to `config/outbound.config.yaml`.

## QA checklist (score every template; 85+ ships, 70–84 gets one more pass, under 70 is a rewrite)
| Check | Points |
|---|---|
| Line 1 is specific to them and tied to the problem | 20 |
| One clear offer; value in their terms | 15 |
| Proof is specific and real (from config) | 10 |
| One CTA, answerable in 5 words or fewer | 15 |
| Within the length limit; reads on a phone | 10 |
| No banned words, no em dashes, one link only (the booking link) | 10 |
| Subject follows the rules and matches the body | 10 |
| Passes the swap, deletion and claim tests | 10 |

Finally, run it through the `humanize-writing` (or `humanizer`) skill and re-check the score. Humanizing must not add claims.
