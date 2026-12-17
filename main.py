import os

PROGRAM = """\
// JSON cleanup: keep the first record per id, sort by numeric id.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: the first record seen for each id wins; later
// duplicates are dropped whatever data they carry. (A Map
// also treats -0 and 0 as the same id, as it should.)
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Sort numerically, so negatives and large safe integers order
// by value rather than as strings; comparing with < and > keeps
// that exact where subtracting ids could round. Records are
// kept whole, so every field of each survivor is preserved.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id),
);

process.stdout.write(JSON.stringify(cleaned) + "\\n");
"""


def main():
    assert 1 <= len(PROGRAM) <= 1000
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
