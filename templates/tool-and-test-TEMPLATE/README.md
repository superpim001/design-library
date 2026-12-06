# tool and test template

A copy-and-rename starter for a small opt-in tool plus its test. Plain language, generic, no app names. Any bot (including a code bot) should be able to follow this.

Do not edit these template files to become a real tool. Copy them into the right tools folder, rename them, and fill in the real header and checks. Do not add this template itself to `tests/run-all.sh`.

Related files: `/home/box/shared/design-library/templates/ledger-row-TEMPLATE.md`, `/home/box/shared/design-library/idea-ledger.md`, `/home/box/shared/design-library/rules.md`.

## what is in this folder

- `example-tool.py` — a tiny, runnable sample tool (count non-empty lines, write a JSON report). Its header has a **why it exists** line that must link to the ledger row id once this is a real tool.
- `test_example-tool.sh` — a matching test. It prints `PASS`/`FAIL` lines and a `RESULT:` line, and exits 0 only if every check passed. One check would fail if the tool treated an empty input as success.
- this README

Stdlib and bash only. No installs.

## before you build

1. Add a ledger row for the idea first (use the ledger row template). Give it a plain name, a landing file, and a status.
2. Build it as an opt-in tool or a skill section. A default changes only after Jose says yes.
3. Needs an install, a GPU or an account? Stop, mark the row blocked, and say exactly what it needs. Ask first.
4. Same failure twice: stop and report.
5. Do not edit existing tools, skills, or `tests/run-all.sh` until you are actually adding this new test (and only then, only the one line that lists the new test).

## how to turn this into a real tool

1. Copy this folder's two code files (not this README) into the tools tree you are extending, usually `/home/box/shared/skills-library/code-motion-film-tools/` (defaults) or `.../optin/` (opt-in).
2. Rename them to the plain name: `loudness-normalize.py` and `tests/optin/test_84-loudness-normalize.sh` (opt-in) or `tests/test_loudness-normalize.sh` (default suite).
3. Rewrite the tool. Keep a header with:
   - what it does and how to run it
   - `why it exists: <one line>` plus `ledger row: <id>` pointing at `idea-ledger.md`
4. Rewrite the test so it would fail if the tool did nothing, or did the wrong thing. Source `tests/optin/lib.sh` when the test lives in that folder (`ok`, `want_fail`, `finish`, temp dir `$W`, tools dir `$T`, optin dir `$O`).
5. Add the test to the suite (see below). Do not hook this template up.
6. Run the new test once, then the full suite (`tests/run-all.sh`). "Pass" needs proof: the log path or the suite's `OVERALL` line.
7. Put the log path on the ledger row and leave **last used** blank until the tool runs on a real project.

## how to add the test to tests/run-all.sh

There are two existing patterns. Follow the one that matches where you put the tool. Change only the list of tests, not how the runner works.

### A. A default tool (next to encode.sh, duck-mix.py, and the other main tools)

1. Put the test in `tests/test_<name>.sh` (or `.py` if the test is Python).
2. Open `tests/run-all.sh`. In the `for t in ...` list, add `test_<name>.sh` at the end of the list. Do not remove or reorder the tests that are already there unless you were asked to.
3. The runner already writes the test's output to `tests/logs/test_<name>.log` and prints `PASS`/`FAIL` plus the `RESULT` line. You do not write the log from inside the test.
4. Leave `tests/optin/run-optin.sh` alone.

### B. An opt-in tool (under optin/, not a default)

1. Put the tool in `optin/<plain-name>.py` (or `.sh` / `.mjs`).
2. Put the test in `tests/optin/test_<row>-<slug>.sh` (example: `test_84-loudness-normalize.sh`). Start it with `source "$(dirname "$0")/lib.sh"`.
3. You usually do **not** edit `tests/run-all.sh`. It already calls `tests/optin/run-optin.sh`, which already runs every `tests/optin/test_*.sh` and writes `tests/logs/optin/<row>-<slug>.log`.
4. Add one line for the new tool to `optin/README.md` (the list of opt-in tools). Do not change existing tools or defaults.

## how to run this template by itself (proof only)

Do not add it to `run-all.sh`. From this folder:

```bash
mkdir -p /workspace/temp-cache/idea-to-skill-recipe
LOG=/workspace/temp-cache/idea-to-skill-recipe/test_example-tool.log
{ echo "# $(date '+%F %T %Z') test_example-tool.sh"; bash ./test_example-tool.sh; } > "$LOG" 2>&1
echo exit:$?
grep '^RESULT' "$LOG"
```

The test makes its own temp dir under `/tmp` and deletes only that dir when it finishes.
