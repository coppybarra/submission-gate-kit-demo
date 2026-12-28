#!/usr/bin/env python3
"""Free demo check for Submission Gate Kit (lint only).

This demo runs Ruff (check-only, no auto-fix, no cache written into the
target) on a folder and reports PASS / FAIL / INCOMPLETE. It deliberately
does NOT scan for secrets: the combined Ruff + Gitleaks gate is part of
the paid Full kit. See README.md for the Lite / Full comparison.

Ruff is found on PATH, or via the RUFF_BIN environment variable.
Exit codes: 0 = PASS, 1 = FAIL (lint errors found),
2 = INCOMPLETE (Ruff missing or bad path - do not treat as a pass).
"""

import argparse
import os
import shutil
import subprocess
import sys

__version__ = "demo-1.0.0"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="project folder to lint (read-only)")
    args = parser.parse_args()

    if not os.path.isdir(args.path):
        print(f"not a directory: {args.path}")
        print("RESULT: INCOMPLETE - demo check not proven")
        return 2

    ruff = os.environ.get("RUFF_BIN") or shutil.which("ruff")
    if not ruff:
        print("ruff: MISSING (install with: pip install ruff==0.17.8)")
        print("RESULT: INCOMPLETE (1 tool missing) - demo check not proven")
        return 2

    cmd = [ruff, "check", "--no-cache", args.path]
    print(f"== ruff: {' '.join(cmd)}")
    proc = subprocess.run(cmd, check=False, capture_output=True, text=True)
    output = (proc.stdout + proc.stderr).strip()
    if output:
        print(output)
    print(f"-- ruff: exit {proc.returncode}")

    if proc.returncode != 0:
        print("RESULT: FAIL (lint errors found)")
        return 1
    print("RESULT: PASS (lint only - no secret scan in this demo)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
