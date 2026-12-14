"""Student lab runner. Use only on your own trusted, import-safe code.
This is not a security sandbox. Teacher tests must stay separate.
"""
import argparse
import ast
import hashlib
import importlib.metadata as metadata
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import platform
from datetime import datetime, timezone
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
INDEX = json.loads((ROOT / "problem_index.json").read_text(encoding="utf-8"))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def invoke(cmd, cwd, env, log, timeout):
    print("Running:", subprocess.list2cmdline(cmd), flush=True)
    with log.open("w", encoding="utf-8") as f:
        return subprocess.run(cmd, cwd=cwd, env=env, stdout=f, stderr=subprocess.STDOUT,
                              timeout=timeout).returncode

def report(work, stage, targets, env):
    out = work / "reports" / stage
    out.mkdir(parents=True)
    e = env.copy()
    e["COVERAGE_FILE"] = str(out / ".coverage")
    code = invoke([sys.executable, "-m", "pytest", "-c", "lab_pytest.ini",
                   "--confcutdir=.", *targets, "-v", "--cov=solution",
                   "--cov-branch", "--cov-config=lab_coveragerc.ini",
                   "--cov-report=term-missing", "--cov-report=html:" + str(out / "coverage_html"),
                   "--cov-report=json:" + str(out / "coverage.json"),
                   "--html=" + str(out / "test_report.html"), "--self-contained-html",
                   "--junitxml=" + str(out / "junit.xml")], work, e, out / "pytest.log", 120)
    if code not in (0, 1):
        raise RuntimeError(f"{stage}: pytest exit {code}; check {out / 'pytest.log'}")
    cases = ET.parse(out / "junit.xml").getroot().findall(".//testcase")
    counts = dict(total=len(cases), passed=0, failed=0, errors=0, skipped=0, xfailed=0)
    for case in cases:
        skip = case.find("skipped")
        if case.find("error") is not None: counts["errors"] += 1
        elif case.find("failure") is not None: counts["failed"] += 1
        elif skip is not None: counts["xfailed" if skip.get("type") == "pytest.xfail" else "skipped"] += 1
        else: counts["passed"] += 1
    cov = json.loads((out / "coverage.json").read_text(encoding="utf-8"))
    item, = [v for k,v in cov["files"].items() if Path(k).name == "solution.py"]
    s = item["summary"]
    def pct(a,b): return round(100*a/b,4) if b else None
    return dict(test_counts=counts, pytest_exit_code=code,
                statement_coverage_pct=pct(s["covered_lines"],s["num_statements"]),
                branch_coverage_pct=pct(s["covered_branches"],s["num_branches"]),
                combined_coverage_pct=s["percent_covered"] if s["num_statements"]+s["num_branches"] else None,
                missing_lines=item.get("missing_lines",[]),missing_branches=item.get("missing_branches",[]),
                executed_lines=item.get("executed_lines",[]),executed_branches=item.get("executed_branches",[]))

def report_io(work, env):
    """Run the whole program separately; do not mix I/O with function coverage."""
    out = work / "reports" / "io"
    out.mkdir(parents=True)
    code = invoke([sys.executable, "-m", "pytest", "-c", "lab_pytest.ini",
                   "--confcutdir=.", "test_io.py", "-v",
                   "--html=" + str(out / "test_report.html"), "--self-contained-html",
                   "--junitxml=" + str(out / "junit.xml")],
                  work, env.copy(), out / "pytest.log", 120)
    counts = dict(total=0, passed=0, failed=0, errors=0, skipped=0, xfailed=0)
    xml = out / "junit.xml"
    if xml.is_file():
        cases = ET.parse(xml).getroot().findall(".//testcase")
        counts["total"] = len(cases)
        for case in cases:
            skip = case.find("skipped")
            if case.find("error") is not None: counts["errors"] += 1
            elif case.find("failure") is not None: counts["failed"] += 1
            elif skip is not None: counts["xfailed" if skip.get("type") == "pytest.xfail" else "skipped"] += 1
            else: counts["passed"] += 1
    complete = code in (0, 1) and counts["passed"] + counts["failed"] > 0 and not counts["errors"]
    return dict(status="complete" if complete else "incomplete",
                test_counts=counts, pytest_exit_code=code)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("problem", choices=INDEX.keys())
    p.add_argument("--seconds", type=int, default=30)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--no-open", action="store_true", help="Generate report without opening browser")
    a = p.parse_args()
    if a.seconds < 1: p.error("seconds must be positive")
    problem = ROOT / INDEX[a.problem]
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    work = problem / "lab_runs" / stamp
    work.mkdir(parents=True)
    summary = dict(problem_id=a.problem, run_id=stamp, status="incomplete",
                   python=sys.version, platform=platform.platform(), seed=a.seed,
                   seconds=a.seconds)
    try:
        summary["versions"] = {x:metadata.version(x) for x in ("pytest","pynguin","pytest-cov","pytest-html")}
        names = ("solution.py", "test_manual.py")
        if (problem / "test_io.py").is_file():
            names += ("test_io.py",)
        for name in names:
            shutil.copy2(problem / name, work / name)
        # Extract literal identity without importing or executing it.
        node = ast.parse((work / "solution.py").read_text(encoding="utf-8"))
        functions = [n for n in node.body if isinstance(n, ast.FunctionDef) and n.name == "get_name"]
        if len(functions) != 1:
            raise ValueError("Define exactly one get_name() in solution.py")
        returns = [n for n in functions[0].body if isinstance(n, ast.Return)]
        if len(returns) != 1 or not isinstance(returns[0].value, ast.Constant) or not isinstance(returns[0].value.value, str) or not returns[0].value.value.strip():
            raise ValueError("In solution.py, get_name() must directly return a nonempty name or assigned alias")
        hashes = {n:digest(work / n) for n in names}
        summary["snapshot_sha256"] = hashes
        def verify():
            if any(digest(work/n)!=h for n,h in hashes.items()):
                raise RuntimeError("Snapshot changed during execution; results invalid")
        (work / "lab_pytest.ini").write_text("[pytest]\nempty_parameter_set_mark = fail_at_collect\n",encoding="utf-8")
        (work / "lab_coveragerc.ini").write_text("[run]\nbranch = True\n[report]\nexclude_also =\n    ^\\s*def get_name\\(\n",encoding="utf-8")
        env = os.environ.copy()
        env.pop("PYTEST_ADDOPTS",None)
        env.pop("PYTHONPATH",None)
        summary["manual"] = report(work,"manual",["test_manual.py"],env)
        verify()
        counts = summary["manual"]["test_counts"]
        if counts["passed"] + counts["failed"] == 0:
            raise RuntimeError("Add and execute at least one independent manual test before Pynguin feedback.")
        if "test_io.py" not in names:
            summary["io"] = {"status": "not_available"}
            raise RuntimeError("Missing test_io.py: sync the new I/O test template before Pynguin feedback.")
        summary["io"] = report_io(work, env)
        verify()
        if summary["io"]["status"] != "complete":
            raise RuntimeError("Fill and execute at least one I/O test; check reports/io/pytest.log.")
        generated = work / "generated_tests"
        generated.mkdir()
        exe = Path(sys.executable).with_name("pynguin.exe" if os.name=="nt" else "pynguin")
        gen_env = env.copy()
        gen_env["PYNGUIN_DANGER_AWARE"] = "1"
        code = invoke([str(exe),"--project-path",".","--module-name","solution",
                       "--output-path","generated_tests","--algorithm","DYNAMOSA",
                       "--ignore-methods","solution.get_name",
                       "--maximum-search-time",str(a.seconds),"--seed",str(a.seed),"-v"],
                       work,gen_env,work/"pynguin.log",a.seconds+120)
        summary["pynguin_exit_code"] = code
        if code != 0 or not list(generated.rglob("test_*.py")):
            raise RuntimeError("Pynguin did not produce tests; inspect pynguin.log")
        verify()
        summary["combined"] = report(work,"combined",["test_manual.py","generated_tests"],env)
        verify()
        for key in ("lines","branches"):
            before = {tuple(x) if isinstance(x,list) else x for x in summary["manual"]["executed_"+key]}
            after = {tuple(x) if isinstance(x,list) else x for x in summary["combined"]["executed_"+key]}
            summary["newly_covered_"+key] = sorted(after-before)
        m,c = (summary[s]["combined_coverage_pct"] for s in ("manual","combined"))
        summary["coverage_gain_percentage_points"] = round(c-m,4) if m is not None and c is not None else None
        summary["status"] = "complete"
        print("Manual and combined reports saved under",work/"reports")
    except (OSError,ValueError,KeyError,RuntimeError,ET.ParseError,SyntaxError,subprocess.TimeoutExpired) as exc:
        summary["error"] = str(exc)
        print("Incomplete:",exc,file=sys.stderr)
    finally:
        (work/"summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding="utf-8")
        print("Research data:",work/"summary.json")
        try:
            from student_report import build_report, open_report
            student_page = build_report(work, summary)
            print("Student report:", student_page)
            if not a.no_open and not open_report(student_page):
                print("Open the student report in your browser:", student_page)
        except (ImportError, OSError, ValueError, TypeError) as exc:
            print("Student report generation failed; original reports are retained:", exc, file=sys.stderr)
    return 0 if summary["status"]=="complete" else 1

if __name__ == "__main__":
    raise SystemExit(main())
