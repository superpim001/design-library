# ledger row template

Copy this when you add an idea to `/home/box/shared/design-library/idea-ledger.md`. One row per idea, written right when you take the idea (keep / keeper / copy / take / steal / adopt). Plain names only (what it does, e.g. `loudness-normalize`), never "hyperframes #84".

Do not edit this template in place to record a real idea. Copy the fields into a new ledger row. Back up the ledger before you edit it (`idea-ledger.md.bak-<YYYY-MM-DD-HHMMSS>`), change only the rows you meant to, and check with a diff.

A default changes only after Jose says yes. Needs an install, a GPU or an account? Mark it blocked and say exactly what it needs; ask first, never guess. Same failure twice: stop and report.

## fields

- **id** — short number. Next unused `#` in the ledger (the live table's first column).
- **source link** — the bookmark, article, repo or review the idea came from (a URL and/or a local path). Maps to the ledger's `source bookmark` column.
- **plain name** — a short, reusable name for what it does (`loudness-normalize`, `virtual-clock`). Not a source nickname.
- **one-line claim** — what the idea actually says, in one plain line.
- **landing file + section** — the exact file and section heading where it landed, or `none` if it did not.
- **status** — one of the values already used in the ledger (see below). Do not invent a new spelling.
- **test log** — path to the passing test log, or the suite's `OVERALL` line, when status is a tested/pass form. Leave blank for doc-only or not-done rows. In the live table this still lives inside the `status` cell, the way existing rows already do; keep it here so it is not forgotten.
- **last used** — when the tool last ran on a real project (date and project, one short note). Leave blank until then. A test run does not count. Maps to the ledger's `last used` column.

How to write the live table row (columns `# | source bookmark | idea | landing file + section | status | last used`): put **plain name** then an em dash then **one-line claim** in the `idea` cell; put the test log path in the `status` cell after the status value, same as existing tested rows; leave `last used` empty until a real project run.

## allowed status values

These match what `idea-ledger.md` already uses (counts as of the 2026-11-09 ledger). Prefer the three named in the ledger's own rule; use a variant only when it already fits.

From the ledger rule:

- `done/tested` — built, and a test passed. Put the log path in **test log** and in the status cell (`done/tested: <log path>`).
- `done/doc-only` — written into a skill or doc, no tool test. A short note in parentheses is already used, e.g. `(pre-existing)` or `(not built)`.
- `not done` — skipped or not built. Put why after a colon (`not done: <why>`).

Variants already in the ledger (use these when they fit; do not invent new ones):

- `done/doc-only, staged` — the text is in `/workspace/idea-ledger-staging/<skill>/`, not yet in the live skill (live workflow skills change only through Jose via MOMO).
- `tested pass YYYY-MM-DD (Jose ok via MOMO):` — used for optional installs or one-off tests that are not house-default tools. Include what was tested and the log path.
- `pass, opt-in (built and tested YYYY-MM-DD, Jose via MOMO; becomes a default only if Jose approves):` — built as an opt-in tool, not a default. Include the log path.
- `blocked-needs-GPU` — used once, next to a CPU-step pass, when the rest needs a GPU that is not approved or installed. For any other blocker, say `not done:` or `blocked-needs-<thing>:` and name exactly what it needs.

If none of these fit, use `not done:` plus why, or ask. Do not mint a new status spelling on your own.

## blank form

```
id:
source link:
plain name:
one-line claim:
landing file + section:
status:
test log:
last used:
```

## filled example

This is a copy of ledger row 84, only to show the shape. Do not paste it back into the ledger.

```
id: 84
source link: HyperFrames (via 10-30 #15), /workspace/hyperframes-audit/sub/H1-notes.md
plain name: loudness-normalize
one-line claim: LUFS tolerance 0.5 LU, +12 dB gain ceiling, TP -1.5
landing file + section: /home/box/shared/skills-library/code-motion-film-tools/optin/loudness-normalize.py (opt-in, not a default; list in /home/box/shared/skills-library/code-motion-film-tools/optin/README.md)
status: pass, opt-in (built and tested 2026-11-09, Jose via MOMO; becomes a default only if Jose approves)
test log: /home/box/shared/skills-library/code-motion-film-tools/tests/logs/optin/84-loudness-normalize.log
last used: (blank — fill only when this tool runs on a real project, not a test)
```

As a live table row that would look like:

```
| 84 | HyperFrames (via 10-30 #15), /workspace/hyperframes-audit/sub/H1-notes.md | loudness-normalize — LUFS tolerance 0.5 LU, +12 dB gain ceiling, TP -1.5 | /home/box/shared/skills-library/code-motion-film-tools/optin/loudness-normalize.py (opt-in, not a default; list in /home/box/shared/skills-library/code-motion-film-tools/optin/README.md) | pass, opt-in (built and tested 2026-11-09, Jose via MOMO; becomes a default only if Jose approves): /home/box/shared/skills-library/code-motion-film-tools/tests/logs/optin/84-loudness-normalize.log |  |
```

(The real row 84 already exists and was not rewritten when this example was added.)
