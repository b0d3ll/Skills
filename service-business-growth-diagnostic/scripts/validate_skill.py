#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
skill = ROOT / "SKILL.md"

errors = []

if ROOT.name != "service-business-growth-diagnostic":
    errors.append("Folder name should be service-business-growth-diagnostic")

if not skill.exists():
    errors.append("Missing SKILL.md")

if skill.exists():
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append("SKILL.md must start with YAML frontmatter delimiter ---")
    if "\n---\n" not in text[4:]:
        errors.append("SKILL.md must close YAML frontmatter with ---")
    if "name: service-business-growth-diagnostic" not in text:
        errors.append("Frontmatter must include the correct kebab-case name")
    if "description:" not in text:
        errors.append("Frontmatter must include description")
    if "<" in text or ">" in text:
        errors.append("Avoid XML angle brackets in SKILL.md")
    if len(re.search(r"description:\s*(.*)", text).group(1)) > 1024:
        errors.append("Description appears too long")

required_refs = [
    "diagnostic-framework.md",
    "pricing-and-profit.md",
    "funnel-and-ads.md",
    "reactivation-campaigns.md",
    "affiliate-partner-playbook.md",
    "local-outbound.md",
    "sample-prompts.md",
]

for ref in required_refs:
    if not (ROOT / "references" / ref).exists():
        errors.append(f"Missing reference: {ref}")

if (ROOT / "README.md").exists():
    errors.append("Do not include README.md inside a skill folder")

if errors:
    print("Skill validation failed:")
    for e in errors:
        print(f"- {e}")
    sys.exit(1)

print("Skill validation passed.")
