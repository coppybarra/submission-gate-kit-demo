# Examples

Run from the repository root:

```bash
python3 demo_check.py examples/passing   # expected: RESULT: PASS, exit code 0
python3 demo_check.py examples/failing   # expected: RESULT: FAIL, exit code 1
```

- `passing/main.py` — clean sample code with no lint errors.
- `failing/main.py` — deliberately broken: an unused import (Ruff `F401`)
  and an undefined name (Ruff `F821`). It exists so you can see what a
  failing check looks like. Do not copy it into a real project.

Note: because `failing/` is intentionally broken, running the demo on
this whole repository will fail. That is expected — run it on your own
project folder instead.
