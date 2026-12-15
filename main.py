"""Emit one technically true excuse for being late."""

import os
from pathlib import Path

EXCUSE = (
    "My alarm didn't fail me; it went off at 7:00 exactly "
    "— PM, as I had so carefully specified."
)


# Precision is not the same as punctuality; the meridiem saw to that.
def destination() -> Path:
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    root.mkdir(parents=True, exist_ok=True)
    return root / "entry.txt"


def main() -> None:
    destination().write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
