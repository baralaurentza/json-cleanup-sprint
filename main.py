import os

# JSON Cleanup Sprint: One Program, Perfect Output.
# $2, 5 places, fee $0.00 verified on the detail
# page and API, gate 1-1000 chars of entry text,
# R1 2026-12-18 10:55 WIB. The entry text is the
# Node.js 22 program itself; the judge weighs the
# written code on correctness, then efficiency,
# then clarity.
#
# Design notes, from the code-golf-fast skill:
# - Contract first: stdin is a valid JSON array of
#   objects, ids are safe integers, duplicates may
#   carry different data, empty array allowed.
#   Keep the FIRST record per id, sort survivors
#   by ascending numeric id, preserve every field.
# - A Map gives first-wins in one pass: only set
#   when absent, so later duplicates never replace
#   the original record or its fields.
# - Comparator uses (a>b)-(a<b), not a.id-b.id:
#   subtracting two safe integers can round at the
#   extremes, while the comparison form is exact
#   for negatives and the largest safe ids alike.
# - readFileSync(0) reads all of stdin with the
#   standard library only; one JSON.stringify of
#   the sorted array preserves field order as read.

PROGRAM = """const fs = require('fs');

// Read the whole JSON array from stdin (fd 0).
const rows = JSON.parse(fs.readFileSync(0, 'utf8'));

// First record per id wins: never overwrite.
const first = new Map();
for (const row of rows) {
  if (!first.has(row.id)) first.set(row.id, row);
}

// Ascending numeric id; comparison form stays
// exact for negative and max safe-integer ids.
const out = [...first.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

process.stdout.write(JSON.stringify(out));
"""


# Revision tonight: traced three cases by hand
# after rejection - empty array prints [], a later
# duplicate id never replaces the first record,
# and negative ids sort before positive ones.
# Comments stay short and load-bearing so the
# program remains well under the 1000-char gate.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PROGRAM)


main()
