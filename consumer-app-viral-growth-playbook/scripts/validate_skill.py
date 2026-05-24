#!/usr/bin/env python3
"""Basic validation for the consumer app viral growth skill."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
skill = root / "SKILL.md"

errors = []

if not skill.exists():
    errors.append("Missing SKILL.md")

text = skill.read_text(encoding="utf-8")

if not text.startswith("---\n"):
    errors.append("SKILL.md must start with YAML frontmatter delimiter")

frontmatter_match = re.match(r"---\n(.*?)\n---", text, re.S)
if not frontmatter_match:
    errors.append("Could not parse YAML frontmatter")
else:
    fm = frontmatter_match.group(1)
    name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", fm, re.M)
    if not name_match:
        errors.append("Missing or invalid kebab-case name")
    desc_match = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not desc_match:
        errors.append("Missing description")
    else:
        desc = desc_match.group(1)
        if len(desc) > 1024:
            errors.append("Description is over 1024 characters")
        if "<" in desc or ">" in desc:
            errors.append("Description contains forbidden angle brackets")
        if "Use when" not in desc:
            errors.append("Description should include trigger conditions using 'Use when'")

if "README.md" in [p.name for p in root.iterdir()]:
    errors.append("Do not include README.md inside the skill folder")

if errors:
    print("Validation failed:")
    for e in errors:
        print(f"- {e}")
    sys.exit(1)

print("Skill validation passed.")
