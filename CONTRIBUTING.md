# Contributing to job-apply-kit

Thanks for helping job seekers everywhere. This project is a Claude skill (plain Markdown plus small scripts), so most contributions need no code.

## Ways to contribute (easiest first)
1. **Report that a site changed.** Use the "Site changed or broke" issue form. Say which page, what you expected, and what happened.
2. **Add or improve a region pack** in `skills/job-apply/references/regions/` (CV style, salary and notice norms, work-authorization wording). Copy `_template.md`. See `docs/add-a-region.md`.
3. **Add an eval scenario** in `evals/scenarios/` that checks Claude behaves safely. See `evals/README.md`.
4. **Add a source adapter** (a job board, alert-email format, RSS feed, company career system) in `skills/job-apply/references/sources/`. See `docs/add-a-source.md`.
5. **Translate templates** (outreach messages, profile) into another language under `skills/job-apply/templates/<lang>/`.
6. **Fix docs and typos.**
7. **Improve scripts** in `scripts/` (checks, stats).

## Ground rules (non-negotiable)
Pull requests that weaken any of these are declined:
- Claude answers **only from the user's profile**. It never invents skills, years, degrees, certifications or work authorization.
- It never types **passwords, ID numbers or payment details**, and never solves CAPTCHAs.
- It **sends nothing** (emails, messages, applications) beyond the user's chosen autonomy level.
- The **daily caps** and dry-run mode stay.
- It follows each site's rules and works at a human pace. No bulk scraping, no bot-detection bypass.
- **No personal data** in the repository: no real names, emails, phone numbers, CVs, résumé links, company-internal info or screenshots of private inboxes. Use obviously fake data (see `examples/`). CI scans for this.

## Workflow
1. Open an issue first for anything bigger than a typo or a region/source page.
2. Fork, branch from `main` (`feat/<topic>`, `fix/<topic>`, `docs/<topic>`).
3. Make the change. Keep `SKILL.md` instructions short and imperative; put detail in `references/`.
4. Run the checks locally:
   ```
   python scripts/validate-skill.py
   python scripts/check-no-personal-data.py
   ```
5. Open a pull request using the template. Describe what changed and, for behaviour changes, add or update an eval scenario.
6. One maintainer review is required. Changes to rules, caps or the autonomy levels need two.

## Style
- Commit messages: `type: summary` (`feat`, `fix`, `docs`, `chore`, `eval`), under 72 characters.
- Markdown: sentence-case headings, short paragraphs, tables for comparisons, no emojis.
- Every file in `references/` starts with a `Last verified: YYYY-MM-DD` line. Update it when you re-check the page.
- Use placeholders like `{role}` and `{company}` in templates; never real names.

## Versioning and releases
Semantic versioning (`MAJOR.MINOR.PATCH`) in `.claude-plugin/plugin.json`, with an entry in `CHANGELOG.md` for every release. Behaviour changes to rules are MINOR at least; breaking changes to the `job-search/` file formats are MAJOR.

## Code of conduct
Be kind and constructive. See `CODE_OF_CONDUCT.md`.

## Security
Report vulnerabilities privately as described in `SECURITY.md`.
