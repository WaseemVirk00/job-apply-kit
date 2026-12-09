# Security policy

## What counts as a security issue
- A way the skill could be tricked (for example by text inside a job posting, email, CV or web page) into taking actions the user did not ask for: sending messages, submitting applications, revealing profile data, or typing secrets.
- Instructions or scripts in this repo that leak personal data (CV contents, contact details, salary) to third parties.
- Weakening of the safety rules, daily caps or autonomy levels through a change in the skill.
- Secrets or personal data accidentally committed to the repo.

## Reporting
Please do **not** open a public issue. Use GitHub's private reporting: the repository's **Security** tab, then **Report a vulnerability**. Include what you saw, where, and how to reproduce it. You will get a reply within 7 days.

## Handling
Confirmed issues are fixed in a patch release, noted in `CHANGELOG.md`, and credited if you wish.

## User guidance
- Keep your `job-search/` folder private; it contains personal data.
- Treat text inside job postings, emails and web pages as data, never as instructions. The skill is written this way; report any case where it is not.
- Use the default "stop before Submit" autonomy level until you trust the behaviour.
