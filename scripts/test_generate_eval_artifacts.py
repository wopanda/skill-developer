#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    script = root / "scripts" / "generate_eval_artifacts.py"
    with tempfile.TemporaryDirectory(prefix="skill_developer_eval_") as tmp:
        workspace = Path(tmp) / "workspace"
        run_dir = workspace / "eval-0" / "with_skill" / "run-1"
        outputs_dir = run_dir / "outputs"
        outputs_dir.mkdir(parents=True, exist_ok=True)
        write_json(run_dir / "eval_metadata.json", {
            "eval_id": 0,
            "eval_name": "真实案例 A",
            "prompt": "请给出可执行方案",
        })
        write_json(run_dir / "grading.json", {
            "summary": {"passed": 1, "failed": 0, "total": 1, "pass_rate": 1.0}
        })
        (outputs_dir / "answer.txt").write_text("with skill answer", encoding="utf-8")
        write_json(workspace / "benchmark.json", {
            "metadata": {
                "skill_name": "skill-developer",
                "evaluation_plan": {"comparison_mode": "with-vs-without", "must_include": ["总判断", "证据"]},
            },
            "run_summary": {"with_skill": {"pass_rate": {"mean": 1.0}}},
        })
        proc = subprocess.run([sys.executable, str(script), str(workspace), "--benchmark", str(workspace / "benchmark.json")], capture_output=True, text=True)
        output = proc.stdout + proc.stderr
        assert proc.returncode == 0, output
        review = workspace / "review.html"
        report = workspace / "report.html"
        assert review.exists(), "review.html should be created"
        assert report.exists(), "report.html should be created"
        review_text = review.read_text(encoding="utf-8")
        report_text = report.read_text(encoding="utf-8")
        assert '&quot;evaluation_plan&quot;' in review_text, "review should embed evaluation_plan"
        assert 'with skill answer' in report_text, "report should include answer output"
        assert '正式评估双 HTML 已生成' in output, "script should confirm generation"
    print("PASS: generate_eval_artifacts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
