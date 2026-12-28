"""Clean sample project: the gate should pass (exit code 0)."""


def greet(name: str) -> str:
    """Return a friendly greeting."""
    return f"Hello, {name}!"


def main() -> None:
    """Print a greeting."""
    print(greet("world"))


if __name__ == "__main__":
    main()
