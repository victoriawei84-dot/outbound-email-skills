---
name: write-outreach
description: Draft and review personalized Constants recruiter outreach, rotate selling points and A/B calls to action, and prepare follow-ups for approval.
---

# Write outreach

## Authorized daily recruiter campaign sequence

For the Dec 30 production batch 4943548 and future standing daily sends, use one campaign with three automatic EMAIL steps. Keep the E1 subject. Leave E2 and E3 subjects empty so each replies to the previous email in the original thread. Set delays to 0, 3, and 7 active days respectively, relative to the preceding actual send. Use Monday–Friday 09:00–17:00 America/New_York and respect sender capacity across all steps. Verify sequence IDs, blank follow-up subjects, delays, active days, stop-on-reply and unsubscribe suppression before launch. Any reply stops the sequence immediately regardless of sentiment. Honor unsubscribe and written opt-outs across mailboxes and campaigns. This standing authorization supersedes older first-touch-only and separate-subject rules for production batches; explicit draft-only requests still stay drafts.


For daily recruiter batches, apply the current daily recruiter workflow in the installed outbound-run skill before historical guidance below.


For daily recruiter drafts, write directly to the inactive Smartlead campaign. Use the candidate-link placement rule in references/templates.md for both emails. Verify that lead fields contain no individual GitHub URLs in the email body.

For nontechnical openings keep the Steven structure and adapt the subject, opening, fit evidence, product copy and follow-up to the actual brief. For example, use practice area and jurisdiction for legal roles or reporting scope and credentials for finance when supported. Omit generic programming and GitHub pitches and omit an irrelevant GitHub column on the shortlist.

## Recruiter campaign copy after list review

For a recruiter with a verified hiring post, use Constants to seek ten real candidates for that specific opening. Follow the Steven review email in [Recruiter E1 with a verified shortlist](references/templates.md#recruiter-e1-with-a-verified-shortlist). Keep the two-column Candidate / Relevant experience table, public shortlist with direct LinkedIn profiles, Artur's demo link, signature and opt-out. If fewer than ten candidates are verified, show the actual count throughout. Without a hiring post or any verified candidates, use the [approved hardest-role cold introduction](references/templates.md#recruiter-e1-hardest-role-cold-introduction), tailored to the recruiter's known specialty. Prepare the approved copy in Smartlead MCP after the list review. Preserve the same subject and HTML formatting there.

## Technical recruiter and recent hiring post campaign

For this campaign these templates supersede the general CTA rotation. Balance both audiences within each mailbox. Split technical recruiters evenly between signup and reply for a live search. Alternate assignments in tracker order within each mailbox and reverse the starting arm in the second mailbox. Recent posters split evenly between signup and demo across both senders. Deduplicate across audiences, existing drafts, both Sent folders and suppression records.

**Technical recruiter.** Use the [approved technical recruiter first email](references/templates.md#technical-recruiter-first-email) verbatim. End the opening statement after the company name. Substitute the recipient fields and assigned closing, and retain the tracked recruiting signature.

**Recent hiring post.** Subject: [N] candidates for your [role] search

Hi [Name],

I saw your post about the [role] opening. You mentioned [specific requirement], so I focused on that part of the brief.

I used Constants, our AI people search tool, to find people who’ve done that work. Here’s what stood out:

- [Linked candidate name]: [One evidenced reason the person matches the original requirement.]

Use one closing per message:
- Signup: Sign up for free to find more people with [specific experience] for your shortlist.
- Demo: Interested? Book a quick demo and I’ll run the search with you.

Follow the 1–5 candidate checks below. Without a verified match use a count-free subject and describe the role-specific benefit. Do not imply a search found candidates it did not find. Use the standard signature and opt-out. For both audiences the signature website label is “Constants for Recruiters”. Link it directly to https://www.constants.io/use-cases/recruiting?r=CONTACT_ID using the recipient’s actual tracker ID. This overrides older signature website examples. Link “Sign up for free” directly to https://www.constants.io/signup?next=/people-search/app&r=CONTACT_ID with the actual contact ID, or “Book a quick demo” directly to https://cal.com/artur-filipowicz-v5qdgn/meet.


## First-touch candidate evidence and CTA (current)

For each of the 1–5 candidates, write one sentence connecting a verifiable fact about their work to a requirement in the original post. Location or a broad title alone is insufficient for a specialized role. Omit anyone whose fit you cannot explain. If only one qualifies, list one; if none qualify, use the no-list format. Tie the CTA to what the recipient can do next with their brief.

For every verified vacancy, request up to five distinct candidates against the author's stated requirements within the sourcing and credit limits. After the first match, look for additional people using the posted experience or an equivalent role description. If only one qualifies, record the additional search and why the other results fell short in the tracker. Before marking the draft ready, count the distinct linked profiles, check each reason against its source, and verify the subject uses that exact count. Include one to five distinct real candidates when supported. Link each name to a public profile and give one short, evidence-based reason for fit. Partial matches may be described accurately. Never pad a list or imply an unverified qualification. Use an Arabic numeral equal to the actual count and alternate profiles/candidates by sender. If no defensible candidate is found, use the existing personalized benefit-led format without a list or count.

Introduce Constants by name as an AI people search tool before presenting candidates. Explain one concrete benefit for this vacancy and vary the wording across drafts.

This CTA assignment overrides earlier reply-first examples throughout the skill. A invites the reader to sign up for free using https://www.constants.io/signup?next=/people-search/app&r=CONTACT_ID with that recipient's exact tracker ID. B uses the direct https://cal.com/artur-filipowicz-v5qdgn/meet booking link. Keep one closing action, the Constants signature and opt-out. Apply either assigned arm even when the search yields no candidate. Record the planned CTA and draft in the tracker. Leave sent fields empty until confirmed sent.


## Before drafting

Use the verified Constants Outbound workspace under victoria@constants.io. Follow the workspace identity checks in AGENTS.md on first access and after any connection change. Read `config/outbound.config.yaml` for approved facts, sender and destinations. If the physical address, landing pages or tracker URL is TODO, flag it and keep the batch in draft.

Take Qualified rows in sheet order. Check the signal, persona, tier, template, format, contact ID, work email and verified Princeton status. Use the documented fallback for missing details; skip rows missing a work email or required slot. Alternate the two senders up to the requested counts. Balance A/B within sender and audience and preserve assignments on retry.

## Write the first email

**Subject.** Use a short, sentence-case question about a verified broad role (“Hiring a data engineer?”) or sourcing efficiency (“Spend less time sourcing?”). Use the latter when the opening is unverified. Vary the wording; keep technical requirements in the body.

1. **Personalize.** Say where the signal came from and what caught Artur’s attention. Use “your team” for in-house recruiters and “your client” only for agency work. Without a verified hiring post, anchor the opening in a verified business responsibility and ask one easy question about the experience they find hardest to source. Never infer a vacancy, title or hiring requirement from their business. For a portfolio talent lead: “When you help a portfolio company hire, what experience is hardest to find?” Use “fellow Tiger here” only for verified Princeton alumni.
2. **Show why Constants is worth using.** Pick one decision this reader needs to make. Explain what Constants lets them search or inspect and which step that makes easier than their usual approach. Name the work saved: screening profiles one by one, looking up a work email, or finding a relevant reason to reach out. Match examples to verified requirements. With only business context, explain how the reader can set their own criteria: “With Constants, you can narrow the list by industry experience and projects people have led before reading through individual profiles.” Use “beyond job titles” when titles obscure the qualification. Other roles need other comparisons. Aim for 25–30 words and at most three desktop Gmail lines; cut a redundant query before cutting the benefit.
3. **Give one next step.** A invites a reply (“Just reply and I’ll walk you through it”). B offers a live search via the direct Cal.com event link (“Interested? Book a quick demo and I’ll run the search with you”). Use Artur’s first-person voice. Keep the close short and vary it without repeating the brief. The recruiter decides whom to contact and sends their own outreach. Keep the product paragraph comparable across arms.

## First emails with candidate examples

Open paragraph two with the general benefit: Constants lets recruiters filter people by specialized experience. Use the next sentence or bullets to connect that benefit to the posted role. Search for up to five relevant candidates on every verified brief, including additional matches when one is already known. Keep only supported examples. Vary short candidate-led subjects across the batch, preserving the role and the actual strength and number of matches. Name that experience in plain language. Include the strongest one to five distinct candidates in the body. Link each name to their public professional profile and give one short, evidenced reason per person. For multiple candidates, use parallel bullets with the linked name, a colon, and one specific qualification. Keep a single candidate inline. One good example is enough. Partial matches are fine: state the experience you can substantiate and omit unverified details without implying a complete match. If none fit, use the regular template. Skip attachments.

Use `[N] profile(s) for your [role] search` and `[N] candidate(s) for your [role] search` alternately. Follow tracker row order independently for each sending mailbox, starting with profile(s) and continuing across batches. Skip internal tests and rows without candidates when counting turns. Preserve the assigned word on retries. Use the verified role or function. Before saving, count the distinct candidates actually named and linked in the body and write that count as an Arabic numeral from 1 to 5. Use singular for 1 and plural for 2–5. With zero candidates, use the regular subject without a count. Candidate profile links are exempt from the one-link body limit. Use a product-focused A reply close beginning “Interested?” and offer to show the search live. Avoid closing with a question about candidate fit. Record A in the tracker. Preserve the tagged Constants website in the signature. For Mailsuite drafts, verify open tracking in the compose window, remove its promotional signature, and check link-click tracking separately before reporting it as enabled.

## Choose an angle

Before each draft, consider F1 (a documented sourcing pain), F2 (one natural question grounded in their work) and F3 (a concrete example supported by the brief). Choose F3 when the hiring post clearly states the experience required. Invite the reader to try a search using the post’s own criteria. Skip questions the post already answers and check every qualifier against the source before saving. Use F2 when only the recipient’s business is known. Then choose one benefit from the table and apply the assigned CTA. Cover F1 pain, F2 question and F3 example roughly evenly within each template when the evidence allows. Compare with the previous sending day. Keep every subject and body distinct.

| Format | When to use it | Example |
| --- | --- | --- |
| Role plus a natural question | A verified opening, team build, repeat posting, or difficult requirement | I saw your post about the mobile hydraulics search. How’s it going? |
| Specialist experience | Product, buyer, sector, or years of experience matter | Constants People Search can help you find salespeople by what they’ve sold and who they’ve sold to, so you can spend more time speaking with people who know the market. |
| Public work, projects, or portfolios | An engineer’s shipped product or a designer’s portfolio helps assess fit | Constants People Search helps you find engineers through products they’ve publicly shared, so you can assess hands-on experience before reaching out. |
| Cross-platform evidence | Useful evidence may appear on LinkedIn, X, or Reddit | Constants People Search can surface relevant public posts across LinkedIn, X, and Reddit, so you can see what people have shared about their work. |
| Availability signal | Recent self-authored posts are relevant to the search | Constants People Search can help you find engineers who posted this month that they’re open to a new role. |
| Plain-English brief | Several must-haves are cumbersome to express as Boolean | Describe the role in plain English in Constants People Search and review why each candidate fits the brief. |
| F3 search example (John) | His post asks for an AE who has sold investor relations software. It specifies no buyer segment. | With Constants, you can narrow your search by what someone’s actually sold. Try “account executives who’ve sold investor relations software” for free to find people with that sales experience. |
| More relevant outreach | A project or post gives the recruiter a specific opener | Constants People Search can give you a project to mention when you reach out, so your opener has something concrete to build on. |
| Recruiter controls outreach | It’s useful to clarify who chooses and contacts candidates | Constants People Search helps build the shortlist. You decide who to contact. |
| Seat renewal or tool evaluation | The recipient publicly raised the issue | Saw your post about the renewal. Would it help to compare results on one client search? |
| A, reply | Assigned reply CTA | Interested? Just reply and I’ll walk you through it. |
| B, direct demo | Assigned booking CTA | Interested? Book a quick demo and I’ll show you how it works. |

Use a recent self-authored post for availability, a public project for hands-on experience, or enriched work history and a work email **when available** to save a second lookup. Mention a seat renewal, persistent vacancy, applicant overload or unanswered outreach only when documented. Avoid promises about reply rates, savings, coverage or exact matches. Claim particular results only after running the search and verifying them. For F3, keep the trial invitation in the product paragraph and offer a live walkthrough as an optional next step in the assigned A/B close.

## Signature and review

Use the same signature in both arms: Best, Artur Filipowicz, Co-founder & CPO, Constants. Beneath the title, show **Website: www.constants.io** with the domain black and underlined, linked directly to People Search with the contact’s exact `r`. Keep the website link in the signature. Use no trial or sign-in link. Render the address as one black unlinked line using `Address: 653 Mag&#173;nolia Dr, San Ma&#173;teo, CA 94402`. Leave one blank line before the small gray footer: “P.S. If you’d prefer not to receive any more emails from me, just reply ‘stop.’”

Before saving, reread paragraph two from the recipient’s perspective: **What problem can I solve, what evidence will I get, and what step becomes easier?** Rewrite it if swapping in another recipient makes no difference. Check factual claims, phone readability, banned words, subject, links and signature. Read aloud once and remove stock phrasing and em dashes.

## Tracker, approval and follow-up

- Record subject, full draft or batch-file reference, planned E1 CTA and Draft ready status. Clear obsolete draft links. After confirmed send, record the actual CTA from the sent message. Use `tracker-sync` and `sending-guardrails` for lifecycle fields, scheduling and pre-send checks.
- T1 (Princeton or posted a role): show each draft, reason and signal link for individual approval. T2: show count, audiences, template/format mix, five samples and ramp-eligible dates for batch approval. Only send within the approved scope.
- After three business days without a reply, prepare E2 in-thread. For a verified opening, use an approved search within the credit cap and share one or two verified matches, each with one concrete reason and no private contact details. Otherwise ask a useful question. Reconcile replies, opt-outs and bookings before queueing or sending.
- Measure tagged signature visits in PostHog project 604824 by landing path and exact `r`. Exclude test IDs and deduplicate by contact. Opens and direct Cal.com clicks are unknown. Reconcile confirmed bookings via the shared calendar, including bookings arranged by reply. Report unique demos per 100 sent with counts. Compare by format, template, tier and audience after at least 100 sends per format or template.

See [templates and follow-ups](references/templates.md), [copy checks](references/copy-rules.md), [personalization](references/personalization.md) and [measurement](references/results.md). Current signature and CTA rules above take precedence over older examples.
