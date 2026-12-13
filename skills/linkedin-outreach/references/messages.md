# LinkedIn messages

Rules for every message:
- **Length:** a connection note is at most 300 characters (LinkedIn's limit); aim for under 200. DMs are 40–70 words, with sentences under 15 words.
- **Facts:** every fact about the person comes from their signal or profile, with a date. Every claim about Constants comes from config.
- **Format:** no emoji, no em dash, no "I came across your profile", no "just checking in", one question per message. Write the way you'd talk.
- **Links:** none in the note. The booking link only appears in Track A DM2, or after a yes.
- **Language:** write in the person's language.

Variables: `{{first_name}}`, `{{post_topic}}` (in their words), `{{post_date}}`, `{{open_role}}`, `{{company}}`, `{{competitor}}`, `{{host_name}}` (config `demo.host_name`), `{{booking_link}}` (config `demo.booking_link`, with UTM `utm_source=linkedin&utm_campaign={{track}}`).

---

## Track A · Demo now

### 0. Public comment (only when they asked a question in public)
Answer the question honestly before anything else. Name 2–3 options that fit their situation, Constants among them, and say what each is good at. No link and no pitch. Being the most useful answer is what earns the accept.
> For {{their use case}}: {{tool 1}} is strong at {{x}}, {{tool 2}} at {{y}}. Constants (I work there) is good when you want to search by plain description and get contact info in one go. Worth trying each on one real role before you commit.

### 1. Connection note
Name what they said, and give a reason to connect that isn't a pitch.

*Recruiter, asked for a tool:*
> Hi {{first_name}}, saw your question about sourcing tools for {{role_type}} roles. I work on Constants, one of the options. Happy to connect and share what we've seen work, including where we're not the fit.

*Recruiter or BD, unhappy with a competitor:*
> Hi {{first_name}}, your post on {{competitor}} {{their complaint, 3–6 words}} hit home for a lot of people. I work on people search at Constants. Would be glad to connect.

*BD, asked for a prospecting tool:*
> Hi {{first_name}}, saw you're comparing prospecting tools for {{their market}}. I'm on the team at Constants. Glad to connect and share an honest take.

### 2. DM1: the next day after they accept
Help in one line, then the demo framed on their own search, then a yes/no question. No link yet.

*Recruiter:*
> Thanks for connecting, {{first_name}}. On your question: {{one honest line that answers it}}.
>
> Easiest way to judge Constants is on a real role. Our CPO {{host_name}} can run your {{open_role}} search live with you in 20 minutes, and you keep the results. Want a link to pick a time?

*BD:*
> Thanks for connecting, {{first_name}}. On {{competitor}}: {{one honest line}}.
>
> Easiest way to compare is on your own list. Our CPO {{host_name}} can build your {{buyer_title}} list live in 20 minutes, with emails, and you keep it. Want a link to pick a time?

### 3. DM2: 3 days later, if there's no reply (the last message)
Send the link this time, keep it shorter, and make it easy to say no.
> {{first_name}}, here's the link in case it's useful: {{booking_link}}. 20 minutes, your {{open_role}} search, the results are yours. If you've already picked a tool, no worries, just say so.

Then stop. Set Stage to `No reply` and leave email to carry on.

---

## Track B · Give first

### 1. Invite: no note
Measured data says a note with no real reason does no better than no note, and a pitch in the note lowers acceptance. Add a note only if there's a real, specific reason, such as a shared group, an event or their post.

### 2. DM1: 24–72 hours after they accept
Offer something free that's about them: we run their search and send the results. Ask about the offer, not about their problem ("is sourcing hard?" measured clearly worse). No demo, no link.

*Recruiter, hiring push:*
> Hi {{first_name}}, saw {{company}} is hiring a {{open_role}}. I can run that search through Constants and send you the top 20 matches with contact info. Want me to?

*Recruiter, agency:*
> Hi {{first_name}}, you place a lot of {{specialty}} roles. If you give me one you're working on now, I'll run it through Constants and send the top 20 with contact info. Useful?

*BD, new in role:*
> Hi {{first_name}}, congrats on the move to {{company}}. If it helps while you build pipeline, I can pull your top 20 {{buyer_title}} accounts with emails through Constants. Want me to?

*BD, hiring SDRs or just funded:*
> Hi {{first_name}}, saw {{company}} is {{signal in 3–6 words}}. I can build a starter list of 20 {{buyer_title}}s with emails for the new team. Want it?

**On a yes:** run the search in Constants (`search_people`; `find_contact` for emails), and send the top 20 within a day. In the same message:
> Here are the 20. There are {{n}} more like them. Our CPO {{host_name}} can walk through the full search with you in 20 minutes and tune it to what you're after: {{booking_link}}

### 3. DM2: 5 days after DM1, if there's no reply
A new angle, now the demo, in fewer words.
> {{first_name}}, or if easier, our CPO can run that {{open_role}} search with you live in 20 minutes. Want a link?

### 4. DM3: 7 days after DM2 (the last message)
> Last note from me, {{first_name}}. If finding {{people they need}} isn't a priority right now, no problem at all, just say so and I'll leave it.

Then stop. Set Stage to `No reply`.

---

## The 6 checks (run them on the batch before showing it)
1. **Only them:** with another person's name in it, would the first sentence still make sense? If yes, rewrite it.
2. **Nothing invented:** every fact is in their signal or profile, dated and theirs (not their company page's or a colleague's). Every claim about us is in config.
3. **Right track:** Track A asks for the demo in DM1. Track B has no demo, no link and no product pitch in DM1.
4. **One question,** answerable in a line.
5. **Varied:** no two messages in the batch open the same way, and no two closing questions share their first six words. Run `humanize-writing` or `humanizer` if the batch reads alike.
6. **Fits:** the note is under 300 characters (show the count), DMs are under 70 words, there's no em dash, and no `{{` is left unfilled.
