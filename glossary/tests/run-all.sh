#!/bin/bash
# glossary tests. The suite runs twice: once with the real glossary-lint (must pass) and once against
# a stub that always says PASS (must fail). Writes tests/logs/glossary-<date>.log. OVERALL line at the end.
. /workspace/helper-rm-guard/guard/activate.sh athena
HERE="$(cd "$(dirname "$0")" && pwd)"
LOG="$HERE/logs/glossary-$(date +%Y-%m-%d-%H%M%S).log"
{
echo "== glossary-lint tests $(date '+%Y-%m-%d %H:%M:%S %Z')"
echo "== expected hash check"
( cd "$HERE" && sha256sum -c expected/expected-glossary.sha256 )
echo "== suite: glossary + brief cases (test_glossary.py), real tool"
python3 "$HERE/test_glossary.py"; REAL1=$?
echo "== stub control: the same suite against a tool that always says PASS (must FAIL)"
GLOSSARY_LINT="$HERE/stub-always-pass.py" python3 "$HERE/test_glossary.py"; STUB1=$?
if [ "$REAL1" = 0 ] && [ "$STUB1" != 0 ]; then echo "OVERALL: PASS (real glossary-lint passes; the always-pass stub fails, exit $STUB1)"; RC=0
else echo "OVERALL: FAIL (real exit $REAL1, stub exit $STUB1; the stub must fail)"; RC=1; fi
exit $RC
} 2>&1 | tee "$LOG"
RCALL=${PIPESTATUS[0]}
echo "log: $LOG"
exit $RCALL
