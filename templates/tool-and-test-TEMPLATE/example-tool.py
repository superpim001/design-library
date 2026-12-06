#!/usr/bin/env python3
"""example-tool.py — TEMPLATE. Copy and rename this when you build a real tool.

why it exists: this is the blank example that ships with the idea-to-skill recipe,
so a bot can copy a working tool+test pair. Replace this line with the real reason
and point it at the ledger row, e.g. ledger row: 84 (idea-ledger.md).

What it does: count non-empty lines in a text file and write a small JSON report
(path, non-empty line count, sha256 of the file). Generic on purpose: no app names,
stdlib only, no installs.

usage: example-tool.py <input.txt> <report.json>
exit 0 on success; 1 if the input is missing, unreadable, or has no non-empty lines.
"""
import hashlib, json, sys
from pathlib import Path

def main(argv):
    if len(argv) != 3:
        print("usage: example-tool.py <input.txt> <report.json>", file=sys.stderr)
        return 2
    src, dest = Path(argv[1]), Path(argv[2])
    if not src.is_file():
        print(f"FAIL input not found: {src}", file=sys.stderr)
        return 1
    data = src.read_bytes()
    text = data.decode("utf-8")
    nonempty = sum(1 for line in text.splitlines() if line.strip())
    if nonempty < 1:
        print(f"FAIL no non-empty lines in {src}", file=sys.stderr)
        return 1
    report = {
        "path": str(src),
        "nonempty_lines": nonempty,
        "sha256": hashlib.sha256(data).hexdigest(),
        "bytes": len(data),
    }
    dest.write_text(json.dumps(report, indent=2) + "\n")
    print(f"wrote {dest} nonempty_lines={nonempty} sha256={report['sha256'][:12]}...")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
