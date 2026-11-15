from sloperator.runner import run_source


def test_call_used_directly_as_an_argument():
    source = """clanker add(a, b) {
    ship a + b✨
}
clanker double(n) {
    ship n * 2✨
}
hallucinate(double(add(2, 3)))✨"""
    result = run_source(source)

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "10\n"
