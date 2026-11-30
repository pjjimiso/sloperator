# Sloperator agent notes

## Commands and validation

- Run commands from the repository root with `uv` (Python 3.13+). The CLI is
  `uv run sloperator.py <file.slop>`, not an installed `sloperator` command.
- After every code change, run `uv run ruff format` and `uv run ruff check`.
  Fix any issues in the changed files and rerun both checks.
- For validation, use `/validate`; its workflow is in
  `.agents/skills/validate/SKILL.md`. Run `uv run ty check` separately for type checking.
- For future comparison tests in `tests/test_comparisons.py`, run
  `uv run pytest tests/test_comparisons.py -q` from the repository root.
- Focus a regression run with `uv run pytest tests/test_unary_minus.py -q`;
  append `::test_unary_minus_rejects_booleans` to select that test.

## Interpreter changes

- Before changing syntax or semantics, read `docs/spec.md`. SlopLang source uses
  `“ ”`, `—`, and `✨`, not straight quotes, `//`, or semicolons.
- `sloperator/runner.py` is the shared execution boundary. Prefer `run_source()`
  for interpreter regression tests; it returns `stdout`, `stderr`, and `exit_code`.
  Diagnostics include a trailing newline, and output preceding a runtime error is retained.
- `--check` only tokenizes and parses: it does not check runtime types, undefined
  names, or `loadbearing` initializer restrictions. Those restrictions are enforced
  in the evaluator before evaluating the initializer.
- Keep SlopLang semantics separate from Python's: use `is_number()` to exclude
  booleans from arithmetic, preserve type-strict equality, and truncate integer
  division toward zero rather than flooring or converting through floats.
- Recursion tests should go through the runner, which raises Python's recursion
  limit so the interpreter's 500-call limit can be reached and reported as a language error.
- `tests/test_examples.py` discovers every `examples/*.slop` file automatically;
  each must terminate successfully and produce nonempty stdout. Keep failing or
  silent regression programs inline in tests instead.

## OpenCode tooling

- The local `run_slop` tool runs files relative to the project root via
  `.opencode/plugins/run-slop.ts`; its result uses `exitCode`, unlike the Python
  runner's `exit_code`.
