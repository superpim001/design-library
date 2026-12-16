# Code motion film: full reference

Moved verbatim from SKILL.md on 2026-11-09 to keep SKILL.md short. Read this in full before gate 1.

## The render contract (never bend)
- One function, seek(t) (also called renderAt(t)), paints frame t and nothing else drives the picture. Same t, same frame. It is pure: state is computed from t and the seed, never carried from the previous frame.
- No CSS transitions, timers or requestAnimationFrame in render mode. Seeded noise only, never Math.random. Run `lint-determinism.py` first; an ERROR blocks the render.
- Belt and braces: the renderer also installs a virtual clock (Date, performance.now, rAF and timers follow t, fixed epoch) and seeds Math.random / crypto per frame from the film seed, so a stray call can't make two renders differ.
- Chromium launch flags (set in cdp.mjs, not in render-frames.mjs): --force-color-profile=srgb, --font-render-hinting=none, --force-device-scale-factor=1, --autoplay-policy=no-user-gesture-required, plus the headless isolation set already there. to match howseen's deterministic rerun set, also use --deterministic-mode, --run-all-compositor-stages-before-draw, --disable-threaded-animation, and --disable-checker-imaging. those four are in cdp.mjs as of 2026-11-18; an A/B of glass-chord-switcher matched on every raw frame, both sides repeated, and the flags cost about 2.5 s.
- Seek adapters (optin/snippets/adapter-seek.js): one seek(t) for CSS animations and transitions and WAAPI via document.getAnimations(); GSAP via globalTimeline.totalTime(t) twice; Lottie via goToAndStop. anime.js is not built in; register it with __adapterSeek.register({seek: t => anim.seek(t*1000)}). Theatre.js is not built in; if used, set sheet.sequence.position = t inside seek(t). lint-determinism.py still flags CSS animation as ERROR unless waived with lint-ok.
- Readiness: after seek(t) the page waits for fonts, image decodes, canvas/WebGL work and any registered holds before the frame is captured; a timeout fails loudly and names what was still loading. Never capture on a fixed sleep.
- Any frame must render on its own without replaying earlier frames. Closed-form springs and per-change stacked springs keep this true.
- Bake history at load: if a value needs earlier frames (a camera that lags, a simulation), step it once from 0 to duration at 1/240 s, store the values, and have seek(t) interpolate them. do not carry state from the previous captured frame. for loops, start that bake from the state the loop begins in, and draw seam effects at both ends of t % duration.
- Liquid indicator: drive the two edges of a stretching shape with two tracks. the edge moving forward uses a FAST spring, the trailing edge uses a SLOW spring, so the shape stretches, then catches up.
- Time lives in frames: beats, holds and cuts are frame numbers computed from time, written as states first and effects second.
- Snap tween end times to multiples of 1/fps. steep easings such as expo.in or power4.in alias at sub-frame boundaries.
- At every seam, name the matching tween on the other side. if you can't name it, the seam is not designed yet.
- A property tweened several times in one piece can stick on a backward seek. compute it in one driver function of t, not as stacked live tweens.
- HyperFrames only, if we ever render on that engine: every timeline must fill its slot. HyperFrames hides a composition whose timeline.duration() is shorter than data-duration, which flashes a black frame. their fix is tl.to({}, { duration: SLOT_DURATION }, 0) at the start. this does not apply to our seek(t) pages.
- The last frame is captured a little before the end (3% of the duration, 50-250 ms), never at exactly t = duration, where many pages have already torn down.
- Encode: even dimensions, yuv420p tagged BT.709, no B-frames, keyframe every 2 s. `avoid_negative_ts` only on the video-only encode, never on the final audio mux (it gives a black first frame).
- Name the framework if you want one; left alone the model picks one plain HTML page.

## One-page brief (write it before any code)
```
FILM      one sentence the viewer keeps (one big idea per piece), audience, duration, formats
OBJECT    one object, one prompt sentence: name the one thing on screen and describe it in one sentence before any styling words
ASSETS    real logo, real UI screenshots, brand type and colors, audio
REFERENCE what to keep from the reference, as numbers and rules (timings, sizes, hex), and what may NOT be copied
FIDELITY  motion faithful (default), pixel faithful (only when asked to match exactly), or mixed (copy x and add y)
VISUAL    which cliches to avoid
HARD LINE never invent product screens or metrics; numbers shown come from a real model or real data
DELIVER   storyboard, contact sheet, final video, poster frame, source
```
If an asset is missing, stop and ask. Never draw a convincing fake. Free asset sources with checked licences are in the studio library (e.g. 3dicons.co, CC0: check the licence field on each icon page).

Fidelity levels (jose yes 2026-12-02 via MOMO, bookmark #54): motion faithful is the default: trigger, order, stagger, timing within 80 ms, easing family, and travel within 10 percent must match; copy, colors, fonts and images may differ. Pixel faithful only when Jose asks to match exactly: everything above plus fonts, sizes, colors, spacing and assets; mean pixel mismatch at most 2 percent, no frame above 5 percent, frames at rest at most 0.5 percent. Mixed (copy x and add y): the copied part is checked, the addition is only checked for not breaking it. These are the author's starting numbers, not validated by us. Fonts, images and code from another site still belong to their owners. Source: reanimate, https://github.com/NiazMorshed2007/reanimate commit 3f7a55a (MIT), written in our own words.

## Gate 1: references and assets approved (user approves)
- Name the reference (a frame, a short clip, or the user's own past work). Naming a style beats describing one. A real reference image beats words.
- List the real assets you will use. Show both. Wait for yes.

## Gate 2: style guide and shot list approved (user approves)
- Pull a frame every 0.5 s from the reference and study them. Take the grammar, never the subjects, logos or copy. Measure colours as hex (`sample-colors.py`), don't name them by eye.
- Write style_guide.md: palette in hex, type, shot lengths, transitions, camera, grain, banned defaults (centered title on a gradient, everything fading in at once, corner labels, glow on UI, particles for decoration).
- Write shotlist.md as a state list: each beat has an entry state, an exit state and a reason to exist, with timestamps. If you can't say why a shot exists, cut it. One shape that morphs through the story beats ten effects; for loops the last frame matches the first.
- Technique caption: every beat in the shot list (and every row of a UI motion table) carries a 3 to 10 word caption that names the mechanism, such as "badge pops on a soft spring" or "label crossfades from Claim to Claimed". Look words alone ("smooth", "premium") don't count. Run `/home/box/shared/skills-library/ui-motion-checks/technique-caption-lint.py shotlist.md` before showing it. (jose yes 2026-12-09 on athena's pick card, heyyashd review; source: heyyashd UI motion post, https://x.com/heyyashd/status/2130575302044827696, written in our own words.)
- Motion graphics are specified exactly: the exact line of text, the colours, at most 3 icons, and a still first.
- Show both files and a plan (length, size, beats). Wait for yes. Nothing past a quick test is built before this.

## Gate 3: stills of every shot (self-check)
- Build the core model first with a single input (one state, one value) and get it right before adding the rest.
- Render one still per shot (a storyboard), build a contact sheet, score each against the style guide. Fix before moving on. A wrong direction dies here for almost no cost.
- When the user gives notes on stills, collect them per still and apply them in one batch: re-renders are the slow and costly part.

## Gate 4: animatic (self-check)
- Render the whole timeline at low resolution (about 960x540, or 540x960 vertical) with placeholder audio. Check pacing, hook in the first 2 s, something new on screen every 2 to 4 s, no dead beat.
- Hardest seconds first: before the full pass, render the hardest 2-4 seconds at full size and frame rate (the fastest move, the densest overlap, a contact or occlusion, the loop seam) and run the gate 6 checks on that span alone. (bookmark #40, athemeroy production brief)

## Gate 5: full pass, polish, sound (self-check)
- Motion with mass: closed-form springs, track(t) = v0 + sum (v_i - v_(i-1)) * spring(t - t_i), one spring per target change. Give each object class its own rule: small UI snaps with minimal overshoot, panels settle, the camera glides, headlines land hard and hold long enough to read, mascots bounce on purpose. If everything overshoots, nothing feels precise.
- Animate edges separately (each side of a growing panel can lead or trail), and time a container apart from the text inside it: the box lands, then the words.
- Sound on the same clock as the picture. Measure any supplied track first (beats, downbeats) and verify the first beat against the audio. State changes on beats, big moments on downbeats, clicks and whooshes on hits. Music ducks under voice (`duck-mix.py`, house defaults). Final mix about -14 LUFS, true peak -1 dBTP or lower, and it must work on phone speakers. Procedural sound is fine when no track is supplied.
- Place each sound so its measured peak (argmax of |s|) lands on the hit, not the file start. a file with leading silence will otherwise feel late.
- Align a song by its drop, found from per-bar low-band and full-band energy, then a 20-50 ms window around the jump. start the file at drop_in_song - drop_in_film. do not trust an auto beat grid alone for the drop.
- list the 5 riskiest timestamps for a headphone check. never write "sounds good" from a waveform.
- Blindfold test: the audio should have shape without the picture. If not, sound design is unfinished.
- Interactive or WebGL pieces: test the page on modest hardware (an integrated GPU), not just the render box.

## Gate 6: checks, formats, export (user sees the result)
Run and keep the evidence:
```
delivery gate   check-video.py: codec, no B-frames, BT.709 tags, even size, A/V in sync, first/middle/last frame not blank, no single-frame jumps, and --flash for one-frame glitches the ratio test misses
contact sheet   2 frames per second, 6 across, plus the tail frame       (qa-sheets.sh)
strip           12 consecutive frames around the fastest move            (qa-sheets.sh)
phone test      frames scaled to 360 px wide                             (qa-sheets.sh)
seams           frames at each cut -0.2 s, cut, +0.2 s                   (qa-sheets.sh <cuts>)
loop check      the clip played twice back to back, plus check-video.py --loop: frame 0 vs last (position) and first motion vs last motion (velocity)
determinism     render one frame twice, hashes must match; also render about 10 frames in reverse or shuffled order and compare with the in-order hashes (bookmark #40)
revision gate   after a local fix, ssim-gate.py old vs new: mean >= 0.92, p05 >= 0.85
ui motion      for UI pieces, from /home/box/shared/skills-library/ui-motion-checks/: state-swap-check.py (crossfade, not a hard swap), radii-check.mjs (concentric corners), counter-width-lock.py (unit holds still, tabular figures), motion-tells-scan.py (2 or more tells fail)
```
- Critique pass: judge only the rendered frames, not what you meant to make, with fresh eyes (a separate reviewer or a fresh pass: the maker doesn't grade its own work). Label every claim observed, inferred or unknown. Score 1-10: hook in 2 s, readability on the intended display, motion, variety, sound sync, brand accuracy. List the 3 worst defects with timestamp, evidence and a local fix. Patch only those seconds, re-render, repeat until every score is 8+.
- Review notes are written as timestamp + the visible object or region + the operation + what must stay as it is.
- Hunt for: overlapping text, elements sliding where they should ease, corner labels, blurry scaled type, a dead beat, a stutter at the loop point.
- Formats come from the same timeline, never a crop. Vertical gets bigger type and fewer elements, square gets tighter holds, wide gets more spatial context. A campaign can be planned as a matrix (e.g. 3 hooks x 3 formats x 2 lengths) from the one timeline.
- Export one file per format plus a poster frame and a short README of decisions, and a provenance sidecar per file (`provenance.py`: seed, recipe, inputs, tool versions, assets with their rights and where they are used). Anything AI-generated is labeled expressly and conspicuously where viewers see it (end card, caption or description); the sidecar records the label.
- When a person has to fix something by hand, log it in reviews/ with the cause, so the next film fixes the process, not just the frame.


## Before/after labelled compare (Jose yes 2026-12-09, "Her pick: 1, 2, 3, 6"; ledger row 273)
Idea from a post by Amanda Sartini (@AmandaSartini), https://x.com/AmandaSartini/status/2130443005886607620, in our own words; no endorsement implied.
- When a piece shows an improvement, render BEFORE and AFTER as two clips of the same length, fps and size from two seek(t) pages, then put them side by side in one clip. BEFORE sits under a red chip (#D92D20, white bold "BEFORE"), AFTER under a green chip (#079455, white bold "AFTER"). The chips never move and never fade, so a paused frame still says which side is which.
- Same motion on both sides: the change being shown is the design, not the animation.
- Checks: check-video.py on the compare clip (pass --frames), qa-sheets.sh, and look at the contact sheet yourself. For a phone, stack the two frames (BEFORE on top) at 1080 px wide and save a jpg under 5 MB.
- Worked proof (2026-12-09): Fieldnote BEFORE and AFTER pages, two 3 s clips at 800x520, 30 fps, and a 1720x640 compare in /workspace/notes/athena/proof/2026-12-09-before-after-compare (pages/, compose_compare.py, phone_still.py, qa/). check-video.py ALL PASS, 90 frames. qa-sheets.sh keeps its mktemp folder and prints `temp kept: <path>` on exit (fixed 2026-12-09, Jose: "Fix it to keep its temp folder"); earlier that day its `rm -rf` cleanup was blocked by the no-delete guard and it exited 1, so that run's temp folder /tmp/tmp.BL0p3zPosY stays.

## Five habits (Jose yes 2026-11-10, doc-only)
Doc-only checks used with the gates. Not a new skill.
1. check the checker: plant a known defect and confirm the review catches it
2. tight seam frames: 3 frames about 1 frame apart at each seam, on top of our wider seam sheet
3. write the spring damping ratio down (1.0 = no bounce, 0.7–0.85 = premium, 0.4–0.6 = playful), because "spring" means different defaults in different libraries
4. hold text about 0.3s per word plus 0.5s, and no more than 3 flashes per second
5. patch with assert-once: a scripted edit has to match its target exactly once, or it stops
6. same setup on both sides: before any compare, say that both sides ran with the same viewport, fps, trigger, clock, seed and gpu. if they differ you measure the setup, not the work (provenance.py's sidecar holds these fields)
7. find the noise floor: capture the reference against itself before judging the copy. on a virtual clock the floor is 0; without one, whatever differs is noise. give the floor next to any ssim-gate.py result
8. stop after 5 rounds: if a row still fails after 5 fix rounds, stop and report the row, its numbers and the reason. never lower the threshold quietly
(habits 6 to 8: jose yes 2026-12-02 via MOMO, bookmark #54; source: reanimate, https://github.com/NiazMorshed2007/reanimate commit 3f7a55a (MIT), written in our own words.)

## Recipes (proposed, bookmark #28)

Doc-only until used on a real job. sources: Barty-Bart motion-graphics and howseen-ai/claude-motion-design.

- Log-space zoom: interpolate camera zoom as exp(lerp(log(z0), log(z1), ease(u))). never zoom in and out back to back.
- Flood that clears the farthest corner: a circle grows from the source object until its radius is 1.05 times the hypot to the farthest of the four canvas corners, in about 0.3-0.35 s, then contracts into the next object.
- Cut at peak velocity, with matched direction and speed on both sides. zoom keeps the sign of d(scale)/dt across the cut.
- Poster in encoded frame 0: burn the chosen poster still into frame 0 of the mp4, because X, Slack, and Discord ignore a separate cover. the still itself still follows the mid-loop habit (a designed mid-loop frame, not a random first frame). ffmpeg shape: overlay the poster png at enable='eq(n,0)'.
- Adaptive motion-blur samples, optional later: still frames 1 sample, modest motion 4, faster motion ceil(px/5) up to 64. not implemented in the motion-blur.mjs patch below, which only adds --cuts.

## Bookmark #40 additions (doc-only until used on a real job)

Sources: the @0xMovez motion course (https://x.com/0xMovez/status/2104216919033192746) and what it links: HyperFrames docs (Apache-2.0: prompting/motion, prompting/recreating-references, prompting/editing-existing-videos, concepts/determinism), buildwithhanif/claude-animation-skill (MIT, README), the WinterArc21 Austerlitz README, the athemeroy production brief (CC-BY-4.0), and the @twoclipping and @verbove spec posts. Written in our own words; no code copied. Review: /workspace/bm40/report.md.

### Direction and revisions
- Correct with absolute targets, not nudges: "dot radius = 25% of row spacing", "the intro ends at 3.0 s", not "2x finer" or "a bit shorter". Relative notes swing past the target and back. Change one thing per render and say what stays frozen.
- When a look converges, write the numbers it found (timings, counts, hex, ratios, camera path) back into style_guide.md and shotlist.md. A rejected direction changes the shot list first, then the code. Words carry countable things; soft qualities such as glow falloff or material feel do not close from text, so the source file stays the record.
- Plain words to changes, for Jose's notes:
  - "too fast": slow the camera moves to about 0.7x, leave the rest
  - "it drags": shorten each beat with its content and pull later beats earlier
  - "titles keep floating": land them, then hold still
  - "feels like slides": carry one thing across each cut and cut mid-move
  - "everything appears at once": stagger, each entrance starts before the last one settles
  - "looks bouncy or cheap": no overshoot on text or UI
  - "there's a jump at 4.2 s": match position and speed on both sides of that cut
  - "this scene is dead": give it real action (the UI working, the camera travelling on)

### Motion craft
- Move only what is live. Once something lands it holds still; only changing data keeps moving. No idle "breathing".
- Overshoot only on things with weight (cards, flaps, characters). Never on text, UI or numbers: a counter that flies past 42 shows a number that was never true.
- One idea per move. Combine properties only when they say the same thing (rise plus fade reads as arriving). No spin or zoom on text that has to be read in flight.
- A camera move travels between things. No slow creeping push-in for its own sake.
- Depth: far layers move slower, near layers faster, and at most one blurred foreground pass per shot.
- Pace to the format: a showreel gives each idea 1-4 s; a product demo holds one framing for 7-10 s while the UI works.
- Spring presets as numbers (closed-form step response, from the course figure): snappy k320 d30 (damping ratio about 0.84), default k170 d26 (about 1.0), heavy k90 d20 (about 1.05), playful k220 d14 (about 0.47). These fit habit 3.
- Drags are direct manipulation: while the cursor holds it, the value follows the cursor; on release it springs back from wherever it was.
- Detail by surface: every surface gets a base, then texture, then an edge; line weight falls off with depth.
- A character or object rig passes a pose sheet (every pose and view on one still) before any shot uses it.
- Beat check, roles: give every moving thing a role (lead, support, decoration, static). One lead per beat. No equal stagger for every item. Exits shorter than entrances. When one view replaces another while a shape resizes, the old view leaves fast and the new one starts as the old one goes. Never a long crossfade with both views fully visible. App screen numbers from emil (stagger 30 to 80 ms per item, under about 300 ms total, old view out near 90 ms) are starting points. Film beats can run longer. (jose yes 2026-12-02 via MOMO, bookmark #53, reworded after #55; source: emil kowalski skills pack, https://github.com/emilkowalski/skills commit f2a50de (MIT), and its docs at https://aiforui.dev/skills (catalog dated 2026-12-01), written in our own words.)
- State swaps: a button label, icon or toggle that changes state crossfades through at least 3 in-between frames (stacked layers, short, linear opacity is fine). No hard swap and no dip to black. Measure it on the frames with `/home/box/shared/skills-library/ui-motion-checks/state-swap-check.py <frames> --box x,y,w,h`. A number changing in place rolls like an odometer and never overshoots. (jose yes 2026-12-09 on athena's pick card, heyyashd review; source: heyyashd UI motion post, https://x.com/heyyashd/status/2130575302044827696, written in our own words.)
- Phone gesture scene: the finger drives the picture 1:1 while it is down. On release, project the release velocity forward (decay constant about 0.998, Apple style) and choose the landing point from where it would stop, so a flick lands where it was going. Dismiss on distance or on velocity. Rubber band at the edges: (overshoot * dimension * 0.55) / (dimension + 0.55 * abs(overshoot)). All of it computed from t. Show the change as two phone frames with the same simulated finger, each labeled with its real values, and add a slow motion cut. Low priority: use when Jose next asks for a phone clip. (jose yes 2026-12-02 via MOMO, bookmark #53, reworded after #55; source: emil kowalski skills pack, https://github.com/emilkowalski/skills commit f2a50de (MIT), and its docs at https://aiforui.dev/skills (catalog dated 2026-12-01), written in our own words.)

### Handmade, still deterministic
- For a stop-motion or hand-drawn feel, hold each position for exactly two frames, quantized on the frame index, with per-element jitter from a seed. Say "two frames", not "0.067 s". A hold set in seconds drifts into uneven one- and three-frame steps.
- Name seeds per element ("title-jitter", "leaf-3") instead of drawing from one running sequence, so adding an element does not reshuffle the others.

### Sound and narration
- Derive sound cues from the picture's own event list (each hit, impact or footstep). When the scene has depth, delay distant sounds (343 m/s) and pan them by screen position.
- In a narrated film, make the voice track first, measure its word timings, then time the shots to them.

### Honesty
- An explainer says what it is: an illustration or a checked explanation. List the simplifications made for the screen (exaggerated relief, rounded numbers, an invented sequence) in the README that ships with it.
