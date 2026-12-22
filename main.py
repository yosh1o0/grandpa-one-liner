#!/usr/bin/env python3
"""Write one line: grandpa's funniest one-liner.

Contract: exactly one line, at most 200 characters, written to
$ENTRY_OUTPUT_DIR/entry.txt (default /output/entry.txt).
The line and its length are also printed to stdout.
"""

import os
from pathlib import Path

# Candidate lines considered while drafting:
# 1. "I am not old, I am just chronologically gifted."
# 2. "Back in my day, we had to walk uphill both ways, and we liked it."
# 3. "At my age, getting lucky means finding my car in the parking lot."
# 4. "I don't need a hearing aid, everyone else needs to speak up."
# 5. "My memory is fine. It is the recall that retired before I did."
#
# Draft v1 used candidate 3, the parking-lot joke. On reflection it
# is well worn and could belong to any older comic. Revision: make it
# unmistakably a grandpa — sixty years of marriage, still telling the
# same jokes, and a wife whose hearing loss is doing him a favour.
# Warm first, punchline last.

LINE = (
    "Your grandma and I have been married 60 years, and she still "
    "thinks I'm funny. The hearing loss helps."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, f"line is {len(LINE)} chars, limit is 200"

    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
