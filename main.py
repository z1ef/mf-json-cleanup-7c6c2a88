"""Write the JSON cleanup entry text to /output/entry.txt."""

import os

ENTRY_TEXT = """// JSON cleanup: keep the first record for each id, sorted by ascending numeric id.
const chunks = [];
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => chunks.push(chunk));

process.stdin.on("end", () => {
  const records = JSON.parse(chunks.join(""));

  // One pass: keep the first whole record for each id (so every field survives);
  // later duplicates, whatever data they carry, are dropped.
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) {
      firstById.set(record.id, record);
    }
  }

  // Sort only the survivors. Their ids are unique, so a direct numeric
  // comparison orders them correctly, including negatives and large safe integers.
  const sortedRecords = [...firstById.values()].sort((a, b) =>
    a.id < b.id ? -1 : 1,
  );

  process.stdout.write(JSON.stringify(sortedRecords));
});
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
