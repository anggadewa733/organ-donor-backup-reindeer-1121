"""Santa's backup reindeer, named in one line.

The field is saturated with Plan Bambi, Kevin, Gary and Greg waiting
on standby. This name skips the bench entirely: the backup is not a
spare flyer, he is the spare part. Rudolph's nose is the one
irreplaceable organ on the sleigh, and Organ Donor is already typed
and matched for it — the consequence twist lands in the last word.
"""

import os
from pathlib import Path

LINE = "Meet Organ Donor, Santa's backup reindeer: if Rudolph's nose fails, his is already a match."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"gate is 1-160 characters, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.startswith("Meet Organ Donor,"), "entry must name the backup reindeer"
    assert LINE.endswith("already a match."), "entry must land the match twist"
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters, written to {target})")


if __name__ == "__main__":
    main()
