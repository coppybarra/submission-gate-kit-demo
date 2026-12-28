"""Deliberately broken sample: the gate should fail (exit code 1).

Contains two intentional lint errors:
- an unused import (Ruff F401)
- an undefined name (Ruff F821)
Do not copy this file into a real project.
"""

import os  # intentionally unused import


def main() -> None:
    """Print a greeting using a name that does not exist."""
    print(greeting)  # undefined name on purpose


if __name__ == "__main__":
    main()
