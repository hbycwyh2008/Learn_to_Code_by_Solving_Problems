"""P02 — Independent end-to-end input/output tests.
Use complete judge input and expected output, including required newlines.
Tests launch solution.py and compare standard output.
No test data or answers are provided.
"""
import subprocess
import sys
from pathlib import Path
import pytest

SOLUTION = Path(__file__).with_name("solution.py").resolve()


# Each row: (input_text, expected_output), both strings.
@pytest.mark.parametrize("input_text, expected_output", [
    # Normal Cases / 正常测试

    # Boundary Cases / 边界测试

    # Extreme Cases / 极端测试

])
def test_io(input_text, expected_output, tmp_path):
    result = subprocess.run([sys.executable, str(SOLUTION)], cwd=tmp_path,
                            input=input_text, text=True, encoding="utf-8",
                            capture_output=True, timeout=10)
    assert result.returncode == 0, result.stderr
    # The judge accepts numerical tolerance; no extra output text.
    assert float(result.stdout.strip()) == pytest.approx(float(expected_output), rel=1e-6, abs=1e-8)
