# Changelog

All notable changes are listed here. Format based on Keep a Changelog; versions follow semantic versioning.

## [0.2.0] - 2026-12-09
### Added
- CV import during setup (years per skill computed from dates; sensitive fields never stored).
- Daily caps (applications, messages, connection requests, emails), dry-run mode, `outreach-log.csv`, next-round queue.
- Stats mode.
- Plugin layout (`.claude-plugin/`, `skills/`, `commands/`) with slash commands `/job-setup`, `/job-round`, `/job-outreach`, `/job-replies`, `/job-stats`.
- Contributor scaffolding: CONTRIBUTING, Code of Conduct, Security policy, issue and PR templates, CI checks.
- Evals (fake profile and safety scenarios), example workspace, region pack template with starter packs.
- Docs: architecture, add-a-source, add-a-region.

### Changed
- Skill moved to `skills/job-apply/`; templates and references now live inside it so the skill can be copied on its own.
- Source references moved to `references/sources/`.

## [0.1.0] - 2026-12-09
### Added
- First public release: skill, templates, LinkedIn and Indeed/email references, MIT license.
