from pathlib import Path

ENTRY = """import { readFileSync, writeFileSync } from 'node:fs';

const id = process.argv[2];
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line

// One pass: Set gives O(1) exact-row lookup; header stays separate,
// so a data row equal to the header is still kept once.
const seen = new Set();
const out = [];
for (let i = 0; i < lines.length; i++) {
  let row = lines[i];
  if (row.endsWith('\\r')) row = row.slice(0, -1);
  if (i === 0) {
    out.push(row);
  } else {
    const before = seen.size;
    seen.add(row);
    if (seen.size > before) out.push(row);
  }
}

writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');
"""

Path('/output/entry.txt').write_text(ENTRY, encoding='utf-8')
