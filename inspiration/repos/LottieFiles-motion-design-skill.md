# LottieFiles/motion-design-skill (repo note)

Clone read: /workspace/references/motion/motion-design-skill (shallow, 20 files). All paths below are relative to `skills/motion-design/` unless they start with README or LICENSE.

## a) one line + license
An agent skill (markdown only, no code) that teaches timing, easing, choreography and Disney principles for UI motion. README:12 "Universal motion design principles for AI agents. Philosophy-first, implementation-agnostic." README:14 says it works with "CSS, Framer Motion, GSAP, Lottie, Spring, etc."
- License: MIT. LICENSE:1 "MIT License", LICENSE:3 "Copyright (c) 2025 LottieFiles"; SKILL.md:9 `license: MIT`; GitHub API `spdx_id: MIT`.
- What MIT allows: use, copy, modify, merge, publish, distribute, sublicense and sell, if the copyright and permission notice is kept (standard MIT text, LICENSE, 21 lines).

## b) how it's built (real values)
- Structure (README:65-87): `SKILL.md` (315 lines, frontmatter `name: motion-design`, `version: "1.0.0"`, SKILL.md:1-13) plus 8 `director/` files, 4 `patterns/`, 4 `reference/`. Install line (README:19, not run): `npx skills add LottieFiles/motion-design-skill`.
- The method: 8-step checklist (SKILL.md:38-47), Three Pillars "Emotional Intent / Visual Narrative / Motion Craft" (SKILL.md:55-59), then pick one personality archetype (SKILL.md:72).
- Archetypes (SKILL.md:74-79): Playful "150-300ms | ease-out-back | 10-20%"; Premium "350-600ms | cubic-bezier(0.4,0,0.2,1) | 0%"; Corporate "200-400ms | cubic-bezier(0.2,0,0,1) | 0-3%"; Energetic "100-250ms | ease-out-expo | 15-30%". Default: "Corporate for UI, Playful for illustrations" (SKILL.md:81).
- Easing curves (reference/timing-easing-tables.md:51-60): MD3 Standard (0.2, 0, 0, 1); MD3 Emphasized (0.05, 0.7, 0.1, 1); MD3 Accelerate (0.3, 0, 1, 1); MD3 Decelerate (0, 0, 0, 1); Apple HIG (0.25, 0.1, 0.25, 1); "Apple Spring | stiffness:300 damping:20"; Gentle float (0.4, 0, 0.2, 1); Bounce settle (0.175, 0.885, 0.32, 1.275); Elastic snap (0.68, -0.55, 0.265, 1.55).
- Springs (timing-easing-tables.md:77-81): very stiff 400+/25-30, standard 250-350/18-24, bouncy 150-250/10-15, very bouncy 100-200/5-10, gentle 100-150/20-25 (stiffness/damping).
- Duration palette (timing-easing-tables.md:38-41): Playful 150/250/400ms, Premium 350/500/800, Corporate 200/300/450, Energetic 100/180/300 (quick/standard/slow).
- Internal inconsistencies found (worth knowing before trusting it):
  - Stagger: "Dramatic | 100-200ms | <600ms" (SKILL.md:224, timing-easing-tables.md:91) vs "Total stagger MUST stay <500ms" (timing-easing-tables.md:96, SKILL.md:227).
  - "Snappy UI | (0.2, 0, 0, 1)" (SKILL.md:153) is the same curve as "Material Design 3 | (0.2, 0, 0, 1)" (SKILL.md:149).
  - Modal duration: "300-400ms" (SKILL.md:119) vs Heavy "300-500ms" (SKILL.md:255) vs "Heavy (modals, pages) | 400-800ms" (director/disney-principles.md:63).
  - Playful press: "Scale to 0.97 (50ms" (SKILL.md:175) vs "scale 0.95 (60ms" (patterns/state-feedback.md:6).

### Every principle with its numbers (one table)
"not stated" = the file gives no number for that column.

| principle | duration | easing | file:line |
|---|---|---|---|
| Squash and stretch | impact 30-65ms, recovery 65-130ms; squash ~[1.2, 0.8] | not stated | director/disney-principles.md:3-8 |
| Anticipation | 100-200ms, 10-20% of main action | not stated | director/disney-principles.md:10-15 |
| Staging | hero 100-200ms after supporting; dim others to 40-60% | not stated | director/disney-principles.md:17-21 |
| Straight ahead vs pose to pose | not stated | not stated | director/disney-principles.md:23-28 |
| Follow through / overlapping action | child 50-150ms behind; stop offsets 100-200ms | spring for trailing parts | director/disney-principles.md:30-34 |
| Slow in and slow out | not stated | entrance ease-out, exit ease-in, on-screen ease-in-out, loop sine; linear only rotation/progress/timers | director/disney-principles.md:36-45 |
| Arcs | not stated; 10-20px midpoint offset (5px corporate, 20px+ playful) | not stated | director/disney-principles.md:47-51 |
| Secondary action | 50-100ms after primary; amplitude 30-50% | "Different easing than primary" | director/disney-principles.md:53-57 |
| Timing (weight/mood) | heavy 400-800ms, light 100-250, sad 600+, happy 200-400, urgent 100-200 | not stated | director/disney-principles.md:59-69 |
| Exaggeration | not stated; overshoot 10-30%, rotation ±5-15° | not stated | director/disney-principles.md:71-80 |
| Solid drawing | not stated | not stated | director/disney-principles.md:82-86 |
| Appeal | not stated | not stated | director/disney-principles.md:88-92 |
| Three pillars / setup-action-resolution | setup 20-30%, action 30-40%, resolution 30-40% | "Easing curves match emotional intent" | director/core-philosophy.md:17-28 |
| Three motion layers | secondary offset 50-100ms; amplitude 100/30-50/10-20% | secondary uses different easing | director/core-philosophy.md:34-44 |
| Attention budget | max 2-3 elements moving at once | not stated | director/core-philosophy.md:49-53 |
| 1/3 rule (distance + elements) | not stated | not stated | SKILL.md:214-216 |
| Directional easing | not stated | entrance ease-out, exit ease-in, on-screen ease-in-out, loop sine | SKILL.md:139-143 |
| Enter > exit | entrances 30-50% longer; exit = 65-75% of entrance | not stated | SKILL.md:125; reference/timing-easing-tables.md:21 |
| Distance scales duration | 50px 0.8x, 100px 1.0x, 200px 1.3x, 300px 1.5x, 400px 1.6x, full screen 1.8-2.0x | not stated | reference/timing-easing-tables.md:18 |
| Duration by element | tooltip 80-120, button 120-180, icon 150-250, card 200-350, modal 300-400, page 400-600, reveal 600-1200, ambient 2000-20000ms | not stated | reference/timing-easing-tables.md:5-14 |
| Interactive feedback | hover <100, press <150, settle 200-300, shake 300-400, long press 500-800, drag start <50ms | not stated | reference/timing-easing-tables.md:25-32 |
| Stagger budgets | micro 20-40ms (<200), standard 50-100 (<400), dramatic 100-200 (<600), wave 30-60 (<500); total <500ms | same easing family, vary start only | reference/timing-easing-tables.md:87-96; director/choreography.md:47-48 |
| Material easing | rigid 1.2x, elastic 0.8x, fluid 1.5x, paper 1.0x, gas 2.0x, glass 0.9x | overshoot 0% / 15-25% / 5% / 3-5% / 0% / 0% | reference/timing-easing-tables.md:64-71 |
| Overshoot budget | not stated | success 5-10%, error 0%, feedback 2-5%, celebration 15-25%, premium 0% | reference/timing-easing-tables.md:100-106 |
| Four-act narrative | anticipation 10-20%, action 30-50%, reaction 10-20% (shadows 50-100ms after), resolution 20-30% + 100-200ms breathing; tension hold ~50ms | spring/back for overshoot settle; opacity ease-out | director/narrative-structure.md:5-28 |
| Breathing room / shared triggers | 100-200ms stillness after resolution; shared trigger starts within 50ms | same easing family | director/choreography.md:29, :54-56 |
| Counter-motion | speed ratio 10-30% of hero | not stated | director/choreography.md:14-19 |
| Weight classification | heavy 300-500, medium 200-350, light 80-200ms | heavy "Gentle, high damping", medium "Moderate", light "Responsive" | SKILL.md:253-257 |
| Emotion map | joy 200-400, calm 500-1000, urgency 100-200, sadness 600-1200, surprise 150-300, elegance 400-700, playful 200-350, confidence 200-400, curiosity 300-500, tenderness 600-1000ms | ease-out-back / sine ease-in-out / ease-out / cubic ease-in-out / ease-out-expo / (0.4, 0, 0.2, 1) / ease-out-back / ease-out / varied / soft ease-in-out | director/emotion-mapping.md:7-16 |
| Platform scaling | desktop 1.0x, tablet 0.9x, mobile 0.8x, watch 0.6x, TV 1.3x | mobile "Snappy only" | director/context-adaptation.md:5-11 |
| Reduced motion | "reduce duration 50%+" | "remove spring easing" | director/context-adaptation.md:29 |
| Performance | 60fps = 16.67ms/frame, logic <10ms; 30fps ok for ambient | not stated | director/context-adaptation.md:49-52 |
| Hover in/out | enter <100ms, exit 150-200ms | not stated | patterns/state-feedback.md:27 |
| Entrance-exit continuity | 100-150ms overlap | same easing family | patterns/entrance-exit.md:61-62 |
| Ambient breathing / floating | breathing 2000-4000ms, scale 0.98-1.02; float 3000-5000ms, ±5-15px | sine ease-in-out | patterns/ambient-continuous.md:7, :21 |
| Spinner | 1000-2000ms/rev (state-feedback says 1000-1500) | linear | patterns/ambient-continuous.md:49; patterns/state-feedback.md:72 |

## c) read vs NOT SEEN
- Read in full (every line): README.md (91), LICENSE (21), SKILL.md (315), director/core-philosophy.md, decision-framework.md, disney-principles.md, motion-personality.md, emotion-mapping.md, choreography.md, narrative-structure.md, context-adaptation.md, patterns/entrance-exit.md, state-feedback.md, ambient-continuous.md, multi-element.md, reference/timing-easing-tables.md, property-selection.md, quality-checklist.md, troubleshooting.md (1,740 lines total, `wc -l`). Also `git log -1`, GitHub API repo JSON.
- NOT SEEN: README:3 header image (lottie.host SVG, not opened); https://skills.sh (README:22, not opened); the `npx skills add` install (not run: no installs allowed). .gitignore not opened. No other files exist in the repo.

## d) where the good stuff lives
- reference/timing-easing-tables.md: all the numbers in 106 lines (curves, springs, palettes, stagger, overshoot).
- patterns/state-feedback.md + patterns/multi-element.md: ready recipes, e.g. modal timeline "0ms: backdrop dims (200ms) → 50ms: modal scales 95%→100% (300ms) → 200ms: title → 280ms: body → 350ms: buttons" (multi-element.md:35).
- reference/quality-checklist.md:44-67: severity tiers (CRITICAL / HIGH / MEDIUM) usable as a review rubric.
- director/context-adaptation.md:20-29: reduced-motion swaps.

## e) how to see it, steal list, date/stars
- How to see it: it's text only, nothing to render. Read on GitHub (https://github.com/LottieFiles/motion-design-skill) or the clone. No demo, no GPU needs.
- Steal:
  1. The 3-duration palette per personality (timing-easing-tables.md:38-41), e.g. Corporate 200/300/450ms with (0.2, 0, 0, 1), as default motion tokens.
  2. Hover enter <100ms, exit 150-200ms (state-feedback.md:27).
  3. The reduced-motion table (context-adaptation.md:20-29): "Slide entrance | Opacity fade only".
- Don't copy: "Always three motion layers — primary + secondary + ambient" as a CRITICAL rule (SKILL.md:267) for small app UI (also core-philosophy.md:44 "Primary-only animation feels flat; always add secondary + ambient"); it conflicts with its own "Use the minimum properties needed" (SKILL.md:105) and the reduced-motion guidance. Also don't trust the stagger budgets without picking one (600 vs 500ms, see b).
- Last commit checked in bm-28: `2e1f3c05` (full: 2e1f3c052dd70c60b598413e2fc5d7704d9e9896), 2026-11-17 UTC. Taste content is unchanged from f9a8a04. The only additions are a "Creator MCP" section in SKILL.md and the README, plus a new file, reference/export-and-render.md.
- Creator MCP is hosted at https://creator.mcp.lottiefiles.com/mcp and needs a LottieFiles sign-in. Not used.
- Stars at the earlier note: 2759, forks 196, pushed_at 2026-05-18T11:30:13Z, from api.github.com/repos/LottieFiles/motion-design-skill, fetched 2026-11-03 9:54 PM ET. Star count was not re-fetched in bm-28.

library status: full, notes refreshed 2026-11-18 for commit 2e1f3c05

read by Pixel, spot-checked by Athena 2026-11-03, commit refresh drafted by Athena 2026-11-18
