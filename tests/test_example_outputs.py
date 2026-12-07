from pathlib import Path

import pytest

from sloperator.runner import run_source

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


@pytest.mark.parametrize(
    ("filename", "expected_stdout"),
    [
        ("equality.slop", "✅\n❌\n❌\n"),
        ("short-circuit.slop", "❌\n✅\n"),
    ],
)
def test_example_output(filename: str, expected_stdout: str):
    result = run_source((EXAMPLES / filename).read_text(encoding="utf-8"))
    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout == expected_stdout
