#!/usr/bin/env python3
"""Generate review.html and report.html for a skill evaluation workspace."""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path
from typing import Any


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def find_runs(workspace: Path) -> list[dict[str, Any]]:
    runs: list[dict[str, Any]] = []
    for outputs_dir in sorted(workspace.rglob("outputs")):
        if not outputs_dir.is_dir():
            continue
        run_dir = outputs_dir.parent
        eval_id = None
        eval_name = ""
        prompt = ""
        meta_candidates = [run_dir / "eval_metadata.json", run_dir.parent / "eval_metadata.json"]
        for candidate in meta_candidates:
            if candidate.exists():
                try:
                    meta = read_json(candidate)
                except Exception:
                    continue
                eval_id = meta.get("eval_id", eval_id)
                eval_name = meta.get("eval_name") or meta.get("name") or eval_name
                prompt = meta.get("prompt") or prompt
                if prompt:
                    break
        grading = None
        for candidate in [run_dir / "grading.json", run_dir.parent / "grading.json"]:
            if candidate.exists():
                try:
                    grading = read_json(candidate)
                except Exception:
                    grading = None
                if grading is not None:
                    break
        output_files = []
        for file_path in sorted(outputs_dir.iterdir()):
            if file_path.is_file():
                try:
                    content = file_path.read_text(encoding="utf-8", errors="replace")
                except Exception:
                    content = "(binary omitted)"
                output_files.append({"name": file_path.name, "content": content})
        config = run_dir.parent.name if run_dir.parent != workspace else ""
        run_number = 0
        if run_dir.name.startswith("run-"):
            try:
                run_number = int(run_dir.name.split("-", 1)[1])
            except ValueError:
                run_number = 0
        runs.append(
            {
                "id": str(run_dir.relative_to(workspace)).replace("/", "-"),
                "eval_id": eval_id,
                "eval_name": eval_name,
                "prompt": prompt,
                "configuration": config,
                "run_number": run_number,
                "grading": grading,
                "outputs": output_files,
            }
        )
    runs.sort(key=lambda item: (str(item.get("eval_id", "")), item.get("configuration", ""), item.get("run_number", 0)))
    return runs


def benchmark_summary(benchmark: dict[str, Any] | None) -> str:
    if not benchmark:
        return "<p>未提供 benchmark.json。</p>"
    meta = benchmark.get("metadata", {})
    run_summary = benchmark.get("run_summary", {})
    lines = ["<ul>"]
    skill_name = meta.get("skill_name")
    if skill_name:
        lines.append(f"<li><b>skill_name</b>: {html.escape(str(skill_name))}</li>")
    evals_run = meta.get("evals_run")
    if evals_run:
        lines.append(f"<li><b>evals_run</b>: {html.escape(json.dumps(evals_run, ensure_ascii=False))}</li>")
    if run_summary:
        lines.append(f"<li><b>run_summary</b>: <pre>{html.escape(json.dumps(run_summary, ensure_ascii=False, indent=2))}</pre></li>")
    lines.append("</ul>")
    return "\n".join(lines)


def render_review(skill_name: str, runs: list[dict[str, Any]], benchmark: dict[str, Any] | None, evaluation_plan: dict[str, Any] | None) -> str:
    embedded = {
        "skill_name": skill_name,
        "evaluation_plan": evaluation_plan or (benchmark or {}).get("metadata", {}).get("evaluation_plan"),
        "runs": runs,
    }
    body = [
        "<!doctype html><html><head><meta charset='utf-8'><title>review</title>",
        "<style>body{font-family:Arial,sans-serif;max-width:1100px;margin:32px auto;padding:0 16px;}pre{white-space:pre-wrap;background:#f6f8fa;padding:12px;border-radius:8px;}section{margin:24px 0;padding:16px;border:1px solid #ddd;border-radius:10px;}code{background:#f2f2f2;padding:2px 4px;border-radius:4px;}</style>",
        "</head><body>",
        f"<h1>{html.escape(skill_name)} - review.html</h1>",
        "<p>基础证据工作台：保留 benchmark / evaluation_plan / 各运行产物。</p>",
        "<h2>Benchmark 摘要</h2>",
        benchmark_summary(benchmark),
        "<h2>Embedded JSON</h2>",
        f"<pre>{html.escape(json.dumps(embedded, ensure_ascii=False, indent=2))}</pre>",
    ]
    for run in runs:
        body.append("<section>")
        body.append(f"<h3>{html.escape(str(run.get('eval_name') or run.get('id')))} / {html.escape(str(run.get('configuration') or 'default'))}</h3>")
        body.append(f"<p><b>prompt</b>: {html.escape(str(run.get('prompt') or ''))}</p>")
        if run.get("grading") is not None:
            body.append(f"<pre>{html.escape(json.dumps(run['grading'], ensure_ascii=False, indent=2))}</pre>")
        for output in run.get("outputs", []):
            body.append(f"<h4>{html.escape(output['name'])}</h4><pre>{html.escape(output['content'])}</pre>")
        body.append("</section>")
    body.append("</body></html>")
    return "\n".join(body)


def render_report(skill_name: str, runs: list[dict[str, Any]], benchmark: dict[str, Any] | None, evaluation_plan: dict[str, Any] | None) -> str:
    plan = evaluation_plan or (benchmark or {}).get("metadata", {}).get("evaluation_plan") or {}
    body = [
        "<!doctype html><html><head><meta charset='utf-8'><title>report</title>",
        "<style>body{font-family:Arial,sans-serif;max-width:1100px;margin:32px auto;padding:0 16px;}pre{white-space:pre-wrap;background:#f6f8fa;padding:12px;border-radius:8px;}table{border-collapse:collapse;width:100%;margin:16px 0;}th,td{border:1px solid #ddd;padding:8px;vertical-align:top;}th{background:#fafafa;}section{margin:24px 0;}</style>",
        "</head><body>",
        f"<h1>{html.escape(skill_name)} - report.html</h1>",
        "<p>完整报告：计划、样例、回答、评分、结论。</p>",
        "<section><h2>评估计划</h2>",
        f"<pre>{html.escape(json.dumps(plan, ensure_ascii=False, indent=2))}</pre></section>",
        "<section><h2>运行结果</h2><table><tr><th>Case</th><th>Configuration</th><th>Summary</th><th>Outputs</th></tr>",
    ]
    for run in runs:
        grading = run.get("grading") or {}
        summary = grading.get("summary") if isinstance(grading, dict) else grading
        outputs_text = []
        for output in run.get("outputs", []):
            outputs_text.append(f"### {output['name']}\n{output['content']}")
        outputs_blob = "\n\n".join(outputs_text)
        body.append(
            "<tr>"
            f"<td>{html.escape(str(run.get('eval_name') or run.get('id')))}</td>"
            f"<td>{html.escape(str(run.get('configuration') or 'default'))}</td>"
            f"<td><pre>{html.escape(json.dumps(summary, ensure_ascii=False, indent=2))}</pre></td>"
            f"<td><pre>{html.escape(outputs_blob)}</pre></td>"
            "</tr>"
        )
    body.append("</table></section>")
    body.append("<section><h2>总判断</h2><p>这份 report.html 用于把正式评估所需的样例、输出、评分与结论放在同一页里，便于人工复核。</p></section>")
    body.append("</body></html>")
    return "\n".join(body)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate review.html and report.html")
    parser.add_argument("workspace", type=Path, help="evaluation workspace path")
    parser.add_argument("--skill-name", "-n", default="skill-developer")
    parser.add_argument("--benchmark", type=Path, default=None)
    parser.add_argument("--eval-plan", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--review-output", type=Path, default=None)
    parser.add_argument("--report-output", type=Path, default=None)
    args = parser.parse_args()

    workspace = args.workspace.resolve()
    if not workspace.is_dir():
        print(f"错误：{workspace} 不是目录", file=sys.stderr)
        return 1

    benchmark = None
    benchmark_path = (args.benchmark or (workspace / "benchmark.json"))
    if benchmark_path.exists():
        benchmark = read_json(benchmark_path)

    evaluation_plan = None
    if args.eval_plan and args.eval_plan.exists():
        evaluation_plan = read_json(args.eval_plan)

    output_dir = (args.output_dir or workspace).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    review_output = (args.review_output or (output_dir / "review.html")).resolve()
    report_output = (args.report_output or (output_dir / "report.html")).resolve()

    runs = find_runs(workspace)
    review_output.write_text(render_review(args.skill_name, runs, benchmark, evaluation_plan), encoding="utf-8")
    report_output.write_text(render_report(args.skill_name, runs, benchmark, evaluation_plan), encoding="utf-8")

    missing = [str(path) for path in (review_output, report_output) if not path.exists()]
    if missing:
        print("错误：评估双 HTML 产物没有生成完整：\n- " + "\n- ".join(missing), file=sys.stderr)
        return 1

    print("正式评估双 HTML 已生成：")
    print(f"- review.html: {review_output}")
    print(f"- report.html: {report_output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
