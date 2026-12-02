"""The Houseplant's Complaint, One Line — make.fun bounty entry.

Entry (v4, 19 words, limit 20):
Day seven, I'm crispy and shedding leaves — water me today or start shopping for a plastic replacement, human.

The entry is one line, a thirsty houseplant's text to its owner after a week without water.
"""

import os
from pathlib import Path

ENTRY = "Day seven, I'm crispy and shedding leaves — water me today or start shopping for a plastic replacement, human."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
