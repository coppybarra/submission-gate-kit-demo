# Submission Gate Kit — Demo Test Evidence

Date: 2026-12-29 (Asia/Seoul). Environment: Linux x86_64, Python 3.12.3,
Ruff 0.17.8 installed in an isolated virtual environment (nothing
installed system-wide) and passed to the demo via `RUFF_BIN`.

Scope: this file records tests of the **free demo in this repository**
(`demo_check.py`, lint only). The demo does not scan for secrets; the
combined Ruff + Gitleaks gate is part of the paid Full kit and its source
is not included here.

## Tests (run from the repository root)

### T1 — Passing sample → exit 0 ✅

```bash
python3 demo_check.py examples/passing
```

Output: `All checks passed!`, `-- ruff: exit 0`,
`RESULT: PASS (lint only - no secret scan in this demo)`, **EXIT=0**.

### T2 — Failing sample (lint errors) → exit 1 ✅

```bash
python3 demo_check.py examples/failing
```

Output summary: Ruff reported `F401 os imported but unused`
(`examples/failing/main.py:9:8`) and `F821 Undefined name greeting`
(`examples/failing/main.py:14:11`), `Found 2 errors`, exit 1;
`RESULT: FAIL (lint errors found)`, **EXIT=1**. Both errors are
intentional in the sample.

### T3 — Missing tool simulation → exit 2 ✅

```bash
env -i PATH=/nonexistent /usr/bin/python3 demo_check.py examples/passing
```

Output: `ruff: MISSING (install with: pip install ruff==0.17.8)`,
`RESULT: INCOMPLETE (1 tool missing) - demo check not proven`, **EXIT=2**.

### T4 — Bad path → exit 2 ✅

```bash
python3 demo_check.py ./does-not-exist
```

Output: `not a directory: ./does-not-exist`,
`RESULT: INCOMPLETE - demo check not proven`, **EXIT=2**.

### T5 — Demo code lints clean under the bundled config ✅

```bash
ruff check --no-cache demo_check.py examples/passing
# All checks passed! EXIT=0
python3 -m py_compile demo_check.py examples/passing/main.py   # OK
```

The bundled `ruff.toml` carries a per-file ignore for `S603` on
`demo_check.py`, because running Ruff as a subprocess (fixed argument
list, no shell) is the demo's entire job.

### T6 — No secrets or private material in this repository ✅

The repository was grepped for common secret patterns (GitHub token,
API-key, AWS key, private-key header, Slack and Google API key shapes),
email addresses, and local home-directory paths. **No matches.** The
paid Full kit source, its templates, and the Lite checklist file are
not included in this demo repository.
