# Sloperator agent notes

## Project layout

- `sloperator.py`: CLI entry point.
- `sloperator/`: lexer, parser, evaluator, and shared execution boundary (`runner.py`).
- `tests/`: interpreter and CLI tests.
- `examples/`: runnable SlopLang programs.
- `docs/`: language documentation.

## Validation

Run from the repository root with `uv` (Python 3.13+):

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

## Regression tests

- Run commands from the repository root with `uv` (Python 3.13+). The CLI is
  `uv run sloperator.py <file.slop>`, not an installed `sloperator` command.
- After every code change, run `uv run ruff format` and `uv run ruff check`.
  Fix any issues in the changed files and rerun both checks.
- For validation, use `/validate`; its workflow is in
  `.agents/skills/validate/SKILL.md`. Run `uv run ty check` separately for type checking.
- For future comparison tests in `tests/test_comparisons.py`, run
  `uv run pytest tests/test_comparisons.py -q` from the repository root.
- Add regression tests for bug fixes and changes to syntax, runtime behavior, or diagnostics.
- Prefer `sloperator.runner.run_source()` for interpreter regressions; assert
  `stdout`, `stderr`, and `exit_code`.
- Keep failing or silent programs inline in tests. Every `examples/*.slop` file
  is tested automatically and must succeed with nonempty stdout.

## Language behavior

Read [the SlopLang specification](docs/spec.md) before changing syntax or semantics;
it is the source of truth for language behavior.
