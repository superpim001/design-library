# Reusable Design & Motion Ideas — Bookmark #68 (@isagi1000x / Skillry + @dyfwsammy)

General and reusable across ANY project Jose builds: 3D models (a keyboard, a game controller, a product, a cathedral or building), sketches, explainers, tutorials, app UIs, launch films, or short clips — never limited to one app.

## Idea 1 — Side-by-Side Reference vs Remake Compare Card (with Prompt Underneath)
- **Source:** Skillry video (`0:03`–`0:12`, `@twoclipping` Original vs Remake).
- **What it is:** Show the target reference (or previous draft) on the left and the current build on the right in matched rounded frames, each with a dark bottom bar (label, creator/build tag, duration), a single `Play both` / `Sync` control at top, and the exact prompt/spec card directly underneath.
- **When to use it:** Any options round, look-match check, or before/after polish pass — comparing a reference sketch vs a 3D mechanical keyboard render, a cathedral drafting elevation vs a Three.js cutaway, or an original UI animation vs a code remake.
- **Mobile rule:** Stack vertically or provide a clean Original / Remake toggle on 390px phone widths so neither stage shrinks into illegibility.

## Idea 2 — 5-Block Code-Motion Brief (`<inputs>` / `<direction>` / `<structure>` / `<build>` / `<gotchas>`)
- **Source:** `@twoclipping` prompt visible in the Skillry video (`0:12.4`–`0:13.1`).
- **What it is:** Structure any code-rendered motion spec into five tight blocks:
  1. `<inputs>`: exact states/scenes, palette (e.g., B&W + one accent), and audio/BPM.
  2. `<direction>`: visual grammar + an explicit **Banned:** list (no bouncy easing, particle bursts, glows, gradients on chrome, mismatched strokes, dead time).
  3. `<structure>`: beat-by-beat state chain (`A -> B -> C -> back to A` for seamless loops).
  4. `<build>`: pure-time `seek(t)` math (closed-form step-response springs summed per target change; separate leading-edge/trailing-edge springs for elastic stretch; 4 subframes blended via ffmpeg `tmix` for 60fps motion blur; 1-frame-per-beat pre-check before full render).
  5. `<gotchas>`: concrete failure preventers (no `will-change` on camera-scaled text, separate enter/exit timing inside morphing containers, exact first/last frame match including pointer position and velocity).
- **When to use it:** Any pure-code animation, interactive 3D showcase (keyboard switch actuation, controller trigger pull, cathedral vault reveal), explainer, or looping motion graphic.

## Idea 3 — Motion Studio Discipline: `MOTION.md` + Cheap Linter + Model Review + Motion Decision Records
- **Source:** Quoted article by `@dyfwsammy` ("Design Engineering: Build a Motion Studio Around Opus 5.5", https://x.com/i/article/2117626780584431616).
- **What it is:** A 4-part system that keeps motion consistent across a whole project or studio:
  1. **Single `MOTION.md` + CSS/TS tokens** (durations, named easings, named springs, and `prefers-reduced-motion: reduce` overrides) loaded at session start.
  2. **Tunable debug panel** exposing stiffness, damping, and gesture thresholds so Jose can test feel on a real phone/device instead of guessing in text.
  3. **Cheap regex CI linter** flagging raw `cubic-bezier(`, raw `ms` durations, and `transition: all` before any model review.
  4. **Motion Decision Records (MDRs):** short 4-line log per component/scene:
     - `Decision:` exact curve/spring/timing
     - `Why:` physical or visual reason
     - `Rejected:` what was tried and dropped, and why
     - `Reduced motion:` exact fallback behavior
- **When to use it:** Any multi-screen app, interactive 3D web viewer, hardware configurator, or series of motion pieces where settled feel decisions shouldn't drift or get re-debated.

## Look — Warm Paper Gallery + Acid-Yellow Active Pill (and Editorial Indigo/Orange Cover)
- **Gallery look (Skillry):** `#F0EEE4` warm paper bg, `#ECECE8` stage cards, `#181410` black pills, `#F0FE66` single acid-yellow active filter pill, clean geometric sans + mono prompt well (`#EEEAE2`). Great for neutral review boards where colorful 3D models, sketches, and films need to stand out without clashing.
- **Editorial cover look (`@dyfwsammy`):** `#F8F8F4` cream speckled card, `#242062` deep indigo serif + `#E45A2A` orange italic + floating rounded squircle tool icons (`#544CC2` purple, `#E45A2A` orange, `#242062` navy). Great for studio docs, guides, and title cards.

## What to Skip
- Do **not** buy Skillry Pro ($124.50 lifetime / $39.50 yr / $9.95 mo) or run `npx skills add yihui-dev/skillry-skills`.
- Do **not** treat raw scraped prompts in `awesome-opus5-5-videos` as turnkey recipes — as reply `@haolv511482` noted, some prompts assume external reference MP4s, audio files, or generation APIs, and some entries only link the original X post.
