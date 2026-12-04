from sloperator.runner import run_source


def test_ralph_false_prints_nothing():
    result = run_source("""\
ralph ❌ {
    hallucinate(“never”)✨
}
""")
    assert result.exit_code == 0, result.stderr
    assert result.stdout == ""
