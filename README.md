[![make.fun competition](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Ezreal23/json-cleanup-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Ezreal23/json-cleanup-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

# JSON Cleanup Sprint: One Program, Perfect Output

A Node.js 22 program (standard library only) that reads a JSON array of
records from stdin, keeps the first record for each `id`, sorts the
survivors by ascending numeric `id` — negatives and large safe integers
included — and writes the resulting JSON array, every field preserved,
to stdout. One pass through a `Map` indexes the records, so nothing is
quadratic on large inputs.

## Run

```bash
python3 -P -s main.py
```

Writes the JavaScript program to `/output/entry.txt` (override the
directory with `MAKEFUN_OUTPUT_DIR`). Run that program with Node.js:

```bash
echo '[{"id":2,"a":1},{"id":-1},{"id":2,"a":9}]' | node entry.js
# [{"id":-1},{"id":2,"a":1}]
```
