"""A grandpa's funniest one-liner, written to entry.txt."""

import os
from pathlib import Path

# Candidate lines considered:
# - "I didn't survive 40 years of marriage by winning arguments, I survived by napping through them."
# - "At my age, getting lucky means finding my glasses while I'm wearing them."
# - "Your grandma says I snore like a tractor, which is unfair - tractors stop when you turn the key."
# - "I keep my hearing aids in a drawer so your grandma's stories get the director's cut, not the whole film."
# Critique: the marriage-nap line is flat, the glasses gag is a stock joke, and the hearing-aid line needs explaining. The tractor comparison is concrete and visual, so the revision sharpens it into a fairness complaint on behalf of tractors.
LINE = "Your grandma says I snore like a tractor, which is unfair to tractors — they stop when you turn the key."


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
