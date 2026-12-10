import pytest

from sloperator.runner import run_source


def test_variable_with_digit_can_be_assigned_and_read():
    result = run_source("slop score2 = 40✨\nscore2 = score2 + 2✨\nhallucinate(score2)✨")
    assert result.exit_code == 0, result.stderr
    assert result.stdout == "42\n"
    assert result.stderr == ""


def test_digits_in_function_and_parameter_names():
    result = run_source(
        "clanker add2(value1, value2) { ship value1 + value2✨ }\nhallucinate(add2(40, 2))✨"
    )
    assert result.exit_code == 0, result.stderr
    assert result.stdout == "42\n"
    assert result.stderr == ""


@pytest.mark.parametrize("source", ["slop 2x = 0✨", "clanker 2x() {}", "clanker f(2x) {}"])
def test_identifier_cannot_start_with_digit(source: str):
    result = run_source(source)
    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr.startswith("SlopLang syntax error at line 1:")
