"""Write the JSON cleanup entry text to /output/entry.txt."""

import os

ENTRY_TEXT = """// JSON cleanup (Node.js 22): keep the first record per id, sort by ascending numeric id.

async function main() {
  const chunks = []; // stdin chunks, joined once below (linear)
  process.stdin.setEncoding("utf8");
  for await (const chunk of process.stdin) chunks.push(chunk);
  const records = JSON.parse(chunks.join(""));

  // One pass: the first record per id is kept whole, so every field
  // survives; later duplicates are dropped, whatever data they carry.
  const seenIds = new Set();
  const survivors = [];
  for (const record of records) {
    if (!seenIds.has(record.id)) {
      seenIds.add(record.id);
      survivors.push(record);
    }
  }

  // Explicit </> is exact (-1/0/1) for all safe integers, negatives
  // included; (a.id - b.id) can round near +/-(2^53 - 1).
  survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));

  process.stdout.write(JSON.stringify(survivors)); // [] in, [] out
}

main();
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
