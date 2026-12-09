#!/usr/bin/env python3
"""Fail if the repository contains likely personal data or secrets.

Flags:
- CV/binary document files (.pdf, .docx, .doc, .zip, .xlsx)
- email addresses other than clearly fake/placeholder ones
- phone-number-like strings
- shared personal cloud links (Google Drive file links, Dropbox)
- access tokens and API keys
Put a justified exception in scripts/personal-data-allowlist.txt (one regex per line).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
BINARY_EXT = {".pdf", ".docx", ".doc", ".zip", ".xlsx", ".pptx"}
TEXT_EXT = {".md", ".txt", ".json", ".yml", ".yaml", ".csv", ".py", ".toml", ""}

EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
OK_EMAIL_DOMAIN = re.compile(r"@(example\.(com|org|net)|users\.noreply\.github\.com)$|^noreply@", re.I)
PHONE = re.compile(r"(?<![\w.])\+\d[\d\s\-()]{8,16}\d")
LINKS = re.compile(r"https?://(drive\.google\.com/file|docs\.google\.com/document|www\.dropbox\.com/s)/\S+")
SECRETS = re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,})\b")

allow_file = ROOT / "scripts" / "personal-data-allowlist.txt"
allow = []
if allow_file.exists():
    allow = [re.compile(l.strip()) for l in allow_file.read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]

problems = []


def allowed(text):
    return any(a.search(text) for a in allow)


for path in ROOT.rglob("*"):
    if not path.is_file() or any(p in SKIP_DIRS for p in path.parts):
        continue
    rel = path.relative_to(ROOT).as_posix()
    if path.suffix.lower() in BINARY_EXT:
        problems.append(f"{rel}: document/binary file not allowed in the repo")
        continue
    if path.suffix.lower() not in TEXT_EXT:
        continue
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    for n, line in enumerate(text.splitlines(), 1):
        for m in EMAIL.findall(line):
            if not OK_EMAIL_DOMAIN.search(m) and not allowed(m):
                problems.append(f"{rel}:{n}: email address {m}")
        for m in PHONE.findall(line):
            if not allowed(m):
                problems.append(f"{rel}:{n}: phone-like number {m.strip()}")
        for m in LINKS.findall(line):
            if not allowed(line):
                problems.append(f"{rel}:{n}: personal cloud link")
        if SECRETS.search(line) and not allowed(line):
            problems.append(f"{rel}:{n}: possible secret or token")

if problems:
    print("check-no-personal-data: FAILED")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("check-no-personal-data: OK")
