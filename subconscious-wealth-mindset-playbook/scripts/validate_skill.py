#!/usr/bin/env python3
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
errors = []

skill = ROOT / "SKILL.md"
if not skill.exists():
    errors.append("Missing SKILL.md")
else:
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---"):
        errors.append("SKILL.md must start with YAML frontmatter")
    if "name: subconscious-wealth-mindset-playbook" not in text:
        errors.append("Incorrect or missing skill name")
    if "description:" not in text:
        errors.append("Missing description")
    if "<" in text or ">" in text:
        errors.append("Frontmatter and instructions should avoid XML angle brackets")

required_refs = [
    "core-principles.md",
    "sleep-script-pattern.md",
    "autosuggestion-framework.md",
    "behavioral-translation.md",
    "prompt-templates.md",
    "full-transcript-analysis.md",
]
for name in required_refs:
    if not (ROOT / "references" / name).exists():
        errors.append(f"Missing reference: {name}")

folder_name = ROOT.name
if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", folder_name):
    errors.append("Folder name must be kebab-case")

if errors:
    print("Skill validation failed:")
    for e in errors:
        print(f"- {e}")
    raise SystemExit(1)

print("Skill validation passed.")
