# Learn to Code by Solving Problems — Student Project

A Python testing and problem-solving course companion for Daniel Zingaro's 2021 book. Contains 25 worked-problem **starter folders**, 72 new chapter exercises and two Chapter 6 refactoring revisits. No solutions or teacher answer keys are included.

## Setup / 首次配置（每台电脑一次）

1. Fork or create a private copy of this repository. **Public forks are public: do not publish identifiable student research data.** For private school submissions, use a private copy with teacher access rather than a public fork.
2. Clone your repository and open its root in PyCharm. Install Python 3.10 if missing.
3. In Terminal: macOS `python3.10 setup_local.py`; Windows `py -3.10 setup_local.py`.
4. Select existing project interpreter: `.venv/bin/python` (macOS/Linux) or `.venv/Scripts/python.exe` (Windows). Reopen Terminal and verify `python --version`.
5. If dependency installation fails, keep the exact error and contact the teacher; do not silently change versions. No Docker needed.

## Work on a problem / 每道题

Read the problem link and instructions in the comments at the top of its `solution.py`, or consult the [function interface list](INTERFACES.md). Write the solution function AND the required input/output code inside the main guard of `solution.py`. For standard-input tasks, practice reading, parsing and printing; for original file-based tasks, use the indicated `.in` and `.out` filenames. Remove the `NotImplementedError` placeholder only after implementing the entry point. In `test_manual.py`, the pytest parameterized template is already provided: fill in your own test-case tuples, including expected outputs. In `solution.py`, make `get_name()` return a nonempty literal name (private repository only) or a teacher-assigned alias. The teacher collects identity from the snapshot; it is not part of your solution coverage. Do not copy the teacher's tests. Design normal, boundary, and extreme valid cases; add invalid cases only if specified. Fill the new `test_io.py` template with complete input/output string pairs, including required newlines (use the judge's numerical tolerance where applicable). At least one independent function test and one independent I/O test must execute before Pynguin. Failed assertions are recorded; missing/empty/error-only I/O tests leave the experiment incomplete. Empty parameter lists are collection errors, not completed tests. Commit the initial version before receiving feedback.

Run from the project root:
```bash
python run_lab.py P01
```
For the first chapter exercise: `python run_lab.py C01E01`. All IDs are in [problem_index.json](problem_index.json).

The runner saves a timestamped code/test snapshot; runs manual function tests; runs separate end-to-end I/O tests; generates extra tests with Pynguin; runs manual + generated tests; writes three HTML test reports, two HTML coverage reports, JSON and JUnit XML. A failed or incomplete run is retained. The runner automatically creates and opens `student_report.html` in your browser, including separate I/O results, manual vs combined test counts, statement/branch/overall coverage, missing/new paths, generated tests, reflection prompts, and links to the original reports. Use `python run_lab.py P01 --no-open` to disable opening the browser. To view an already completed experiment without running tests again, use `python student_report.py P01` (latest run), or `python student_report.py P01 --run <timestamp>` to select a saved run. The existing report formats and research fields remain compatible; new runs add a separate io field. **Coverage is not correctness.** Pynguin executes your code and cannot infer the task specification. Run trusted code only. Timeouts do not constitute a security sandbox. Exercises with arbitrary input strings or file adapters may need special treatment; not all are guaranteed to generate useful automated tests. All three task Python files are copied into each new snapshot. The main guard and get_name() are excluded from algorithm coverage; I/O tests run as a separate stage. Existing historical runs can still be viewed without I/O data.

Copy REFLECTION_TEMPLATE.md into your problem folder as reflection.md, complete it, commit and push. Keep the first run; don't overwrite evidence. The teacher separately checks initial code against private tests. Never upload .venv or personal identifiers to public repositories.

## Contents / 目录
- [Chapter 01 — Getting Started](Chapter_01_Getting_Started)
- [Chapter 02 — Making Decisions](Chapter_02_Making_Decisions)
- [Chapter 03 — Definite Loops](Chapter_03_Definite_Loops)
- [Chapter 04 — Indefinite Loops](Chapter_04_Indefinite_Loops)
- [Chapter 05 — Lists](Chapter_05_Lists)
- [Chapter 06 — Functions](Chapter_06_Functions)
- [Chapter 07 — Files](Chapter_07_Files)
- [Chapter 08 — Sets and Dictionaries](Chapter_08_Sets_and_Dictionaries)
- [Chapter 09 — Complete Search](Chapter_09_Complete_Search)
- [Chapter 10 — Big O](Chapter_10_Big_O)

## Scope
Function signatures are course-specific adaptations of judge tasks. Book text is not reproduced; consult your copy of the textbook and original judge specifications. The 25 teacher tests are not in this student repository. Windows/macOS and Pynguin execution must be smoke-tested before school-wide rollout.

## Identity / 学生身份
Fill in get_name() for every task before running the lab. Keep your repository private and share access with your teacher. Public work must use a non-identifying alias; never put real student names or research records in a public fork. Do not add identity tests to test_manual.py; get_name() is excluded from coverage and Pynguin generation. The name function does not prove identity; the teacher also tracks the repository.

## Existing student copies / 已经开始做题的学生
Do not replace completed solution.py or test_manual.py. Merge the latest upstream changes, keep your work, and add the new main guard and test_io.py to each task. If your private copy uses a separate remote, fetch the teaching upstream and merge carefully; git pull alone may only update your own repository. For individual I/O checks, run `python -m pytest path/to/test_io.py -v` or use the PyCharm test runner. The complete lab command remains `python run_lab.py P01`.
