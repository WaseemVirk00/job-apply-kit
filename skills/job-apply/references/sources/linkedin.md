Last verified: 2026-12-09

# LinkedIn reference

These notes come from real runs. LinkedIn changes often; if something stops working, check the page with a screenshot first.

## Fresh-job search URL
`https://www.linkedin.com/jobs/search/?keywords=<kw>&geoId=<id>&f_AL=true&f_TPR=r86400`

- `f_AL=true` = Easy Apply only (drop it to find "apply on company site" roles).
- `f_TPR=r86400` = last 24 hours; `r259200` = 3 days; `r604800` = 7 days.
- LinkedIn may redirect to an AI "search-results" page and drop `sortBy`. The filters still apply. Add `&skipRedirect=true` on the `/jobs/search-results/` path if needed.
- The text `location=` parameter is often ignored; use `geoId`.
- Zero results for a 24-hour Easy Apply search is normal for niche roles. Verify by also trying a 3-day window or removing Easy Apply before concluding there is nothing new.

## geoIds (country)
Pakistan 101022442, UAE 104305776, Saudi Arabia 100459316, Qatar 104170880, Kuwait 103239229, Bahrain 100425729, Oman 103619019, UK 101165590, Ireland 104738515, Germany 101282230, Netherlands 102890719, Canada 101174742, Australia 101452733, Singapore 102454443, Malaysia 106808692.
For other places: search once in the UI, then read `geoId` from the URL.

## Opening a job
Use `https://www.linkedin.com/jobs/view/<id>/` and verify title and company; ids on result cards can mismatch.

## Easy Apply flow
1. Click Easy Apply; contact info is usually pre-filled.
2. Resume step: confirm the newest CV is selected.
3. Answer questions from `standard-answers.md`. Numeric fields want plain digits.
4. Uncheck "Follow company". Review, Submit, confirm "Application submitted".
5. Skipping a job after opening the form: close it and choose Discard on "Save this application?".

## Messaging 1st-degree connections (technique that worked)
1. Navigate to the person's profile and wait about 8 seconds.
2. Find the "Message" button, get its position with a JS bounding rectangle, and use a real click (a JS `.click()` is unreliable). Scale coordinates if the viewport and screenshot frame differ.
3. Wait about 4 seconds for the chat box, click in the text area, type the message.
4. Take a screenshot and verify the recipient name and text before pressing Enter.
5. Close the chat window before navigating to the next profile, or the next message can land in the wrong window.
- A compose URL only opens the inbox; use profile pages.
- Grey "hidden" screenshots: just retake.

## Finding recruiters
People search with keywords like "technical recruiter", "talent acquisition" plus the company or city; filter by 1st connections for direct messaging. Skip generalist HR for unrelated industries.

## Reading the inbox
The conversation list is virtualized: scroll items into view with JS and collect them. Sent invitations are at `/mynetwork/invitation-manager/sent/`.

## Limits
- Free accounts: few personalised connection notes per month; plain "Connect" is still available.
- Do not run bulk automation; a human pace avoids account restrictions.
- The built-in browser pane has a tab cap of about 9 and cannot upload files; forms that need a CV upload go to `manual-todo.md`.
