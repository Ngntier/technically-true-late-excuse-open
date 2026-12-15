import os
from pathlib import Path

APOLOGY = "Sorry I'm late:"
ROUTE = "I took a shortcut that was shorter on the map"
COST = "and longer in my life."


def excuse() -> str:
    # Distance shrank; the morning did not.
    return f"{APOLOGY} {ROUTE} {COST}"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(excuse() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
