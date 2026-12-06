#!/usr/bin/env bash
# test_example-tool.sh — TEMPLATE. Copy and rename this when you add a real tool test.
# Pattern (same idea as code-motion-film-tools/tests/optin/): print PASS/FAIL lines
# and a RESULT line; exit 0 only if every check passed. The suite runner writes this
# output to a log (tests/logs/<name>.log, or tests/logs/optin/<row>-<slug>.log).
# This template is not part of run-all.sh. To prove it works on its own, redirect
# or set LOG to a scratch path such as /workspace/temp-cache/.
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
TOOL="$HERE/example-tool.py"
W="$(mktemp -d /tmp/tool-template-XXXX)"
f=0
p=0
ok(){ if [ "$1" = 0 ]; then echo "PASS  $2"; p=$((p+1)); else echo "FAIL  $2"; f=$((f+1)); fi; }
finish(){
  echo "RESULT: $([ $f = 0 ] && echo "ALL PASS ($p)" || echo "$f FAIL, $p pass")"
  echo "temp dir left in place: $W"
  exit $f
}

# known input: 3 non-empty lines, plus blanks
printf 'alpha\n\n  beta  \n\ngamma\n' > "$W/in.txt"
python3 "$TOOL" "$W/in.txt" "$W/ok.json"; ok $? "tool exits 0 on a file with non-empty lines"

python3 -c '
import json, hashlib, pathlib, sys
w = pathlib.Path(sys.argv[1])
rep = json.loads((w / "ok.json").read_text())
data = (w / "in.txt").read_bytes()
ok = (
    rep.get("nonempty_lines") == 3
    and rep.get("sha256") == hashlib.sha256(data).hexdigest()
    and rep.get("bytes") == len(data)
)
sys.exit(0 if ok else 1)
' "$W"
ok $? "report has nonempty_lines=3 and a matching sha256"

# missing file must fail
python3 "$TOOL" "$W/missing.txt" "$W/no.json" >/dev/null 2>"$W/missing.err"
[ $? != 0 ] && [ ! -f "$W/no.json" ] && grep -q "not found" "$W/missing.err"
ok $? "missing input exits non-zero and writes no report"

# whitespace-only file must fail (this is the check that would catch a tool that always says success)
printf '   \n\n\t\n' > "$W/blank.txt"
python3 "$TOOL" "$W/blank.txt" "$W/blank.json" >/dev/null 2>"$W/blank.err"
[ $? != 0 ] && [ ! -f "$W/blank.json" ] && grep -q "no non-empty lines" "$W/blank.err"
ok $? "whitespace-only input exits non-zero (would fail if the tool treated it as success)"

finish
