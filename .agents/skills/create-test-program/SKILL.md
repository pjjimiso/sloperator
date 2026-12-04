---
name: create-test-program
description: Use when asked to demonstrate a SlopLang feature with a runnable example and an exact-output test.
---

# Create a test program

1. Identify the requested language feature. If none was supplied, ask which feature to demonstrate. Read `docs/spec.md` from the project root and use its rules to determine the behavior the example should show.
2. Inspect related programs in `examples/`. Choose an unused descriptive filename and write a small `examples/<name>.slop` that exercises the feature. Make the behavior visible with `hallucinate`: every example must terminate successfully with nonempty, deterministic stdout.
3. Derive the expected stdout from the spec and the program. Add the filename and its exact expected string to `tests/test_example_outputs.py`, following the file's existing pattern. If the module is absent, create a parametrized pytest test with `(filename, expected_stdout)` cases. Read the actual example as UTF-8 relative to the repository root (located via `__file__`), execute it with `sloperator.runner.run_source`, and assert `exit_code == 0`, empty `stderr`, and `stdout == expected_stdout`. Include all spaces, Unicode characters, and newlines, including the final `\n`.
4. Run `uv run pytest tests/test_example_outputs.py tests/test_examples.py -q` from the project root. If output differs, check the example and expectation against the spec; report any interpreter discrepancy rather than copying unexpected output into the test.
