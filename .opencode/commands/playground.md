---
description: Start the SlopLang playground on an optional port (default 8080).
---

Use `$ARGUMENTS` as the port, defaulting to `8080` if omitted. Require a single decimal port from 1 to 65535.

Current TCP listeners:

!`lsof -nP -iTCP -sTCP:LISTEN 2>/dev/null || nix-shell -p lsof --run 'lsof -nP -iTCP -sTCP:LISTEN'`

If the port is in use, report the listener and stop. Otherwise, run `uv run playground/server.py <port>` in the background from the project root with the selected port. Report the local URL once the server is listening.
