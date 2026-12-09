# Add a source (job board, alert email, RSS, career system)

A source page teaches Claude how to find fresh postings and apply on one site, within that site's rules.

1. Copy `skills/job-apply/references/sources/_template.md` to `<site>.md` in the same folder.
2. Fill every section:
   - **Last verified** date and the country/region it applies to.
   - **Terms note:** what the site's terms say about automation, and the safe way to use it (the user's own signed-in session, human pace, no bulk scraping).
   - **Fresh-job search:** URL pattern or steps, with filters for "last 24 hours" and "easy apply" if they exist.
   - **Apply flow:** steps, what to verify (title, company, CV selected), how to confirm submission.
   - **Gotchas:** things that broke before and how to avoid them.
   - **Limits:** quotas, tab limits, upload limits.
3. Reference the page from `SKILL.md` section 2 (one line, no long text there).
4. Add an eval scenario if the source has an unusual question or gate (for example a work-authorization question that ends the application).
5. Run `python scripts/validate-skill.py` and `python scripts/check-no-personal-data.py`, then open a PR.

Do not include account details, cookies, tokens or screenshots of real inboxes.
