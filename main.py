"""Write the judged entry: one short Node CSV-dedupe program (main.mjs)."""

import os

ENTRY = """// main.mjs - CSV dedupe: one read, one pass, one write; no CSV parsing.
import {readFileSync, writeFileSync, readdirSync} from 'node:fs';
const a = process.argv[2];
const id = a ? a.replace(/^.*\\//, '').replace(/\\.(in|csv)$/, '')
  : readdirSync('/input').find(f => f.endsWith('.in'))?.slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
const seen = new Set(), out = lines.length ? [lines[0]] : []; // header once
for (let i = 1; i < lines.length; i++) {
  const row = lines[i], size = seen.size; // whole lines compared as-is
  seen.add(row); // one lookup; size grows only on a first occurrence
  if (seen.size !== size) out.push(row); // keep first, original order
}
writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
