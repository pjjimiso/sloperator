from sloperator.runner import run_source


def test_less_than_binds_more_tightly_than_equality():
    result = run_source("hallucinate(1 < 2 == ✅)✨")

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "✅\n"
