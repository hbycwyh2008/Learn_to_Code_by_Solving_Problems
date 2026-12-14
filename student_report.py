"""One-page student feedback report. Standard library only."""
import argparse
import html
import json
from pathlib import Path
from urllib.parse import quote
import webbrowser

ROOT = Path(__file__).resolve().parent


def esc(value):
    return html.escape(str(value), quote=True)


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def fmt(value, suffix=""):
    if not number(value):
        return "N/A"
    return f"{value:.2f}".rstrip("0").rstrip(".") + suffix


def metric(stage, key):
    return stage.get("test_counts", {}).get(key)


def coverage(stage, key):
    return stage.get(key + "_coverage_pct")


def paths_text(values):
    if values is None:
        return "N/A"
    if not values:
        return "None / 无"
    return ", ".join(" → ".join(map(str, v)) if isinstance(v, (list, tuple)) else str(v)
                     for v in values)


def link(work, relative, title):
    path = work / relative
    if not path.is_file():
        return '<span class="unavailable">' + esc(title) + '（未生成）</span>'
    return '<a class="link" href="' + esc(quote(relative, safe="/")) + '">' + esc(title) + '</a>'


def build_report(work, summary):
    work = Path(work).resolve()
    manual = summary.get("manual") or {}
    combined = summary.get("combined") or {}
    complete = summary.get("status") == "complete"
    rows = []
    for key, label in (
        ("total", "Total / 测试总数"), ("passed", "Passed / 通过"),
        ("failed", "Failed / 失败"), ("errors", "Errors / 错误"),
        ("skipped", "Skipped / 跳过"), ("xfailed", "XFailed / 预期失败"),
    ):
        rows.append(f"<tr><th>{esc(label)}</th><td>{fmt(metric(manual,key))}</td>"
                    f"<td>{fmt(metric(combined,key))}</td></tr>")
    coverage_rows = []
    for key, label in (
        ("statement", "Statement / 语句覆盖率"),
        ("branch", "Branch / 分支覆盖率"),
        ("combined", "Overall / 综合覆盖率"),
    ):
        a, b = coverage(manual,key), coverage(combined,key)
        delta = b-a if number(a) and number(b) else None
        gain = f"{delta:+.2f} pp" if delta is not None else "N/A"
        def bar(v):
            if not number(v) or not 0 <= v <= 100:
                return "N/A"
            return f'<div class="bar"><i style="width:{v:.2f}%"></i></div>{fmt(v,"%")}'
        coverage_rows.append(f"<tr><th>{esc(label)}</th><td>{bar(a)}</td>"
                             f"<td>{bar(b)}</td><td>{gain}</td></tr>")
    io_stage = summary.get("io") or {}
    io_status = io_stage.get("status", "not_recorded")
    io_rows = "".join(
        f"<tr><th>{esc(label)}</th><td>{fmt(metric(io_stage,key))}</td></tr>"
        for key, label in (("total","Total / 总数"),("passed","Passed / 通过"),
                           ("failed","Failed / 失败"),("errors","Errors / 错误"),
                           ("skipped","Skipped / 跳过"),("xfailed","XFailed / 预期失败")))
    io_section = f"""<section><h2>01B · End-to-end I/O / 完整输入输出测试</h2>
<p>Status / 状态: {esc(io_status)}</p><div class="scroll"><table><thead><tr><th>Metric / 指标</th><th>I/O</th></tr></thead><tbody>{io_rows}</tbody></table></div>
<div class="links">{link(work,"reports/io/test_report.html","I/O report / 输入输出测试详情")}{link(work,"test_io.py","I/O test snapshot / 输入输出测试快照")}{link(work,"reports/io/pytest.log","I/O log / 日志")}</div>
<p>检查输入读取、数据类型转换、多行处理、文件读写和输出格式。此测试启动完整程序，但不计入自主/联合函数覆盖率。它由学生自己设计，不能替代教师独立判题。旧实验没有此数据时显示 N/A。</p></section>"""
    coverage_gain = summary.get("coverage_gain_percentage_points")
    gain_text = f"{coverage_gain:+.2f} pp" if number(coverage_gain) else "N/A"
    mt, ct = metric(manual,"total"), metric(combined,"total")
    extra = ct-mt if number(mt) and number(ct) and ct>=mt else None
    manual_links = "".join(link(work,p,t) for p,t in (
        ("reports/manual/test_report.html","Manual test report / 自主测试详情"),
        ("reports/manual/coverage_html/index.html","Manual coverage / 自主覆盖详情")))
    combined_links = "".join(link(work,p,t) for p,t in (
        ("reports/combined/test_report.html","Combined test report / 联合测试详情"),
        ("reports/combined/coverage_html/index.html","Combined coverage / 联合覆盖详情")))
    generated = sorted(p for p in (work/"generated_tests").rglob("test_*.py") if p.is_file())
    generated_html = "".join(link(work,p.relative_to(work).as_posix(),p.name) for p in generated)
    error = ""
    if not complete:
        error = '<aside class="warning"><b>Incomplete / 本次实验未完整完成</b><p>' + esc(summary.get("error","Check the logs / 请检查日志")) + '</p>' + "".join(link(work,p,t) for p,t in (
            ("reports/manual/pytest.log","Manual log"),("pynguin.log","Pynguin log"),
            ("reports/combined/pytest.log","Combined log"))) + '</aside>'
    failure_note = ""
    for label, stage in (("Manual / 自主",manual),("Combined / 联合",combined)):
        if any(number(metric(stage,k)) and metric(stage,k)>0 for k in ("failed","errors")):
            failure_note += "<p>"+esc(label)+"：存在失败或错误，请打开对应测试详情查看实际值、预期值及异常原因。</p>"
    page = """<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Student Lab Report</title><style>
*{box-sizing:border-box}body{margin:0;background:#f3f5f9;color:#172c43;font:15px/1.65 system-ui,-apple-system,BlinkMacSystemFont,sans-serif}
main{max-width:1080px;margin:0 auto;padding:30px 20px 50px}
header{border-bottom:1px solid #d7dfeb;padding-bottom:16px}h1{font-size:30px;line-height:1.25;margin:6px 0}h2{font-size:20px;margin:0 0 12px}h3{font-size:15px;margin:14px 0 6px}
p{margin:8px 0}.sub,.muted{color:#536780;font-size:13px}.eyebrow{color:#536780;font-size:12px;font-weight:700;letter-spacing:.09em;text-transform:uppercase}
section{margin-top:18px;padding:22px;background:#fff;border:1px solid #dce3ed;border-radius:12px}
.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:18px 0}
.kpi{background:white;border:1px solid #dce3ed;border-radius:12px;padding:16px}.kpi strong{display:block;font-size:28px;font-variant-numeric:tabular-nums}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{text-align:left;padding:9px 12px;border-bottom:1px solid #e2e8f0;vertical-align:middle}thead th{background:#eef3f8;font-size:13px}tbody th{font-weight:500}td{min-width:80px}
.bar{display:inline-block;vertical-align:middle;height:7px;width:72px;background:#e5eaf1;border-radius:6px;margin-right:8px;overflow:hidden}.bar i{display:block;height:100%;background:#2463a5;border-radius:6px}
.links{display:flex;flex-wrap:wrap;gap:9px;margin:12px 0}.link{display:inline-block;color:#164e86;border:1px solid #cddbeb;border-radius:6px;padding:7px 11px;text-decoration:none;font-weight:550;overflow-wrap:anywhere}.link:hover{background:#edf4fb}.unavailable{color:#778395;padding:7px 0}
.warning{margin-top:18px;border:1px solid #b89b68;background:#fff8e8;padding:15px;border-radius:8px;overflow-wrap:anywhere}
.path{font-family:ui-monospace,monospace;overflow-wrap:anywhere;color:#334155;background:#f5f7fa;padding:8px;border-radius:6px}
ol{padding-left:23px}li{padding:4px 0}.scroll{overflow-x:auto}
@media(max-width:650px){main{padding:16px 10px}.kpis{grid-template-columns:1fr}section{padding:13px}.bar{display:none}}
</style></head><body><main>"""
    page += f"""<header><div class="eyebrow">Learn to Code · Student Feedback</div>
<h1>Student Lab Report / 学生学习报告</h1><p class="sub">Problem: {esc(summary.get("problem_id","Unknown"))} · Run: {esc(summary.get("run_id",work.name))} · {esc(summary.get("status","unknown"))}</p>
<p>Define → Brainstorm → Try → Iterate → Reflect → Transfer</p></header>{error}
<div class="kpis"><div class="kpi"><span class="muted">Manual tests / 自主测试通过</span><strong>{fmt(metric(manual,"passed"))} / {fmt(mt)}</strong></div>
<div class="kpi"><span class="muted">Combined tests / 联合测试通过</span><strong>{fmt(metric(combined,"passed"))} / {fmt(ct)}</strong></div>
<div class="kpi"><span class="muted">Overall coverage gain / 综合覆盖率变化</span><strong>{gain_text}</strong></div></div>
<section><h2>01 · Test Results / 测试结果</h2><div class="scroll"><table><thead><tr><th>Metric / 指标</th><th>Manual / 自主</th><th>Combined / 联合</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
{failure_note}<p class="muted">全部通过只说明通过了已执行的测试，不代表符合所有题目要求。Complete 表示流程完成，不代表全通过。</p>
<div class="links">{manual_links}{combined_links}</div></section>
{io_section}
<section><h2>02 · Coverage Comparison / 覆盖率对比</h2><div class="scroll"><table><thead><tr><th>Metric / 指标</th><th>Manual</th><th>Combined</th><th>Change / 变化</th></tr></thead><tbody>{''.join(coverage_rows)}</tbody></table></div>
<p class="muted">pp = percentage points / 百分点。N/A 表示不可用；没有分支的函数不需要追求分支覆盖率。100% 覆盖率也不等于正确率。</p></section>
<section><h2>03 · Coverage Gaps / 遗漏的代码路径</h2><h3>Manual missing lines / 自主测试未覆盖行</h3><div class="path">{esc(paths_text(manual.get("missing_lines")))}</div>
<h3>Manual missing branches / 自主测试未覆盖分支</h3><div class="path">{esc(paths_text(manual.get("missing_branches")))}</div>
<h3>Newly covered lines / 新增覆盖行</h3><div class="path">{esc(paths_text(summary.get("newly_covered_lines")))}</div>
<h3>Newly covered branches / 新增覆盖分支</h3><div class="path">{esc(paths_text(summary.get("newly_covered_branches")))}</div>
<h3>Combined remaining gaps / 联合测试仍遗漏的路径</h3><div class="path">Lines: {esc(paths_text(combined.get("missing_lines")))}<br>Branches: {esc(paths_text(combined.get("missing_branches")))}</div>
<div class="links">{link(work,"solution.py","Solution snapshot / 本次代码快照")}{link(work,"test_manual.py","Manual test snapshot / 自主测试快照")}</div>
<p class="muted">行号对应本次实验快照。覆盖路径只能说明执行过哪些代码，不能说明这些结果正确。</p></section>
<section><h2>04 · Pynguin Feedback / 自动生成测试</h2><p>联合与自主测试收集数之差：<b>{fmt(extra)}</b>；生成测试文件：<b>{len(generated)}</b>。</p>
<div class="links">{generated_html or '<span class="unavailable">No generated test file / 暂无生成测试文件</span>'}{link(work,"pynguin.log","Pynguin log / 生成日志")}</div>
<p>阅读生成测试的输入及断言，判断它们是否符合原题输入约束。Pynguin 通常根据当前实现生成断言，不能替代题目规范或教师标准测试。不要直接照抄生成断言。</p></section>
<section><h2>05 · Reflect &amp; Transfer / 反思与迁移</h2><ol>
<li>我独立设计了哪些正常、边界、极端测试？预期输出如何推导？</li>
<li>我的程序能否独立读取原题输入并输出正确格式？数据转换、换行或文件读写哪里需要改进？</li>
<li>哪些输入、语句或分支被遗漏？为什么？</li>
<li>Pynguin 发现了什么新情况？这些情况符合原题约束吗？</li>
<li>如果发现问题，我需要修改测试、代码，还是两者？</li>
<li>下次遇到类似任务，我如何独立改进测试设计？</li></ol>
<p>在题目目录的 reflection.md 中记录反思。保留本次实验快照；改进后重新运行生成新的记录，再提交到私有仓库。</p></section>
<p class="sub">Local student report · {link(work,"summary.json","Research data / 原始 JSON")} · 教师独立正确率不在本报告中。</p>
</main></body></html>"""
    out = work / "student_report.html"
    out.write_text(page, encoding="utf-8")
    return out


def open_report(path):
    try:
        return webbrowser.open(path.resolve().as_uri())
    except (OSError, webbrowser.Error):
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("problem", help="Problem ID, e.g. P01")
    parser.add_argument("--run", help="Exact timestamp folder; default: latest run")
    parser.add_argument("--no-open", action="store_true")
    args = parser.parse_args()
    index = json.loads((ROOT/"problem_index.json").read_text(encoding="utf-8"))
    if args.problem not in index:
        parser.error("Unknown problem ID")
    folder = ROOT/index[args.problem]/"lab_runs"
    if args.run:
        if Path(args.run).name != args.run or args.run in (".",".."):
            parser.error("Invalid run folder")
        work = folder/args.run
    else:
        runs = sorted(p.parent for p in folder.glob("*/summary.json"))
        if not runs:
            parser.error("No saved experiment. Run run_lab.py first.")
        work = runs[-1]
    if not (work/"summary.json").is_file():
        parser.error("No summary.json for selected run")
    data = json.loads((work/"summary.json").read_text(encoding="utf-8"))
    out = build_report(work,data)
    print("Student report:", out)
    if not args.no_open and not open_report(out):
        print("Open this HTML file in your browser:", out)


if __name__ == "__main__":
    main()
