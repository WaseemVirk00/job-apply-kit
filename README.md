# Job Apply Kit

A reusable Claude skill that runs your job search day after day: it learns your profile once, finds fresh jobs, applies only where you truly fit, tracks everything, drafts recruiter messages and checks replies.

It works for any profession and country. Nothing in this kit is tied to one person; your facts live in a `job-search/` folder you fill in on first run.

## What you need
- Claude with a browser tool (the built-in browser pane or Claude in Chrome), signed in to the job sites you want to use (LinkedIn, Indeed). You sign in yourself; Claude never types passwords.
- Optional: the Gmail connector for sending/reading job emails and attaching your CV.
- Your newest CV (PDF) and, if you have one, a public link to it.

## Install
Pick one:

1. **As a Claude Code skill (recommended).** Copy this whole folder to `~/.claude/skills/job-apply/` (Windows: `C:\Users\<you>\.claude\skills\job-apply\`). Keep `SKILL.md` at the top of that folder, with `templates/` and `references/` beside it.
2. **As a project.** Put this folder in any workspace and tell Claude: "Read job-apply-kit/SKILL.md and set up my job search."

## First run
Say: **"Set up my job search"** and give Claude the path to your newest CV (PDF or Word).

1. **CV import:** Claude reads the CV and drafts your profile: contact city, employers, education, languages, and years per skill calculated from your job dates (it shows the arithmetic). It does not store date of birth, ID numbers, photo, marital status or street address.
2. You correct the draft in one pass.
3. Claude then asks only what a CV can't tell it: skills you do NOT have, target roles and regions, salary, notice period, sponsorship, how much it may do on its own, and your daily caps.

No CV file? Claude falls back to a short interview.

## Daily caps
To protect your accounts and keep applications targeted, Claude stops each action type at a daily cap. Defaults:

| Action | Per day |
|---|---|
| Applications | 15 |
| Messages to recruiters | 20 |
| Connection requests | 10 |
| Emails sent | 10 |

- Counts come from `applied-jobs.csv` and `outreach-log.csv`, so keep them up to date (Claude does it automatically).
- When a cap is reached, leftover good matches go into the "Next round queue" in `manual-todo.md` for tomorrow.
- Say "allow 25 today" to raise a cap for one day (hard ceilings: 50 applications, 40 messages). Say "dry run" to search and report without submitting or sending anything.

## Every day
Say one of these:
- **"Run today's job round."** Searches only new postings, applies per your autonomy level, updates the trackers, reports.
- **"Run today's job round but short."** Fewer searches, same rules.
- **"Message recruiters for <role>."** Drafts or sends personalised outreach.
- **"Check my job replies."** Reads Gmail/LinkedIn for answers, interviews and bounces.
- **"Show my job stats."** Totals of applied/skipped by platform and region.

## Files Claude keeps (in `job-search/`)
| File | Purpose |
|---|---|
| `profile.md` | Your facts, real skills, NO-list, CV name, autonomy level |
| `standard-answers.md` | Salary, notice, relocation, sponsorship answers |
| `applied-jobs.csv` | Every application: date, platform, company, role, location, notes |
| `skipped-companies.md` | Rejected postings and why (never reopened) |
| `manual-todo.md` | Things only you can do (CV uploads, interviews, sign-ins) |
| `recruiters.md` | Outreach notes, replies and follow-up dates |
| `outreach-log.csv` | One row per message, connection request or email (feeds the daily caps) |
| `outreach-messages.md` | Your message templates |

## Safety and honesty
- Claude answers only from your profile and skips jobs when an honest answer would end the application.
- It never enters passwords or ID numbers, solves CAPTCHAs, or sends emails/messages unless you chose that autonomy level.
- Review what it submits. You are responsible for your applications.
- Respect each site's terms and rate limits; this kit works at a human pace in your own signed-in session.

## Disclaimer
This is an independent, community kit, not affiliated with or endorsed by LinkedIn, Indeed, Google or Anthropic. Some job sites restrict automated activity in their terms, and using automation on your account can lead to warnings or restrictions. You use this kit at your own risk, and you are responsible for what is submitted in your name and for following each site's terms. The safest way to use it is the default mode: Claude fills forms and you press Submit. Keep volumes low and human-paced.

## License
MIT, see `LICENSE`.

## Privacy
Your `job-search/` folder holds personal data (contact details, salary). Keep it private. Do not commit it to a public repository. The skill folder itself contains no personal data and is safe to share.

## Customising
Edit `SKILL.md` sections 4 (rules) and 2 (routine) to change behaviour. Add region-specific notes to `references/`.
