#!/usr/bin/env python3
"""Check that every skill and the plugin manifests are well formed.

  python3 scripts/check_skills.py          check
  python3 scripts/check_skills.py --sync   copy shared/principles.md and readers.md into every skill, then check

Each skill carries its own copy of the shared principles in
references/principles.md, so a skill still works when it is installed on
its own. Standard library only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
errors = []
SHARED_FILES = ("principles.md", "readers.md")
SYNC = "--sync" in sys.argv[1:]


def frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        key, sep, value = line.partition(":")
        if sep and not line.startswith(" "):
            fields[key.strip()] = value.strip()
    return fields


skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
if not skills:
    errors.append("no skills found under skills/")

for path in skills:
    rel = path.relative_to(ROOT)
    fields = frontmatter(path.read_text(encoding="utf-8"))
    if fields is None:
        errors.append(f"{rel}: missing --- frontmatter ---")
        continue
    name = fields.get("name", "")
    desc = fields.get("description", "")
    if name != path.parent.name:
        errors.append(f"{rel}: name '{name}' does not match folder '{path.parent.name}'")
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{rel}: name must be lowercase letters, digits and hyphens, at most 64 characters")
    if not desc:
        errors.append(f"{rel}: description is empty")
    elif len(desc) > 1024:
        errors.append(f"{rel}: description is {len(desc)} characters (max 1024)")

for name in SHARED_FILES:
    shared = (ROOT / "shared" / name).read_text(encoding="utf-8")
    for path in skills:
        copy = path.parent / "references" / name
        rel = copy.relative_to(ROOT)
        if SYNC:
            copy.parent.mkdir(exist_ok=True)
            copy.write_text(shared, encoding="utf-8")
        if not copy.exists():
            errors.append(f"{rel}: missing (run with --sync)")
        elif copy.read_text(encoding="utf-8") != shared:
            errors.append(f"{rel}: differs from shared/{name} (run with --sync)")
        if f"references/{name}" not in path.read_text(encoding="utf-8"):
            errors.append(f"{path.relative_to(ROOT)}: does not point to references/{name}")

for manifest in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
    try:
        json.loads((ROOT / manifest).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        errors.append(f"{manifest}: {exc}")

for e in errors:
    print(f"error: {e}")
print(f"{len(skills)} skills checked, {len(errors)} errors")
sys.exit(1 if errors else 0)
