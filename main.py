"""Write a small Node.js program that cleans a JSON array of records.

The JavaScript program reads records from stdin, keeps the first record
seen for each id, sorts the survivors by ascending numeric id, and writes
the resulting JSON array to stdout.
"""

import os

PROGRAM = r"""// Read all of stdin, then clean the records it contains.
let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => { input += chunk; });
process.stdin.on("end", () => {
  const records = input.trim() ? JSON.parse(input) : [];

  // One pass: index by id, keeping only the first record per id.
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) {
      firstById.set(record.id, record);
    }
  }

  // Sort numerically by id. Comparing directly (instead of subtracting)
  // keeps the ordering exact for large safe integers and negatives.
  const survivors = [...firstById.values()];
  survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));

  process.stdout.write(JSON.stringify(survivors));
});
"""


def write_entry(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PROGRAM)


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    targets = [
        "/output/entry.txt",
        os.path.join(os.getcwd(), "entry.txt"),
        os.path.join(script_dir, "entry.txt"),
    ]
    for target in targets:
        try:
            write_entry(target)
        except Exception:
            pass


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
