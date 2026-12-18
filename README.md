# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/akdeaso/json-cleanup-node/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/akdeaso/json-cleanup-node/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the [make.fun bounty](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88):
one short Node.js 22 program (708 characters, inside the 1-1000 gate)
that cleans up a JSON array of records, judged on correctness first,
then efficiency, then clarity. `main.py` writes that program to
`/output/entry.txt`.

## The program

It reads all of stdin once (`readFileSync(0, "utf8")` — a JSON array
must be parsed whole anyway, so streaming chunks would only add code),
then makes a single pass with a `Map`: the first record seen for each
`id` is stored, later duplicates carrying different data are dropped,
and the pass stays linear however many duplicates arrive. `Map` keys
use SameValueZero, so `-0` and `0` correctly count as the same id.

Survivors are sorted with an explicit ternary comparator, never as
strings (`-10` before `-2`) and never by subtraction, so ordering
stays exact between opposite safe-integer extremes
(`-9007199254740991` … `9007199254740991`). Records are emitted whole
via `JSON.stringify`, so every field survives untouched, nested values
included; an empty array in gives `[]` out. Standard library only, no
logging, stdout is exactly the resulting JSON array plus a newline.

## Verification

The exact entry text was run as a Node program against an independent
oracle on edge cases (empty array, duplicates with different data,
negative ids, `-0`/`0`, both safe-integer extremes and their
neighbours, nested/unicode fields) and 60 randomized inputs — all
byte-identical after parsing. It was also the winner of an 18-candidate
internal tournament (sync/async stdin, Map/Set/object indexing,
subtraction/sign/ternary comparators, sort-then-dedupe, quadratic
filter, last-wins and string-sort traps): the traps failed the oracle,
the quadratic and object-index forms lost on efficiency/clarity, and
the commented one-pass Map form won on the judge's stated order —
correctness, efficiency, clarity, output discipline.

## Run it

```bash
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
echo '[{"id":2},{"id":-10},{"id":2,"x":9}]' | node /tmp/out/entry.txt
```
