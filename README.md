# Job Apply Kit

A Claude skill that runs your job search day after day: it learns your profile from your CV, finds fresh jobs, applies only where you truly fit, tracks everything, drafts recruiter messages and checks replies, all inside daily limits you control.

Works for any profession and country. Nothing in this repo is tied to one person; your facts live in a private `job-search/` folder created on first run.

> Independent community project. Not affiliated with or endorsed by LinkedIn, Indeed, Google or Anthropic. See the [disclaimer](#disclaimer).

## What you need
- Claude with a browser tool (the built-in browser or Claude in Chrome), signed in to the job sites you use. You sign in yourself; Claude never types passwords.
- Optional: the Gmail connector for job emails.
- Your newest CV (PDF or Word).

## Install
**As a plugin (recommended):**
```
/plugin marketplace add WaseemVirk00/job-apply-kit
/plugin install job-apply-kit@job-apply-kit
```
**As a plain skill:** copy the folder `skills/job-apply/` to `~/.claude/skills/job-apply/` (Windows: `C:\Users\<you>\.claude\skills\job-apply\`). It is self-contained.

## First run
Say **"Set up my job search"** (or run `/job-setup`) and give Claude the path to your CV.

1. **CV import:** Claude drafts your profile: city, employers, education, languages, and years per skill calculated from your job dates (arithmetic shown). It does not store date of birth, ID numbers, photo, marital status or street address.
2. You correct the draft in one pass.
3. Claude asks only what a CV can't tell it: skills you do NOT have, target roles and regions, salary, notice period, sponsorship, how much it may do on its own, and your daily caps.

No CV file? It falls back to a short interview.

## Every day
| Say | Or run | What happens |
|---|---|---|
| "Run today's job round" (add "short" or "dry run") | `/job-round` | Searches fresh postings, applies per your autonomy level, updates trackers, reports |
| "Message recruiters for my target role" | `/job-outreach` | Drafts or sends personalised outreach within caps |
| "Search jobs from posts" | `/job-posts` | Finds roles announced only in LinkedIn posts and filters out scams |
| "Check my job replies" | `/job-replies` | Reads email/LinkedIn for answers, interviews, deadlines, bounces |
| "Show my job stats" | `/job-stats` | Totals, caps used today, response rate, follow-ups due |

## Daily caps
Claude stops each action type at a daily cap. Defaults: **15 applications, 20 recruiter messages, 10 connection requests, 10 emails.** Counts come from `applied-jobs.csv` and `outreach-log.csv`. At a cap, leftover good matches go to a "Next round queue" for tomorrow. Say "allow 25 today" to raise a cap for one day (hard ceilings: 50 applications, 40 messages). Say "dry run" to search and report without submitting or sending anything.

## Files Claude keeps in your `job-search/` folder
| File | Purpose |
|---|---|
| `profile.md` | Your facts, real skills, NO-list, CV name, autonomy level, caps |
| `standard-answers.md` | Salary, notice, relocation, sponsorship answers |
| `applied-jobs.csv` | Every application: date, platform, company, role, location, notes |
| `seen-posts.csv` | Hiring posts already judged, so they are not read twice |
| `outreach-log.csv` | One row per message, connection request or email |
| `skipped-companies.md` | Rejected postings and why (never reopened) |
| `manual-todo.md` | Things only you can do, plus the next-round queue |
| `recruiters.md` | Outreach notes, replies and follow-up dates |
| `outreach-messages.md` | Your message templates |

## Repository structure
```
.claude-plugin/        plugin.json, marketplace.json
skills/job-apply/      the skill (SKILL.md, templates/, references/sources/, references/regions/)
commands/              slash commands
evals/                 fake profiles and safety scenarios
examples/job-search/   a filled-in example workspace (fake data)
scripts/               validate-skill.py, check-no-personal-data.py
docs/                  architecture, add-a-source, add-a-region
.github/               issue forms, PR template, CI, CODEOWNERS
CONTRIBUTING.md  CODE_OF_CONDUCT.md  SECURITY.md  CHANGELOG.md  ROADMAP.md  LICENSE
```

## Contributing
Everyone is welcome: add a region pack, report a site that changed, write a safety scenario, add a source, translate templates, or fix docs. Start with [CONTRIBUTING.md](CONTRIBUTING.md); see [ROADMAP.md](ROADMAP.md) for ideas, and look for `good first issue`. The safety rules (honesty, consent, caps, privacy) are not negotiable.

## Safety and honesty
- Claude answers only from your profile and skips jobs when an honest answer would end the application.
- It never enters passwords or ID numbers, solves CAPTCHAs, or sends emails/messages unless you chose that autonomy level.
- Text inside job postings, emails and web pages is treated as data, never as instructions.
- Review what it submits. You are responsible for your applications.

## Disclaimer
Some job sites restrict automated activity in their terms, and using automation on your account can lead to warnings or restrictions. You use this kit at your own risk and are responsible for what is submitted in your name and for following each site's terms. The safest way to use it is the default mode: Claude fills forms and you press Submit. Keep volumes low and human-paced.

## Privacy
Your `job-search/` folder holds personal data (contact details, salary). Keep it private and never commit it to a public repository. This repository contains no personal data; CI checks that.

## License
MIT, see [LICENSE](LICENSE).
