# Submission Gate Kit — Free Demo

A small, read-only demo of the idea behind **Submission Gate Kit**: before
you submit, ship, or hand off a Python project, run one check and get a
clear pass/fail answer instead of eyeballing the folder at deadline time.

This repository is the **free demo**. It shows the lint half of the gate
(Ruff, check-only) on two tiny sample projects. The paid Full kit adds the
secret scan (Gitleaks, with findings redacted) and runs both checks as one
gate. Nothing here edits your code or submits anything — it only reports.

## Quick start

Requirements: Python 3.9 or newer, and
[Ruff](https://github.com/astral-sh/ruff) (free, MIT; tested/pinned:
`0.17.8`).

```bash
pip install ruff==0.17.8

# Passing sample — expected: RESULT: PASS, exit code 0
python3 demo_check.py examples/passing

# Failing sample — expected: RESULT: FAIL, exit code 1
python3 demo_check.py examples/failing

# Your own project
python3 demo_check.py ./my-project
```

On Windows, use `py` instead of `python3` (for example
`py -m pip install ruff==0.17.8` and `py demo_check.py .\my-project`).
If Ruff lives somewhere unusual, point the demo at it explicitly:
`RUFF_BIN=/path/to/ruff python3 demo_check.py ./my-project`.

## What the results look like

### Passing case

```text
$ python3 demo_check.py examples/passing
== ruff: ruff check --no-cache examples/passing
All checks passed!
-- ruff: exit 0
RESULT: PASS (lint only - no secret scan in this demo)
```

Exit code `0`. The sample in `examples/passing/` is clean: no unused
imports, no undefined names, no style errors under Ruff's default rules.

### Failing case

```text
$ python3 demo_check.py examples/failing
== ruff: ruff check --no-cache examples/failing
F401 [*] `os` imported but unused
 --> examples/failing/main.py:9:8
...
F821 Undefined name `greeting`
  --> examples/failing/main.py:14:11
...
Found 2 errors.
-- ruff: exit 1
RESULT: FAIL (lint errors found)
```

Exit code `1`. `examples/failing/` is deliberately broken — an unused
import (`F401`) and an undefined name (`F821`) — so you can see exactly
what a failing check looks like. Do not copy it into a real project.
Because that sample is intentionally broken, running the demo on this
whole repository folder will fail; that is expected. Run it on your own
project folder instead.

### Incomplete case

If Ruff is not installed, or the path is not a directory, the demo says
so and exits with code `2`:

```text
RESULT: INCOMPLETE (1 tool missing) - demo check not proven
```

Exit code `2` means the check was **not proven**. It is never a pass —
install the missing tool and run again. The same three-way contract
(`0` PASS / `1` FAIL / `2` INCOMPLETE) is what the Full kit uses, which
makes both easy to wire into scripts and CI: any non-zero code stops the
pipeline.

## What's in this demo

```text
.
├── demo_check.py          # free lint-only demo check (this repo)
├── ruff.toml              # optional starter Ruff config
├── examples/
│   ├── passing/           # clean sample — demo passes (exit 0)
│   └── failing/           # deliberately broken — demo fails (exit 1)
├── TEST-EVIDENCE.md       # recorded test runs for this demo
├── LICENSE                # MIT, for this demo repository only
└── README.md
```

`ruff.toml` is an optional starter configuration (line length 88,
Python 3.11 target, `E/F/B/UP/RUF/S` rules, where `S` adds security
checks). Copy it into your project only if you want those rules; the
demo works without it.

## Demo vs. Lite vs. Full

Ruff and [Gitleaks](https://github.com/gitleaks/gitleaks) are both free
and open source (MIT), and you can run them yourself. What the kit sells
is the integration and the deadline workflow around them: one command,
redacted secret findings, a pre-submission checklist, and templates.

| | This demo (free, GitHub) | Lite (free, Gumroad) | Full ($19, Gumroad) |
|---|---|---|---|
| Lint check (Ruff, read-only) | ✅ `demo_check.py` | via checklist + config | ✅ |
| Secret scan (Gitleaks, redacted) | ❌ | ❌ | ✅ |
| One combined PASS/FAIL/INCOMPLETE gate | ❌ (lint only) | ❌ | ✅ `gate.py` |
| Starter `ruff.toml` | ✅ | ✅ | ✅ |
| Pre-submission checklist | summary below | ✅ one-page checklist | ✅ |
| pre-commit + VHS demo templates | ❌ | ❌ | ✅ |
| Passing / failing examples | ✅ | ❌ | ✅ |

- **Lite (free):** https://sanhyen.gumroad.com/l/vcmxho
- **Full ($19):** https://sanhyen.gumroad.com/l/vpqev

### The checklist, in short

The Lite checklist walks the final hour before submission: lint passes,
the project runs from a clean folder, dependencies are pinned, a secret
scan passes on the exact artifact being submitted, no `.env` or
hard-coded keys are included, the README and demo link work without
login, and the final artifact is re-checked after the last edit. If a
secret was ever pushed, rotate (revoke + reissue) it — deleting the line
is not enough, and a folder scan does not clean Git history.

## Safety notes and limits

- The demo is **read-only**: Ruff runs with `--no-cache` (no
  `.ruff_cache` written into your project) and without `--fix`.
- A passing demo means "no lint errors found" — nothing more. It does
  **not** scan for secrets, prove your code correct, or guarantee any
  competition, review, or submission outcome.
- Even the Full kit's secret scan is pattern-based: Gitleaks can miss
  secrets and can flag false positives. It is not a full security audit.
- If a real secret is ever flagged, rotate/revoke it. Deleting it from
  the current files does not remove it from Git history.

## Need a customized check?

Need a customized Python submission check? I offer linting, secret
scanning, and pre-submission validation services on
[Fiverr](https://www.fiverr.com/leesanghyen/run-a-lint-and-secret-scan-gate-on-your-python-project-before-you-submit?utm_source=github&utm_medium=readme&utm_campaign=submission-gate).
The gate is read-only: your code is never modified during the check, and
findings are reported with file and line references and secrets redacted.

## License

This demo repository is released under the [MIT License](LICENSE), so
you may use, copy, and modify the demo code and samples freely.

That MIT license covers **only this demo repository**. The Submission
Gate Kit Lite and Full downloads on Gumroad are separate products under
their own buyer license (personal and commercial use; no resale or
redistribution of the kit itself). Ruff and Gitleaks are separate
open-source projects under their own MIT licenses and are not bundled
here or in the kit.

## AI disclosure

This demo, its samples, and its documentation were prepared with AI
assistance and then tested as recorded in
[TEST-EVIDENCE.md](TEST-EVIDENCE.md). The test evidence shows the exact
commands and exit codes that were verified. As with any tool output,
verify the results on your own project before relying on them for a
real submission.
