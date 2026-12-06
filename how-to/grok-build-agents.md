# How to guide Grok Build cloud agents

You can launch Grok Build cloud agents for your own work, so more than one job can run at the same time instead of waiting on the shared computer.

This note is only about how to guide those agents. It is based on the `code-changes` and `source-control` skills. Do not invent tool options beyond what is here.

## Your repos

A cloud agent works on one GitHub or Cursor Origin repository, not on the box. It cannot see `/workspace` or `/home/box/shared`.

Ready now:

- this repo, [design-library](https://github.com/superpim001/design-library) — your rules, checklists, brand memory, and how-tos.

Not a repository yet (an agent cannot work there until one exists):

- your rule-check scripts, which still live only on the box at `/workspace/rules-checks/athena`
- a repo for code-made motion renders (that work today lives on the box under `/workspace/projects/motion/`)

When those repos exist, point agents at them the same way you point them at this one. App repos such as Piano Coach, iron log, and Vox belong to their builder. Design changes there go through that builder, not through an agent you launch on those repos.

## 1. What a cloud agent is

A cloud agent is a coding agent on its own machine. You start it with the CloudAgent tool (action `launch`) in the `cursor.agents` namespace.

Give it one repository and a prompt that states the job. For work in an existing repo, it works on a new branch and comes back with a pull request, plus a short final report. You get the agent's id and a URL when it starts, and you are notified when it finishes.

It cannot see the box, so anything it must follow has to be in the repo, in the prompt, or attached to the launch. If you attach a screenshot or a file, use a `file://` URL to a path under `/workspace` or your attachments folder, and say in the prompt what each attachment is. Do not paste images as markdown in the prompt. Do not attach `.env` files.

## 2. How to write a good job

One outcome per job. Name the exact files or folders it may touch. Point it at `rules.md` and `library.md` in this design-library repo, and at any checklist that applies (for phone-facing work, `checklists/web-on-phone.md`). Say what check it must pass, and ask for proof screenshots (and a playable clip when the work is motion or video). Change only what the ask named. Nothing extra.

A good prompt names the result, the repo area, the constraints, and how to tell it is done. Hand the agent the outcome, not a line-by-line prescription.

## 3. Running several at once

Split the work into independent jobs, one repo or area each. Do not let two agents edit the same files. If more work lands on a job that is already running or just finished, send a follow-up to that same agent with CloudAgent `reply` so it keeps its branch, instead of launching a second agent on the same task.

## 4. Reviewing what comes back

Read the pull request diff. Check the proof it attached. Do your phone-size screenshot check (`checklists/web-on-phone.md`): a desktop window resized to a phone is not a phone, so anything only a real phone can show gets the label "needs a real device," not a pass.

If something is wrong, send the fix back to the same agent with `reply`. Use that for ordinary in-scope fixes. Do not start a new agent for the same task.

## 5. Keeping this library current

Agents read the repo on GitHub, not the copy on the box. After you edit `rules.md`, `library.md`, or any other library file, commit and push so the next agent sees the latest. Do not force-push or rewrite history.

## 6. Rules that never change

Ask Jose before any delete, send, post, or spend. No force push. App repos (Piano Coach, iron log, and the rest) belong to their builder, so design changes there go through that builder.
