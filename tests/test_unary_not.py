import pytest

from sloperator.runner import run_source


def test_unary_not_flips_booleans():
    result = run_source("hallucinate(!✅, !❌, !!✅)✨")

    assert (result.stdout, result.stderr, result.exit_code) == ("❌ ✅ ✅\n", "", 0)


def test_unary_not_precedence():
    result = run_source("""clanker ready() {
    ship ✅✨
}
hallucinate(!ready(), !❌ && ❌, !✅ != 1)✨""")

    assert (result.stdout, result.stderr, result.exit_code) == ("❌ ❌ ✅\n", "", 0)


@pytest.mark.parametrize(
    ("operand", "type_name"),
    [("0", "number"), ("“”", "string"), ("noop()", "nil"), ("noop", "clanker")],
)
def test_unary_not_rejects_non_booleans(operand: str, type_name: str):
    result = run_source(f"clanker noop() {{}}\nhallucinate(!{operand})✨")

    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == (
        "SlopLang runtime error at line 2: "
        f"operand of unary '!' must be a boolean, got {type_name}\n"
    )
