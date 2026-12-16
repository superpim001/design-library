# AGENTS.md: how every agent works in this repo

This repo is Athena's design rules, checklists, brand memory, and how-tos. Every agent that works here, including Grok Build cloud agents, follows pstack's poteto mode.

## Load pstack first
- Before anything else, look for pstack's poteto-mode skill file on your machine: `find ~/.cursor/plugins ~/.grok -path '*skills/poteto-mode/SKILL.md' 2>/dev/null | head -1`. If the file exists, read it in full by that path and follow it in full. It is hidden from your skill list on purpose (it is slash-command only), so a missing skill-list entry does not mean it is absent, and a `/poteto-mode` line in your prompt may arrive as plain text.
- Only if that file does not exist, follow the rules below. They are copied from pstack's poteto-mode skill (pstack 0.15.46, github.com/cursor/plugins, `pstack/skills/poteto-mode`). In your final report, say which one you did and quote the path you read.

## Scope (Jose's rules, these win over everything below)
- Do exactly what the brief asks. No extra features, no restyling, no "while I'm here" changes.
- Never delete files you did not create for this change. Never force push or rewrite history.
- Open a pull request. Never merge it; Jose merges.
- No new dependencies unless the brief says so.

## Non-negotiables (from poteto-mode)
- First step: restate the goal and the smallest change that meets it, then proceed. Open the PR's `## Why` and your final report with the goal.
- A question you can settle by running something: prototype it instead of asking.
- Code: name the data shape first.
- Prose, PR text and commit messages: plain, short, no filler.
- A number you measured: say what limits it and rule out that it measured something else.
- In your report, name each principle that shaped a decision and the choice it changed.

## Principles (from poteto-mode)
Core
- Laziness protocol: bias to deletion and the smallest change that solves the problem. No new layers or abstractions you don't need.
- Foundational thinking: settle core types and data structures before writing logic.
- Redesign from first principles: fold a new requirement in as if it had been there from day one.
- Attack the premise: if two fixes sharing one premise failed, write the premise down and test it before a third.
- Subtract before you add: remove dead weight first, then build on the simpler base.
- Minimize reader load: fewer layers and less hidden state; collapse one-caller wrappers.
- Outcome-oriented execution: converge on the target design; don't keep throwaway compatibility states.
- Experience first: choose what is best for the person using it over what is easiest to build.
- Exhaust the design space: for a decision with no precedent, try 2-3 competing prototypes before committing.
- Build the lever: build the script or tool that does or proves the work, so a reviewer can rerun it.

Architecture
- Model the domain: encode it in a structure (typed model, table, state machine) instead of scattered conditionals.
- Boundary discipline: validate at system boundaries, trust internal types, keep core logic pure.
- Type system discipline: make illegal states unrepresentable; parse external data at the boundary.
- Make operations idempotent: commands and loops reach the same end state on retry.
- Migrate callers then delete legacy APIs, in one wave.
- Separate before serializing shared state: remove sharing between concurrent writers first.

Verification
- Prove it works: verify against the real artifact (real pages, real scores), not "it compiles".
- Fix root causes: trace each symptom to the first place it went wrong and fix it there.
- Sequence verifiable units: small steps, each ending in a check, verified before the next.
- Test behavior, not implementation: tests assert what users of the code observe.
- Explain the number: before trusting a score or timing, find what limits it.

Delegation and meta
- Guard the context window: keep bulk output out of the main thread; summarize.
- Never block on the human for reversible work inside the brief: do it, show the result.
- Encode lessons in structure: if you write the same instruction twice, make it a test, lint or script.

## Autonomy (from poteto-mode, narrowed by Jose's scope rules above)
- Reversible work inside the brief: just do it.
- Always stop and report for irreversible actions: force push, deploys, deleting data, messages to people.
- Say no when something doesn't earn its place. Candor over agreement.

## Writing the report
Short declarative sentences. Lead with what changed. Give each claim its evidence or label it measured, inferred or guess. Never hand Jose a check you could run.
