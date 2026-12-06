# Skills and tools (for Jose)

A plain list of what the bots can already reach for, grouped by kind of work. Each line is a name and one sentence, taken from the file itself (not guessed). This is a finding aid, not a new set of rules.

Opt-in helpers are not defaults; they become a default only if you say yes. Paths and “when to use it” notes live in `/home/box/shared/design-library/skill-index.md` (125 entries, including the four tools under `/home/box/shared/tools/`).

## Looking at a website or a screen

- **see-a-website** — Look at a public website (layout, images, hero, scroll motion), click through it, and test motion (cursor-follow, hover paths, drags, intro animations, WebGL/3D) with real-time timed frames and exact CSS animation timings.
- **see-site.sh** — Looks at a public web page like a person would (scroll, click through, or test motion) and saves screenshots, clips, and notes, using headless Chrome, ffmpeg, and Python, with nothing to install.
- **see-site.mjs** — The headless Chrome capture script that see-site.sh calls, talking to Chrome directly with no extra packages.
- **see-site-motion.py** — Builds the timed contact strip (with the cursor drawn on) and the motion and render-check notes that see-site.sh saves with a capture.
- **use-alter-for-the-screen** — When a task needs to see or work with the user's Mac screen, locate a setting, or change a setting the user requested, use the Alter connector before asking for screenshots, recordings, or click-by-click help.

## Watching a video or listening to sound

- **watch-video-visually** — Turn a video into notes a bot can read and look at: transcript, what is on screen, clicks/actions, plus key-frame pictures.
- **listen.py** — Loads an audio file and prints its length, estimated tempo, loudness over time, sounding regions, quiet gaps, and detected hits or clicks.
- **tesla-lock-sound** — Turn a sound (file, link, TikTok, YouTube, or a notateslaapp.com lock-sound page) into a Tesla lock chime: trim and convert to LockChime.wav under 5 seconds and under 1 MB, 16-bit PCM WAV, then hand the file over.

## Making motion, films, and 3D shots

- **code-motion-film** — Six-gate method for a short code-rendered motion piece: a seek(t)/renderAt(t) page is captured to mp4.
- **rossark-motion-skill** — A method for calm, believable motion on drawn things (characters, plants, fabric, fire, smoke, water, icons, logos, charts, scenes): never teleport, small amplitudes, arcs and pivots, overlap and follow-through.
- **gsap-core** — Official GSAP skill for the core API: gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion).
- **gsap-timeline** — Official GSAP skill for timelines: gsap.timeline(), position parameter, nesting, playback.
- **gsap-scrolltrigger** — Official GSAP skill for ScrollTrigger: scroll-linked animations, pinning, scrub, triggers.
- **gsap-react** — Official GSAP skill for React: useGSAP hook, refs, gsap.context(), cleanup on unmount.
- **gsap-frameworks** — Official GSAP skill for Vue, Svelte and other non-React frameworks: lifecycle, scoping selectors, cleanup on unmount.
- **gsap-plugins** — Official GSAP skill for plugins: registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEase, EasePack, CustomWiggle, CustomBounce, GSDevTools.
- **gsap-utils** — Official GSAP skill for gsap.utils: clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe.
- **gsap-performance** — Official GSAP skill for performance: prefer transforms and opacity, avoid layout thrashing, will-change, batching, stagger vs many tweens, gsap.quickTo() for frequently updated properties.
- **blender-render** — Script and render 3D shots with Blender headless (no GUI) so every render can be re-made and composited: background python, scripting mistakes to avoid, recipe + seed next to every render, per-frame camera JSON, RGBA alpha pass, image sequences, AI-content labels.
- **demo_scene.py** — Tiny seeded Blender test scene: blender --background --factory-startup --python demo_scene.py -- OUT_DIR SEED [FRAMES].
- **render_sidecars.py** — Import inside a Blender script: setup_alpha (transparent RGBA PNG), render_sequence (f00001.png...), bake_camera (per-frame camera-to-world in Z-up and Y-up), write_recipe (recipe.json with seed, script hash, rerun command).

## Editing real footage

- **footage-edit** — Edit real footage (talks, interviews, screen recordings, podcasts, product clips) into cuts that can be revised safely: source-time cut/keep ledger with protected pauses, independent layers, rough cut first, one targeted revision at a time with an isolation check, honest editable-project claims.
- **revision_check.py** — Check an edit-decision ledger (validate) and check that a revision changed only what was asked (compare old.json new.json --scope ... [--layer ...]).

## Turning frames into a finished video (and checking it)

- **virtual-clock.js** — Page-side clock: Date, performance.now, rAF, setTimeout/setInterval follow seek time; fixed epoch; Math.random and crypto.getRandomValues seeded per frame (Mulberry32).
- **readiness.js** — Readiness gate after renderAt(t): hf-seek event, waitUntil(promise), and named holds; a timeout names what is still pending.
- **cdp.mjs** — Dependency-free Chrome DevTools client: launch headless Chrome, preload scripts, screenshot.
- **render-frames.mjs** — Seek a renderAt(t) page to numbered PNG frames plus frames.json (sha256 per frame).
- **lint-determinism.py** — Preflight lint before frame capture. ERROR: Math.random/Date.now/performance.now/crypto, CSS transition/animation/@keyframes, imperative media control. WARN: timers/rAF, remote assets, video without muted. --strict blocks on WARN. A lint-ok comment waives a line.
- **encode.sh** — Numbered PNG frames to editor/browser-safe H.264 mp4, optional audio mux.
- **encode-alpha.sh** — Transparent overlay delivery from an RGBA PNG sequence: webm VP9 yuva420p (-auto-alt-ref 0, alpha_mode=1) or ProRes 4444 .mov.
- **check-video.py** — Delivery gate for a rendered mp4: codec, no B-frames, pix_fmt, even dims, bt709 tags, start 0, frame count, A/V start within 1 frame, first/middle/last frame not blank (YAVG floor), single-frame jumps vs local median (--cuts allows declared cuts).
- **duck-mix.py** — Music/bed ducked under voice with a baked PCM gain envelope, optional sfx, then two-pass loudnorm.
- **qa-sheets.sh** — Review sheets for a rendered clip: contact sheet (2 fps, 6 across, plus tail frame), 12-frame strip around the fastest move, 360 px phone sheet, seam sheets at cut-0.2 / cut / cut+0.2 s.
- **ssim-gate.py** — Frame-by-frame SSIM regression gate between a reference render and a new render (same size/fps).
- **sample-colors.py** — Read exact hex colours from a video or image frame (a point, a small box, or the top colours) instead of guessing.
- **provenance.py** — Write or check a <output>.provenance.json sidecar: recipe, seed, command, input and output sha256, tool versions, asset -> rights -> interval/scene/role, generator controls, AI-generated flag (refused without a visible label).

## Opt-in motion and sound helpers (not defaults)

- **ssim-cells.py** — Per-cell SSIM gate (4x4 grid, worst cell >= 0.75, plus mean 0.92 / p05 0.85): catches a local change the whole-frame gate averages away.
- **video-preextract.py** — ffmpeg pre-extracts a <video> element's frames so a page can show the exact frame for time t without playing the video during capture.
- **video-stills.js** — Page snippet: swaps <video data-stills> for an <img> showing the exact pre-extracted frame for t (holds first/last frame outside the clip).
- **envelope-sheet.py** — Thumbnails over an audio RMS envelope, with beat (yellow) and cut (red) markers on one time axis.
- **encode-segments.sh** — Closed-GOP segments (keyframe at each segment start, open-gop=0, -sc_threshold 0) joined with concat -c copy.
- **gif-encode.sh** — GIF via palettegen stats_mode=diff + paletteuse sierra2_4a (two-pass palette).
- **segment-resume.py** — Segmented render/encode runner: a .complete sentinel is written last (plan hash + bytes + frames); a rerun redoes only what is not provably complete.
- **worker-sizing.py** — Suggests how many parallel Chrome workers to run from RAM/cgroup as well as CPU (1536 MB each, cap 24).
- **shm-check.sh** — /dev/shm preflight: need >= 256 MB free (or a note if the path is absent).
- **ffmpeg-version.py** — Log the exact ffmpeg build and a short build-key hash; --pin / --pin-file exits 1 if the running version differs, so LUFS/SSIM numbers stay comparable.
- **adapter-seek.js** — One seek(t) for CSS animations/transitions, WAAPI, GSAP globalTimeline, Lottie, and registered seekers.
- **motion-blur.mjs** — Real motion blur: seeks over a centred shutter (default 16 samples, 180 deg) and averages the frames.
- **shutter.mjs** — Shutter-sample math for motion-blur.mjs: centred samples, default 180 deg, snap to 1/4096 frame.
- **_average.py** — Averages a list of PNG frames into one (used by motion-blur.mjs).
- **config-validate.py** — Validate render/encode config: width/height even 16..7680, fps 1..240 (including 30000/1001), crf 0..51 xor bitrate.
- **amix-gains.py** — amix with normalize=0 and explicit gains, float intermediates, so adding tracks does not change existing levels.
- **loudness-normalize.py** — Strict loudness pass: target +/-0.5 LU, +12 dB gain ceiling, true-peak -1.5.
- **tp-pad-trim.py** — Make audio exactly frames/fps (+/-1 ms) and under the true-peak ceiling, re-measured (optionally after AAC), up to 3 passes.
- **rdp-envelope.py** — Ramer-Douglas-Peucker simplification of a PCM envelope, eps 0.005, at most 32 segments (the smallest eps that fits is found by bisection).
- **silence-cutlist.py** — Build a keep-list from silencedetect (pad 0.15 s, drop speech shorter than 0.2 s, 6-decimal times). --apply joins the kept pieces with a 0.03 s afade in/out (capped at piece/4) at every cut.
- **render-gate.py** — shouldBlockRender modes (strict-errors default / --strict-all / --report-only) over lint-determinism.py, plus a runtime caption hard-kill check (with caption-state.js).
- **caption-state.js** — Page snippet used by render-gate.py for a runtime caption hard-kill check at segment end.
- **video-coverage.py** — Fails when pre-extracted video frames cover less than 0.95 of the clip's timeline slot.
- **layout-audit.py** — Runs a per-seek-time layout audit (clipped text, text-box overflow, canvas overflow, content overlap, plus an edge warning) using layout-audit.js. data-layout-* attributes opt out.
- **layout-audit.js** — Page probe used by layout-audit.py: reports clipped_text, text_box_overflow, canvas_overflow, content_overlap (and an edge warning) at the current seek time.
- **contrast-audit.py** — WCAG contrast against the real pixels behind each text (text hidden, probe grid, worst probe): 3:1 for large text (>= 24 px, or >= 19 px bold) and 4.5:1 otherwise.
- **text-elements.js** — Page probe used by contrast-audit.py: lists text elements and their boxes so contrast can be measured against the pixels behind them.
- **onion-sheet.py** — 9-sample onion-skin sheet (alpha 0.14 -> 1 over a median background) or a strip sheet, for reviewing motion between keyframes.
- **grade-probe.py** — 5 mid-segment signalstats samples; flags shadow risk when YLOW <= 16 and highlight risk when YHIGH >= 235.
- **cube-lut.py** — Build a procedural 33^3 .cube LUT (neutral / warm +0.18 / cool -0.16, luma kept) and apply it via lut3d.
- **openverse-sfx.py** — Openverse public audio search (no key): cc0/by only, <= 15 s, ranked near 4 s, CC BY listed below CC0, with a credit line for CC BY.
- **_media.py** — Shared ffmpeg/numpy IO helpers used by several opt-in audio and picture tools.
- **page-probe.mjs** — Seek a renderAt(t) page the same way render-frames.mjs does, then run a probe or take a screenshot.

## Brand and slide decks

- **brand-system** — Build a consistent brand system for any app, product or channel from one brief and one reference: brief, reference teardown, anchor brand kit, one-topic guideline slides, brand lock, consistency audit.
- **audit.py** — brand-system audit v2: compare an svg or html asset to a brand-kit.json (computed colors, area share of kit colors, fonts actually rendered, optional max_share / allow_foreign_area).
- **probe.mjs** — Headless-Chrome helper for audit.py: loads an svg or html file, prints JSON of computed colors (var/hsl/named resolved) and fonts actually rendered, and writes a screenshot.
- **deck-recipes** — Make a deck by going brief -> recipe -> spec.json -> deckbuild.py -> render -> deckcheck -> contact sheet.
- **deckbuild.py** — Build an editable .pptx from spec.json (title, footer, kit or brand-kit path, slides).
- **deckcheck.py** — Check a .pptx: words per slide, over-cap slides, missing speaker notes, topic-label headlines, TBD markers, layout rules (min size, alignment, filling visual).

## Reading carefully and staying on the ask

- **full-read-review** — Requires a complete read of the agreed scope before reviewing, judging, summarizing or acting on material, and before handing a read job to another bot.
- **scope-guard** — Restate the ask first, change only what was named, never guess at preferences, and never put words in the user's mouth.

## Bots, routines, and catching you up

- **cheap-routines** — Rules for cheap recurring work: coarsest useful cadence, no 15-minute schedules, quiet when nothing changed, recurring jobs on a fresh short-chat bot, short handoffs instead of forwarding transcripts, connector before browser and script before reasoning, ask by the price of undo, audit before changing anything.
- **routine-healthcheck** — Scan the fleet's scheduled and event routines for token waste (too frequent, noisy empty runs, dead or duplicate, recurring work on a long chat).
- **transcript-healthcheck** — Scan recent bot chats for user friction and propose new skills, bots or routines only when a pattern repeats.
- **design-grok-bot** — Design or create a new Grok Bot: few preference questions, tight persona (one job, anti-jobs, voice, wake), CreateAgent, then verify against the live profile.
- **ketchup** — Catches Jose up on this chat since his last message, in plain words and small visuals, with every waiting decision decidable from the reply.
- **bro** — Restates the last message in plain human language, no jargon.
- **in-your-own-words** — Restates what the bot thinks Jose's goals and problem are.

## Testing an idea before building it

- **grill-idea** — Find the reasons an extra-income or product idea fails before anything is built: hard questions, kill criteria, a go / no-go / test-first verdict.
- **market-check** — Check whether real people actually want an idea: demand signals, competitors, price band, gaps, all with links and dates.

## Specific jobs

- **control-app** — Drive Jose's Piano Coach web app (Next.js) headless on the box the way a user does: Library, Practice modes, on-screen keys and live piano sound, metronome, loop sections, MIDI chip, Learn PDF import and /api/omr.
- **verse-deep-dive** — A close study of a single Bible verse, a short 2-4 verse passage, or one word in a verse: original language, translation comparison (default RSV and ESV), manuscripts, history and geography.
- **selfie-face-lock** — Keep a person recognizable when making an image, character or scene from a selfie or photo: pass the photo as the first reference, describe real features, do not reshape the face or body unless asked, compare each result with the selfie.

## Coding practice (pstack, use now)

- **poteto-mode** — Front door: matches a task to a playbook, copies those steps into the todo list, and calls the other pstack skills as steps need them.
- **poteto-help** — Answers how to use pstack and hands back a prompt plus a public GitHub link, without starting the work.
- **create-verification-skill** — Interviews the repo, writes a project-local verify skill plus a feature map, then proves it by driving one real feature.
- **how** — Explains how a subsystem works by reading the code (explorers + an explainer), before anyone changes it.
- **why** — Explains why code is shaped that way by searching git/PRs and any available trackers, docs, chat, or observability in parallel.
- **architect** — Sketches types, signatures, and module shape (via arena) before filling in code.
- **interrogate** — Adversarial multi-model review; only findings proven by a real run are kept.
- **blast-radius** — Finds what a small change could break outside the diff, and proves the one safety fact by running real code.
- **tdd** — Writes a failing test first, then the fix, but only when Jose asks or a cheap local test target is obvious.
- **correct** — Finds repeated agent mistakes in a repo and makes them impossible (architecture, then types, then lint, then tests; docs last).
- **unslop** — Cuts AI writing tells (filler, hedging, em dashes, chatbot phrases) from prose.
- **technical-writing** — Layered standard (Diátaxis, Google developer style, STE, Global English) for docs, RFCs, READMEs, PRs, and commits.
- **typescript-best-practices** — TypeScript rules (discriminated unions, brands, no casual `as`, parse at boundaries).
- **principle-prove-it-works** — Before calling work done, check the real artifact, not "it compiles" or a self-report.
- **principle-fix-root-causes** — When debugging, fix the first place the system went wrong, not the symptom.
- **principle-encode-lessons-in-structure** — If you would write the same instruction a second time, encode it as a lint, check, or script instead.
- **principle-test-behavior-not-implementation** — Tests should fail when user-visible behavior breaks and still pass when only internals change.
- **principle-sequence-verifiable-units** — Break multi-step work into small units, verify each before the next, and stack commits so the sequence proves itself.
- **principle-explain-the-number** — Write the decision and noise floor before measuring; do not trust a number with no limiter, run count, or spread.
- **principle-foundational-thinking** — Get core types and data structures right, and lay scaffold (tests, types, CI) before features.
- **principle-model-the-domain** — Encode the domain in a structure (state machine, typed model, table) instead of scattered conditionals.
- **principle-type-system-discipline** — Make illegal states unrepresentable; brand primitives; parse external data at boundaries.
- **principle-boundary-discipline** — Put validation and errors at system edges; keep business logic in pure functions.
- **principle-laziness-protocol** — Prefer deletion and the smallest change that solves the problem.
- **principle-subtract-before-you-add** — Remove dead weight first, then build on the simpler base.
- **principle-minimize-reader-load** — Cut layers and hidden state so a new reader can trace a value quickly.
- **principle-experience-first** — Choose user delight over implementation convenience; ship fewer polished features.
- **principle-build-the-lever** — For non-trivial work, build a rerunnable script or tool instead of doing it by hand.
- **principle-attack-the-premise** — When two fixes that share one premise fail the same gate, write the premise down and test it before a third fix.
- **principle-make-operations-idempotent** — Design commands and loops so a crash or retry still converges to the same end state.
- **principle-separate-before-serializing-shared-state** — If concurrent actors might write the same file or object, give them separate outputs first; lock only when one writer is a real invariant.
- **principle-guard-the-context-window** — When context is filling, send bulk work to subagents and keep summaries in the main thread.
- **create-formal-verification-skill** — Picks a high-cost, hard-to-test property, verifies it with a model checker or similar, and leaves a project-local formal-verify skill.
- **maintain-formal-verification-skill** — Brings a formal check back in line after code drift, and says whether a failure is model drift or a real bug.
- **statechart** — Runs a TLA+ model and draws a Mermaid statechart, with the shortest path to each broken rule.
- **make-bot-ui** — Builds a page whose buttons wake a Grok Bot over a webhook, with a secret-request for the sender key and optional Tailscale.

**125 entries** in 12 groups.
