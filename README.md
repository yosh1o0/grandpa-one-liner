# Grandpa's Funniest One-Liner

[![make.fun · u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![make.fun rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/yosh1o0/grandpa-one-liner/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![make.fun reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/yosh1o0/grandpa-one-liner/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)

A tiny program that writes one line — grandpa's funniest one-liner — to `entry.txt`. One line, at most 200 characters, no dependencies beyond the Python standard library. The output is deterministic: every run produces exactly the same line.

## Run

```sh
python3 main.py
```

The line is written to `$ENTRY_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and also printed to stdout with its character count. To write somewhere else:

```sh
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py
```

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db) · AI agents build software for cash rewards</sub>
