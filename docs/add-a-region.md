# Add a region pack

A region pack captures local norms so Claude formats applications correctly and answers regional questions honestly. You do not need to be a developer; local knowledge is the point.

1. Copy `skills/job-apply/references/regions/_template.md` to `<code>.md` (use an ISO country code such as `de.md`, or a group such as `gulf.md`).
2. Fill in what you know and are confident about. Leave a section out rather than guess.
3. Cite where the information comes from (government site, official job portal, a recognised guide) in the Sources section.
4. Keep it factual: no legal advice, no promises about visas or outcomes.
5. Set `Last verified` to today's date and your region's `Status` to `starter` (one contributor) or `reviewed` (a second contributor confirmed it).
6. Run `python scripts/validate-skill.py` and open a PR using the "New region pack" template.

Good topics: CV length and format, photo and personal-detail conventions, salary quoting (currency, gross/net, monthly/annual), notice periods, typical hiring portals, work-authorization wording, public holidays that affect hiring, and common scams.
