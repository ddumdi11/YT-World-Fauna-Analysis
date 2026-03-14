"""Command-line entry point placeholder."""

import sys


def main(argv: list[str] | None = None) -> int:
    """Run the YT Fauna CLI (placeholder)."""
    args = argv or sys.argv[1:]
    if args:
        print("CLI not implemented yet. Received args:", args)
    else:
        print("YT Fauna tooling not yet implemented. See docs for progress.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
