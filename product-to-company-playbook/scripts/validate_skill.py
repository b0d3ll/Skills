#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

skill = ROOT / "SKILL.md"
if not skill.exists():
    errors.append("Missing SKILL.md")
else:
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append("SKILL.md must start with YAML frontmatter delimiter ---")
    parts = text.split("---", 2)
    if len(parts) < 3:
        errors.append("SKILL.md frontmatter must have opening and closing ---")
    else:
        fm = parts[1]
        if "name:" not in fm:
            errors.append("Frontmatter missing name")
        if "description:" not in fm:
            errors.append("Frontmatter missing description")
        m = re.search(r"^name:\s*([^\n]+)", fm, re.M)
        if m:
            name = m.group(1).strip()
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
                errors.append(f"Invalid skill name: {name}")
            if name != ROOT.name:
                errors.append(f"Skill name {name} should match folder name {ROOT.name}")
        if "<" in fm or ">" in fm:
            errors.append("Frontmatter must not include XML angle brackets")

required_refs = [
    "product-to-company-framework.md",
    "customer-validation.md",
    "minimum-viable-segment.md",
    "slippery-product.md",
    "go-to-market-repeatability.md",
    "solidworks-1503-case.md",
    "actuality-systems-lessons.md",
    "testing-prompts.md",
]
for ref in required_refs:
    if not (ROOT / "references" / ref).exists():
        errors.append(f"Missing reference: {ref}")

if (ROOT / "README.md").exists():
    errors.append("Do not include README.md inside the skill folder")

if errors:
    print("Skill validation failed:")
    for e in errors:
        print(f"- {e}")
    sys.exit(1)

print("Skill validation passed")
