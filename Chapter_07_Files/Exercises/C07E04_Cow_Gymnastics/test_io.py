"""C07E04 — Independent end-to-end input/output tests.
Use complete judge input and expected output, including required newlines.
Tests create gymnastics.in and inspect gymnastics.out in a temporary directory.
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
    (tmp_path / "gymnastics.in").write_text(input_text, encoding="utf-8")
    result = subprocess.run([sys.executable, str(SOLUTION)], cwd=tmp_path,
                            input="", text=True, encoding="utf-8",
                            capture_output=True, timeout=10)
    assert result.returncode == 0, result.stderr
    output = tmp_path / "gymnastics.out"
    assert output.is_file(), "Expected output file: gymnastics.out"
    assert output.read_text(encoding="utf-8") == expected_output
