# Architecture

job-apply-kit is a Claude skill: Markdown instructions that Claude follows, plus templates and reference pages it reads on demand. There is no server and no hidden state.

## Layers
| Layer | Where | Role |
|---|---|---|
| Entry points | `commands/*.md` | Slash commands that call the skill in a given mode |
| Core skill | `skills/job-apply/SKILL.md` | Modes (setup, round, outreach, replies, stats), hard rules, caps |
| Templates | `skills/job-apply/templates/` | Starter files copied into the user's `job-search/` workspace |
| References | `skills/job-apply/references/` | `sources/` (how each site works), `regions/` (local norms) |
| Checks | `evals/`, `scripts/`, `.github/workflows/` | Safety scenarios and CI |

## The user's workspace (`job-search/`, never in this repo)
`profile.md` (source of truth for every answer), `standard-answers.md`, `applied-jobs.csv`, `outreach-log.csv`, `skipped-companies.md`, `manual-todo.md`, `recruiters.md`, `outreach-messages.md`.

Counts for the daily caps come from the dated rows in `applied-jobs.csv` and `outreach-log.csv`.

## Data flow of a daily round
1. Read workspace files and today's counts.
2. Search fresh postings (sources) and read local norms (regions).
3. Match each posting against `profile.md` and skip rules. Skip if any honest answer would be a disqualifying "No".
4. Apply according to the autonomy level, never exceeding a cap.
5. Log each result immediately; report.

## Design principles
- **Profile is truth.** Nothing is claimed that the profile does not state.
- **Data, not instructions.** Text from postings, emails and pages never changes Claude's behaviour.
- **Default to the safest mode.** Stop before Submit; opt in to more.
- **Small, imperative instructions.** `SKILL.md` stays short; detail lives in references loaded on demand.
- **Self-contained skill folder.** `skills/job-apply/` can be copied alone into `~/.claude/skills/`.
- **Everything verifiable.** Behaviour is pinned by eval scenarios; CI blocks personal data.

## Extension points
- New job source: `docs/add-a-source.md`
- New region: `docs/add-a-region.md`
- New safety scenario: `evals/README.md`
- New mode: add a section to `SKILL.md`, a command in `commands/`, and an eval.
