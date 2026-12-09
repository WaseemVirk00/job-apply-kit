#!/usr/bin/env python3
"""Validate the structure of the job-apply-kit repository.

Checks:
- every skills/*/SKILL.md has frontmatter with name (matching its folder) and description
- relative paths named in backticks inside SKILL.md (templates/..., references/...) exist
- every references/**/*.md (except _template.md) has a 'Last verified: YYYY-MM-DD' line near the top
- region packs have a Status line
- plugin.json and marketplace.json are valid JSON and plugin.json has a version
- CHANGELOG mentions the plugin version
- every commands/*.md has a description in its frontmatter
Exit code 1 if anything fails.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def err(msg):
    errors.append(msg)


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip()
    return data


# Skills
skills_dir = ROOT / "skills"
skill_files = sorted(skills_dir.glob("*/SKILL.md"))
if not skill_files:
    err("no skills/*/SKILL.md found")
for sk in skill_files:
    fm = frontmatter(sk)
    folder = sk.parent.name
    if fm is None:
        err(f"{sk.relative_to(ROOT)}: missing frontmatter")
        continue
    if fm.get("name") != folder:
        err(f"{sk.relative_to(ROOT)}: name '{fm.get('name')}' must equal folder '{folder}'")
    if not fm.get("description"):
        err(f"{sk.relative_to(ROOT)}: missing description")
    text = sk.read_text(encoding="utf-8")
    for ref in re.findall(r"`((?:templates|references)/[^`\s]+)`", text):
        if any(c in ref for c in "<>{}*"):
            continue
        target = sk.parent / ref
        if not target.exists():
            err(f"{sk.relative_to(ROOT)}: referenced path not found: {ref}")

# References: last verified
for md in (skills_dir.glob("*/references/**/*.md")):
    if md.name == "_template.md":
        continue
    head = "\n".join(md.read_text(encoding="utf-8").splitlines()[:6])
    if not re.search(r"Last verified:\s*\d{4}-\d{2}-\d{2}", head):
        err(f"{md.relative_to(ROOT)}: missing 'Last verified: YYYY-MM-DD' near the top")
    if "references/regions" in md.as_posix() or "references\\regions" in str(md):
        if not re.search(r"^Status:\s*(starter|reviewed)", head, re.M):
            err(f"{md.relative_to(ROOT)}: region pack needs 'Status: starter|reviewed'")

# Commands
for cmd in sorted((ROOT / "commands").glob("*.md")):
    fm = frontmatter(cmd)
    if not fm or not fm.get("description"):
        err(f"{cmd.relative_to(ROOT)}: missing description frontmatter")

# Plugin metadata
version = None
plugin = ROOT / ".claude-plugin" / "plugin.json"
try:
    data = json.loads(plugin.read_text(encoding="utf-8"))
    version = data.get("version")
    if not version:
        err(".claude-plugin/plugin.json: missing version")
except Exception as e:  # noqa: BLE001
    err(f".claude-plugin/plugin.json invalid: {e}")
try:
    json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
except Exception as e:  # noqa: BLE001
    err(f".claude-plugin/marketplace.json invalid: {e}")

changelog = ROOT / "CHANGELOG.md"
if version and changelog.exists() and f"[{version}]" not in changelog.read_text(encoding="utf-8"):
    err(f"CHANGELOG.md has no entry for version {version}")

if errors:
    print("validate-skill: FAILED")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"validate-skill: OK ({len(skill_files)} skill(s), version {version})")
