---
name: code-motion-film
description: >-
  Use this when making a short code-rendered motion piece (app intro, logo loop,
  product or tutorial film, vertical short) where a seek(t) page is rendered to
  mp4: six gates from brief to export, with approvals only at gates 1, 2 and the
  final result.
---
# Code motion film (six gates)

A short film is a program that paints exactly what the screen shows at second t. A headless browser asks for each frame, ffmpeg joins them. The prompt is a tenth of the result; the brief, the checks and the review loop are the rest.

Source idea: https://x.com/seeconvm/status/2106096193235259564 (read in full 2026-10-28), plus the 0xkerazcity playbook. Local paths, tools and house rules live in the studio's rules file, not here. Later ideas (HyperFrames, @m4lkxx, @naometzger, @elvar_official, @e1genqq, bookmark #11) are mapped in /home/box/shared/design-library/idea-ledger.md.

## Tools (tested, no installs)
`/home/box/shared/skills-library/code-motion-film-tools/` (README there; `tests/run-all.sh` re-runs every test):
- render: `render-frames.mjs <page.html> <outDir> --fps --duration --width --height --seed` (virtual clock, seeded random, readiness gate, settle, tail back-off)
- lint before capture: `lint-determinism.py <page>`
- encode + gate: `encode.sh <frames> <fps> <out.mp4> [audio.wav]`, then `check-video.py <out.mp4> [--flash] [--loop] [--cuts ...]`
- sound: `duck-mix.py --bed --voice [--sfx] --out` (house mix defaults, -14 LUFS, TP -1). optional beat check: `/home/box/venvs/librosa/bin/python optin/beat-grid.py <music> --cuts ...` (librosa venv only)
- review: `qa-sheets.sh <out.mp4> <prefix> [cuts]`, `ssim-gate.py <old> <new>`, `sample-colors.py <file> --at t x,y`
- sidecar: `provenance.py write <out.mp4> --seed --recipe ...`; transparent overlays: `encode-alpha.sh`
- 3D shots: the blender-render skill (`/home/box/shared/skills-library/blender-render/`)

## Full reference (read before gate 1)
`reference.md` in this folder has the render contract (never bend), the one-page brief template, and the full checks for each gate. Read it in full before starting.

## Shot rules for product films (ui-skills review, Jose yes 2026-12-16 "All 13 (skip decks)", approved "Yes, all three")
Covers ui-skills ideas 10, 11 and 13. The six gates above stay unchanged.
- open close, not wide. rhythm close / wide / close.
- one idea per shot. hard cuts only, and keep moving through the cut.
- how shot A leaves decides how shot B arrives.
- no idle breathing, glow pulses or drifting loops (motion-tells-scan.py catches these).
- hold the brand mark at least 1 s. use the product's own design tokens, never new colours.
- the first frame is the cover: it has to work as a still.
- check the contact sheet at the shown width and at 390 px.
- don't take motion-doctrine's 500 ms total stagger.

## App shots and framed screenshots
- show real app screens, as a photo-like shot or a rounded window on a plain stage.
- one test: can you read the headline and recognise the product at phone size.
- light-grey ui fades on a light stage: give it a darker stage or a 1 px outline.
- render locally with headless chrome (ui/_page.mjs in superpim001/athena-rule-checks, folder ui/, merged in PR #3 at 62317bc can take the screenshot).

## Explainers and lesson videos (in-app tutorials, "how to play this piano part")
- about one minute. the voice is the clock: cut to the words.
- the object is the explanation: draw it (isometric where it helps), with exactly one accent colour on the part to watch.
- check the text on every frame at 390 px.

Sources for the three sections above: https://www.ui-skills.com/skills/ibelick/filming-software, https://www.ui-skills.com/skills/heygen-com/motion-doctrine, https://www.ui-skills.com/skills/vincentwei1021/video-shotcraft, https://www.ui-skills.com/skills/rieranthony/product-film, https://www.ui-skills.com/skills/teddarific/what-if, https://www.ui-skills.com/skills/benjitaylor/stageshow, https://www.ui-skills.com/skills/danny/motion-ad (rules only, no npm or Remotion install), https://www.ui-skills.com/skills/ibelick/photographing-software, https://www.ui-skills.com/skills/1weiho/clean-ui-shot, https://www.ui-skills.com/skills/1weiho/cinematic-shot, https://www.ui-skills.com/skills/mengto/html-explainer-video, https://www.ui-skills.com/skills/wheresryan22/anatomy. Written in our own words.

## Five habits (Jose yes 2026-11-10, doc-only)
Doc-only checks used with the gates. The same list is in `reference.md`. Not a new skill.
1. check the checker: plant a known defect and confirm the review catches it
2. tight seam frames: 3 frames about 1 frame apart at each seam, on top of our wider seam sheet
3. write the spring damping ratio down (1.0 = no bounce, 0.7–0.85 = premium, 0.4–0.6 = playful), because "spring" means different defaults in different libraries
4. hold text about 0.3s per word plus 0.5s, and no more than 3 flashes per second
5. patch with assert-once: a scripted edit has to match its target exactly once, or it stops

## Three loop and still habits (Jose yes 2026-11-12, doc-only)
Source: @seanaiux "paper widgets" review, bookmark #15 (https://x.com/seanaiux/status/2116240216751247393), written in our own words; none of their prompt text is used.
1. write a "done when" still-checklist into the brief: the exact on-screen values at named times (empty at t = 0, a mid still, a late still, and the last frame), then check the render against it
2. pick a designed mid-loop still for reduced motion and for the poster (everything in, one state already changed, nothing caught mid-move), not frame 0
3. give the piece named mid-loop beats, a second and a third event after the intro, so it isn't only an entrance; don't use fade-and-slide-up as the entrance for them
## Sound review (bookmark #28, Barty-Bart sound-effects, approved by jose via MOMO 2026-11-18 and applied)
Doc-only until used on a real job.
- list the 5 riskiest timestamps for a headphone check (largest cut-to-beat error, long sounds such as typing or risers, and the reveal). never write "sounds good" from a waveform.

Gates, in order:
1. References and assets approved (user approves).
2. Style guide and shot list approved (user approves).
3. Stills of every shot (self-check).
4. Animatic (self-check).
5. Full pass, polish, sound (self-check).
6. Checks, formats, export (user sees the result).

## Approvals
- The user approves at gate 1, gate 2 and the final result. Gates 3 to 6 run on the gate 2 approval, and a failed self-check is fixed before anything is shown.
- A missing asset or unclear reference is a blocker: ask, or render one test frame, before hundreds of polished wrong ones.

## Keep it for next time
One folder per brand or piece: brief.md, style_guide.md, shotlist.md, assets/ (approved only), src/ (the seekable composition), reviews/ (contact sheets, defect notes, intervention log), out/ (one export per format, each with its .provenance.json). Decisions live in these files, not in the chat, so the next film is mostly swapping the brief and the assets.
When the work is split across parallel workers, write guide.md first (style, shared helpers, naming, timing rules) so every part is built the same way. (bookmark #40: PDoomVideo's ANIMATION_GUIDE.md pattern)

## Limits
Code wins on UI motion, product films, data stories, typography and explainers. Photoreal scenes, complex characters and organic movement still want footage or a video model. Footage edits follow the footage-edit skill (/home/box/shared/skills-library/footage-edit/).

## Version notes
- 2026-11-12: bookmark #15 review: added the three loop and still habits (done-when still-checklist, designed mid-loop still, named mid-loop beats). approved by jose via MOMO 2026-11-12.
- 2026-11-24, bookmark #40: guide.md before parallel work; new "Bookmark #40 additions" section, a hardest-seconds sample in gate 4 and an out-of-order determinism check in gate 6 of reference.md. approved by jose via MOMO 2026-11-24.
- 2026-11-18, bookmark #28: sound-review rule (5 headphone timestamps, never "sounds good" from a waveform); check-video --flash/--loop and beat-grid.py named in the tools list. approved by jose via MOMO 2026-11-18 and applied.
