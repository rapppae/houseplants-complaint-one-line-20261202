"""The Houseplant's Complaint, One Line — make.fun bounty entry.

Entry (v3, 17 words, limit 20):
Day seven, no water, leaves drooping — I am literally drying out while you scroll your phone, human.

The entry is one line, a thirsty houseplant's text to its owner after a week without water.
"""

import os
from pathlib import Path

ENTRY = "Day seven, no water, leaves drooping — I am literally drying out while you scroll your phone, human."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
