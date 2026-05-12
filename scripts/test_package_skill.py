#!/usr/bin/env python3
from __future__ import annotations

import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    script = root / "scripts" / "package_skill.py"
    with tempfile.TemporaryDirectory(prefix="skill_developer_pack_") as tmp:
        outdir = Path(tmp) / "dist"
        proc = subprocess.run([sys.executable, str(script), str(root), str(outdir)], capture_output=True, text=True)
        output = proc.stdout + proc.stderr
        assert proc.returncode == 0, output
        archive = outdir / "skill-developer.skill"
        assert archive.exists(), "archive should exist"
        with zipfile.ZipFile(archive) as zf:
            names = set(zf.namelist())
        assert "skill-developer/SKILL.md" in names, "SKILL.md must be packaged"
        assert "skill-developer/README.md" in names, "README.md must be packaged"
        assert "skill-developer/scripts/package_skill.py" in names, "package script should be packaged"
        assert "skill-developer/dist/skill-developer.skill" not in names, "packaged archive should not include nested dist artifact"
        assert "skill-developer/SKILL.md.bak-20260429011629" not in names, "packaged archive should not include backup files"
    print("PASS: package_skill")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
