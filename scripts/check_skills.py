"""Offline package checks. Never execute installed skill code."""
from pathlib import Path
import re
import sys
import yaml

root = Path(__file__).resolve().parents[1] / "skills"
errors = []
packages = sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith("."))
scripts = 0
if not packages or sys.version_info < (3, 12):
    sys.exit("Expected nonempty skills/ and Python 3.12+")
for package in packages:
    try:
        text = (package / "SKILL.md").read_text(encoding="utf-8")
        header = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        meta = yaml.safe_load(header[1]) if header else None
        if not isinstance(meta, dict) or meta.get("name") != package.name or not str(meta.get("description") or "").strip():
            errors.append(f"{package.name}: invalid frontmatter")
        for ref in set(re.findall(r"(?<![\w/-])((?:scripts|assets|references)/[\w./-]+\.(?:md|py|js|sh|json|yaml|html|ts|mjs))\b", text)):
            if not (package / ref).is_file():
                errors.append(f"{package.name}: missing {ref}")
        for script in (package / "scripts").rglob("*.py"):
            compile(script.read_bytes(), str(script), "exec")
            scripts += 1
    except (OSError, SyntaxError, yaml.YAMLError, UnicodeError) as exc:
        errors.append(f"{package.name}: {exc}")
print(f"{len(packages)} skills, {scripts} Python scripts, {len(errors)} errors")
if errors:
    sys.exit("\n".join(errors))
