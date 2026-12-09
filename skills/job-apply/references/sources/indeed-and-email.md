Last verified: 2026-12-09

# Indeed, company sites and email

## Indeed
- Use the country site that matches the job (for example pk.indeed.com, uk.indeed.com). Be signed in.
- Apply only where it says "Easily apply"; skip external redirects unless the user wants company-site applications.
- Some country sites ask a work-authorization question. Answer truthfully. If an honest "No" ends the application, skip the job. Never answer "Yes" to get through.
- Confirm the default resume on Indeed is the newest CV.

## Company career pages (Greenhouse, Workable, Lever, BambooHR, Zoho, custom)
- Fill every field you can from the profile; stop before upload or CAPTCHA steps and list the link in `manual-todo.md`.
- Do not create accounts or accept terms on the user's behalf without asking. Never enter passwords.
- Record the application in `applied-jobs.csv` only after you see a confirmation.

## Email applications (Gmail connector)
- Draft by default; send only if the autonomy level allows it or the user says go.
- One email per recipient, plain text, role-specific subject: "Application: {Role} - {Name}".
- Attach the CV when the connector supports it: set the attachment to a file reference `sha256:<64 lowercase hex SHA-256>:<absolute path with / separators>` and a filename. Otherwise include a public resume link. Small files only if the connector requires base64.
- Mail clients auto-link names such as "ASP.NET" or "Node.js". Write "ASP .NET" or "Node js" in emails if this happens.
- Do not name the current employer unless asked.
- After sending, check for bounces ("Undeliverable", "Mail delivery failed", full mailbox) and note them in `applied-jobs.csv`.

## Reading replies
Search for company names from `applied-jobs.csv`, words like "interview", "assessment", "your application", "unfortunately", "regret", and bounce notices. Report deadlines (interview links often expire).

## Mailbox cleanup (on request only)
Promotions and newsletters can be moved to Trash. Show counts and categories first, keep job, finance, security and account emails, and prefer Trash over permanent deletion. For very large cleanups the mail web UI's "select all conversations that match this search" is much faster than per-thread calls.
