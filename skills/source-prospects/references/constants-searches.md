# Constants searches (people search prompts per source)

Write them the way you'd brief a sourcer: persona + company filters + trigger. Adjust titles and sizes from `config/outbound.config.yaml`. Save each search that works in the campaign's Experiment row (`Source query`), and on each row in `constants_search`.

## B - Lookalike: Constants finds them

**Recruiters**
- `Agency recruiters and agency owners in the US at recruiting firms with 2–200 employees placing software engineers`
- `In-house technical recruiters and talent acquisition managers in the US at companies with 50–1000 employees that have 5+ open engineering roles`
- `Talent acquisition leads at US startups that raised funding in the last 6 months and are hiring`
- `Recruiters whose company has had the same role posted for 60+ days` (if Constants can filter by job-post age; otherwise use a job board and resolve in Constants)

**BD**
- `Business development and partnerships people in the US who started their current role in the last 90 days at B2B companies with 11–1000 employees`
- `Heads of sales or founders at US B2B startups that are hiring SDRs or BDRs`
- `BD managers at US companies that raised a Series A or B in the last 6 months`

## A and C: Constants resolves them
For each person found on a post, in a comment, or in a review:
- `{{full name}} {{company}}` or the LinkedIn URL → confirm the match (title and company must agree with the post or review), take title, company domain, location and email.
- No confident match → leave the row unresolved with `notes: constants gap: no match`. Don't guess between two similar people.

## The search we offer to send (V2 "show the work")
Before writing a V2 or T1 email, run the prospect's own search:
- Recruiter: `{{open_role}} in {{city}} with {{key_skill}}, open to new roles` → note the real count `{{n}}` and the top 10–20.
- BD: `{{buyer_title}} at {{icp_description}} in {{region}}` → same.
Never send a count you didn't get from a real search.
