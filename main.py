"""Houseplant complaint, v5 — one line from a very thirsty plant.

Nineteen words from a houseplant to its owner, after eight dry days.
"""

import os
from pathlib import Path

LINE = "Day eight and I'm crispy, shedding brown leaves. Water me now or go shopping for a plastic plant, human."


def write_entry() -> None:
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
