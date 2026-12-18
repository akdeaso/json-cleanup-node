"""Write the JSON Cleanup Sprint entry program to /output/entry.txt.

The entry is a Node.js 22 program (standard library only) that reads a
JSON array of objects from stdin, keeps the first record for each id,
sorts the survivors by ascending numeric id, and writes the resulting
JSON array to stdout with every field preserved.
"""

import os

ENTRY = r'''import { readFileSync } from "node:fs";

// Keep the first record seen for each id. One Map pass is linear however
// many duplicates arrive, and Map keys treat -0 and 0 as the same id.
const firstById = new Map();
for (const record of JSON.parse(readFileSync(0, "utf8"))) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Sort numerically, never as strings (-10 before -2), with a comparator
// that stays exact between opposite safe-integer extremes. Records go
// out whole, so every field survives; an empty array stays empty.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0,
);
process.stdout.write(JSON.stringify(sorted) + "\n");
'''


def main() -> None:
    # Fail fast if the entry ever drifts outside the 1-1000 character
    # gate, instead of writing a program the judge would reject.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(
            f"ENTRY length {len(ENTRY)} is outside the 1-1000 character gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
