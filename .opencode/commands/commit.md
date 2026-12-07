---
description: Review and commit project changes, then rebase onto origin/main.
---

1. From the project root, review `git status --short`, `git diff`, and `git diff --cached`. Inspect any new files before staging them.
2. Stage the reviewed project changes with `git add -- <paths>`. If there is nothing to commit, stop.
3. Use `git commit -m` with the message below as a single literal argument. If the message is empty, ask for one.
4. After the commit succeeds, run `git pull --rebase origin main` and report the result.

Commit message:

$ARGUMENTS
