#!/usr/bin/env python3
"""Package a skill directory into a distributable .skill zip archive."""

from __future__ import annotations

import fnmatch
import re
import sys
import zipfile
from pathlib import Path

EXCLUDE_DIRS = {"__pycache__", "node_modules", ".git"}
ROOT_EXCLUDE_DIRS = {"evals", "dist"}
EXCLUDE_FILES = {".DS_Store"}
EXCLUDE_GLOBS = {"*.pyc", "*.skill", "*.bak-*"}
ALLOWED_FRONTMATTER = {"name", "description", "license", "allowed-tools", "metadata", "compatibility", "version"}


def should_exclude(rel_path: Path) -> bool:
    parts = rel_path.parts
    if any(part in EXCLUDE_DIRS for part in parts):
        return True
    if len(parts) > 1 and parts[1] in ROOT_EXCLUDE_DIRS:
        return True
    name = rel_path.name
    if name in EXCLUDE_FILES:
        return True
    return any(fnmatch.fnmatch(name, pat) for pat in EXCLUDE_GLOBS)


def validate_skill(skill_path: Path) -> tuple[bool, str]:
    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return False, "SKILL.md not found"
    content = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return False, "Invalid or missing YAML frontmatter"
    keys = []
    for line in match.group(1).splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or ":" not in stripped:
            continue
        if line.startswith(" ") or line.startswith("\t"):
            continue
        keys.append(stripped.split(":", 1)[0].strip())
    unexpected = sorted(set(keys) - ALLOWED_FRONTMATTER)
    if unexpected:
        return False, f"Unexpected frontmatter keys: {', '.join(unexpected)}"
    if "name" not in keys or "description" not in keys:
        return False, "Missing required frontmatter keys: name/description"
    return True, "Skill is valid!"


def package_skill(skill_path: Path, output_dir: Path | None = None) -> Path:
    valid, message = validate_skill(skill_path)
    if not valid:
        raise SystemExit(f"❌ Validation failed: {message}")
    print(f"✅ {message}")

    target_dir = output_dir.resolve() if output_dir else skill_path / "dist"
    target_dir.mkdir(parents=True, exist_ok=True)
    output_path = target_dir / f"{skill_path.name}.skill"

    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for file_path in sorted(skill_path.rglob("*")):
            if not file_path.is_file():
                continue
            arcname = file_path.relative_to(skill_path.parent)
            if should_exclude(arcname):
                print(f"  Skipped: {arcname}")
                continue
            archive.write(file_path, arcname)
            print(f"  Added: {arcname}")
    return output_path


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: package_skill.py <skill-path> [output-dir]", file=sys.stderr)
        return 1
    skill_path = Path(sys.argv[1]).resolve()
    if not skill_path.is_dir():
        print(f"❌ Error: skill folder not found: {skill_path}", file=sys.stderr)
        return 1
    output_dir = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else None
    result = package_skill(skill_path, output_dir)
    print(f"✅ Successfully packaged skill to: {result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
