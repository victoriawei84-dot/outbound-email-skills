---
name: write-outreach
description: Write the cold emails for Constants mass email outbound. Builds each person's first email from their template (signal), their format (F1 Pain, F2 Question, F3 Example, rotated so no two emails of a day match) and the Princeton overlay ("fellow Princeton alum here"), in 3 short paragraphs (personal; what Constants is and why it's better, with an example sentence; free to try + demo link) and Artur's signature, plus the follow-up lifecycle. Prepares the T1 review queue and the T2 batch for approval. Use for "write the emails", "draft today's batch", "show me the T1 drafts", "which format is winning", "new template" or "make this sound more human".
---

# Write outreach

## Current operating rule

Use Recruiter ICP language only when supported by the recipient’s evidence. For a repeated vacancy, open with the role and ask what requirement has been difficult to find. For irrelevant applicants, show how a brief returns a shortlist with a reason for each match. For low replies, show how a candidate’s work gives the recruiter a specific opening line. Mention seat costs only if raised by the prospect. Never attribute sample quotes, costs or response rates to someone else. Avoid leading with Boolean strings, Claude, or unverified claims of superior data. Preserve assigned A/B/C ending, team voice and three paragraphs.


Use dedicated Contacts columns Planned E1 CTA and Sent E1 CTA. Assign A (reply only), B (trial + demo), or C (demo only) before drafting. Use Unassigned until a decision is made. Populate only links actually planned: A neither, B both, C demo only. When a draft changes, update its plan and remove unused draft links. On confirmed send, record the actual variant from the sent message and preserve it. Leave inapplicable visit metrics blank; report N/A rather than zero. Track confirmed signups and bookings for all variants, including bookings arranged by reply.


Current first email: three short paragraphs. First personalize from the verified hiring post or alumni background. Second explain Constants with one plain-English example relevant to the role. E1 has three CTA variants. A (Gary) has no links: “If this is something that interests you, respond to this email. We will be more than happy to run a live search to show you the process.” B (Erin) has two links: “Interested? It’s [free to try]. We’re also happy to run a live demo. [Book a time here].” C (Jon) has one booking link: “Interested? [Grab a time here] and we can run a live demo using your search.” Hyperlink the bracketed phrases using that contact’s tracked URLs. Keep Artur’s signature as the last line of the draft; omit the address and its placeholder. Record the variant and keep it stable across retries. Balance new assignments in shuffled groups of three within audience and sender.


Use first-person plural for the team (we, our, us), with Artur's individual signature. Follow the greeting with three short paragraphs: the recipient's sourcing situation, a plain-English example tailored to their search and what they get back, then the assigned CTA. Use clickable anchor text in B and C. Use the alumni greeting only with verified education. Check the previous sending day's drafts and vary the opening, question and search example while preserving factual claims and the assigned CTA across days.

## Current direct Gmail workflow

Apply the direct Gmail pre-send check and tracking rules in sending-guardrails. Use the configured physical-address footer on every email. Record opens as unknown. Keep trial visits, demo-link visits and confirmed bookings separate; missing telemetry stays unknown. Report unique booked demos per 100 sent and show the underlying counts. Apply these rules whenever legacy examples assume an add-on.

## Constants workspace

Use only the Constants Outbound workspace under victoria@constants.io for Constants outreach. Before the first operation in each session and after any account, workspace, or connection change, verify the active workspace on the same access route. In the sidebar, check the account and selected workspace name. For MCP, use a read-only workspace identity check or compare distinctive saved lists with the verified dashboard (previously Princeton headhunters and Outbound). If the connector shows only R-S1 or its workspace is ambiguous, use the verified sidebar instead. If neither route can be verified, pause Constants operations. Credit balances and list counts change and are not identifiers.


Read first, every time:
- `config/outbound.config.yaml`: product facts, sender, CTA, formats. **Use no claim that isn't in it.** If `sender.physical_address`, `cta.landing_pages` or `tracker.url` is still `TODO`, drafts can be written but nothing is approved for sending; say what's missing.
- `references/templates.md`: the templates, formats, Princeton overlay and follow-ups.
- `references/copy-rules.md`: subjects, banned words, tests.

## Principles
1. **It's mass email, so it has to read like one person wrote to one person.** A personal first line on every email: their signal, or a true line about their job.
2. **Artur's voice, from his account.** "We're building Constants." Never Artur in the third person. Signed `Best,` / `Artur Filipowicz` / `Co-founder & CPO, Constants`.
3. **A tool they run themselves.** Say so plainly; they still do the outreach.
4. **Give before asking.** The offer is a live run on their real search ("we can run it live together and find some hidden gems"), and a free account with the tracked link. Never a promised result.
5. **Every email of the day is different** (rotated format + rotated wording), and each format is measured by replies.

## Steps (per batch)
1. **Read the rows** with Status `Qualified`: Tier, Template, Format, Princeton, Signal, Persona, ID.
2. **Build the two links:** the tracked link = `cta.landing_pages[Persona]` (or `cta.default_landing`) + `?r={ID}`, written to the row's `Tracked link`; the demo link = `demo.booking_link` + `?utm_content={ID}`.
3. **Draft E1** from template × format, with the Princeton overlay if the row says Princeton. Fill every slot from the row; use the fallbacks; skip a row with a missing required slot.
4. **Write the subject** (`copy-rules.md`, Subject lines): sentence case; says what the email is about (their role, or finding candidates faster); passes the self-check (clear? want to open? human? no promise?); never a bare company name; unique across the day; reserve the Princeton subject for verified alum Erin in this campaign.
5. **Run the tests** in `copy-rules.md` (swap, phone, claim, banned words, no em dashes). Then a humanize pass (`humanize-writing` or `humanizer`) that adds nothing.
6. **Check the day's set:** no two bodies or subjects identical; F1, F2 and F3 roughly a third each within every template.
7. **Write to the tracker** (`tracker-sync`): Subject and Status `Draft ready`; the full draft in the row (or the batch's draft file the sending tool imports).
8. **Hand off for approval:**
   - **T1** (Princeton or posted a role): show each draft with its reason and the signal link. The user approves or edits each; Status `Approved`.
   - **T2:** one batch summary (count, audiences, templates × formats, 5 sample emails, the send dates the ramp allows). One approval covers the batch; then the sending tool sends automatically within the window. Status `Approved` for every row.
9. **Follow-ups** are loaded with E1 as the sequence (E2b, E3). E2a (sample search after a click) is drafted only when the tracker shows a click and no signup, and only for T1, with the user's OK.

Claude never sends anything without the user's approval for that specific batch or that T1 email.

## Reading results
`references/results.md`: replies, positive replies, clicks, signups and demos by **format**, **template**, **tier** and **audience** (Princeton vs not). A format or template needs 100+ sends before it's called.

## Output
For T1: each draft, its subject, its reason, its signal link. For T2: the batch summary and samples, then "Approve all N? Name any to drop." Always say what's still `TODO` in config.

## References
| File | What's in it |
|---|---|
| [templates.md](references/templates.md) | Templates, formats F1–F3, Princeton overlay, follow-ups |
| [copy-rules.md](references/copy-rules.md) | Structure, subjects, banned words, tests, QA |
| [personalization.md](references/personalization.md) | Where the first line comes from, and what never to use |
| [results.md](references/results.md) | What we count and how to call a winner |
