# VoltAgent/awesome-design-md (repo note)

Clone read: /workspace/references/ui/awesome-design-md (shallow, 173 files). Paths relative to the repo root.

## a) one line + license
A collection of 84 brand "DESIGN.md" files (one markdown design-system write-up per website) that you drop into a project so a coding agent builds UI in that style. README:30 "Copy a DESIGN.md into your project, tell your AI agent “build me a page that looks like this,” and generate high-quality UI".
- License: MIT. LICENSE:1 "MIT License", LICENSE:3 "Copyright (c) 2026 VoltAgent"; GitHub API `spdx_id: MIT`.
- What MIT allows (LICENSE:5-10): "use, copy, modify, merge, publish, distribute, sublicense, and/or sell", keeping the notice (LICENSE:12-13), "AS IS" (LICENSE:15).
- Limits beyond MIT: README:248 "The extracted design tokens represent publicly visible CSS values. We do not claim ownership of any site's visual identity." MIT covers the documents, not the brands' fonts or trade dress, e.g. stripe/DESIGN.md:299 "**Sohne** (proprietary, licensed from Klim Type Foundry)".

## b) how it's built (real values)
- Format: README:37 "DESIGN.md … is a new concept introduced by Google Stitch"; README:39 "It's just a markdown file. No Figma exports, no JSON schemas, no special tooling."
- 9 sections (README:205-217): Visual Theme & Atmosphere, Color Palette & Roles, Typography Rules, Component Stylings, Layout Principles, Depth & Elevation, Do's and Don'ts, Responsive Behavior, Agent Prompt Guide.
- Two generations of file exist:
  - Newer, with YAML token front-matter: design-md/stripe/DESIGN.md:1-3 `version: alpha`, `name: Stripi-Inspired-design-analysis` (brand name deliberately altered to "Stripi"). Tokens reference each other: stripe:154-156 `button-primary-pill: backgroundColor: "{colors.primary}"`. Lint step, stripe:483: "Run `npx @google/design.md lint DESIGN.md` after edits." (not run).
  - Older, prose only, no front-matter: design-md/kraken/DESIGN.md, design-md/runwayml/DESIGN.md.
- Real token values from the 3 samples:
  - Stripe: primary `#533afd`, ink `#0d253d` (stripe:268, :286); display-xxl "56px | 300 | 1.03 | -1.4px" (stripe:307); body-tabular "14px | 300 | 1.4 | -0.42px | Money / numeric tables (uses `tnum`)" (stripe:316); shadows `rgba(0,55,112,0.08) 0 1px 3px` and `rgba(0,55,112,0.08) 0 8px 24px, rgba(0,55,112,0.04) 0 2px 6px` (stripe:353-354); spacing 2/4/8/12/16/24/32/64px (stripe:336); breakpoints ≥1440 / 1024–1440 / 768–1023 / <768 (stripe:459-464).
  - Kraken: button `#7132f5`, padding 13px 16px, radius 12px (kraken:60-63); shadow `rgba(0,0,0,0.03) 0px 4px 24px` (kraken:12); display "Kraken-Brand | 48px | 700 | 1.17 | -1px" (kraken:44); breakpoints 375…1536px (kraken:113).
  - Runway: abcNormal display "48px (3rem) | 400 | 1.00 (tight) | -1.2px" (runwayml:60); border `1px solid #27272a` (runwayml:88); base 8px, scale 4…78px (runwayml:132-133); max width 1600px (runwayml:138); "Runway uses **zero shadows**" (runwayml:164).
- Motion values are rare. A grep for cubic-bezier / transition / ease- / Nms matched 34 of 84 DESIGN.md files, and only 2 contain `cubic-bezier`: tesla and starbucks (re-grepped this pass). Both files were read in full this pass. Neither has a dedicated motion section; the motion values are scattered through Components, Do's and Don'ts, and Known Gaps. The 3 samples read earlier (stripe, kraken, runwayml) have no motion values.
  - Tesla (design-md/tesla/DESIGN.md, 286 lines):
    - Timing rule, tesla:18: "0.33s cubic-bezier transitions as the universal timing for all interactive state changes". Restated at tesla:215 as "Keep all transitions at 0.33s — consistency in motion is as important as consistency in color".
    - Primary CTA (tesla:90-92): "3px solid transparent (reserves space for focus/active border animation)", shadow "`rgba(0,0,0,0) 0px 0px 0px 2px inset` (invisible at rest, animates to visible on focus)", transition "`border-color 0.33s, background-color 0.33s, color 0.33s, box-shadow 0.25s`".
    - Nav button (tesla:103): "`color 0.33s, background-color 0.33s`". Text link (tesla:109-110): "Hover: underline decoration with box-shadow transition" with "`box-shadow 0.33s cubic-bezier(0.5, 0, 0, 0.75), color 0.33s`".
    - Nav (tesla:141-143): transparent over the hero to white "on scroll via class toggle `tds-site-header--white-background`", and "`sticky-without-slide` class — stays at top without slide-in animation".
    - Carousel "Auto-advancing with dot indicators (3 dots)" (tesla:151).
    - The rule against movement (tesla:229): "Don't … Add hover animations with scale/translate transforms — Tesla's interactions are color-only (background and border transitions)".
    - Self-contradictions: the "universal" 0.33s (tesla:18, :215) vs `box-shadow 0.25s` on the CTA (tesla:92), and the "cubic-bezier transitions" claim at tesla:18 vs only one curve in the whole file (tesla:110). The rest have no curve, so they use the browser default `ease`.
  - Starbucks (design-md/starbucks/DESIGN.md, 580 lines):
    - Press signature (starbucks:141-142): "Active state: `transform: scale(0.95)` via `--buttonActiveScale`" and "Transition: `all 0.2s ease`". It is repeated as a rule at starbucks:467 and :482 ("Don't skip the `scale(0.95)` active feedback on buttons — it's a signature micro-interaction").
    - Frap floating button (starbucks:190): "Active state: ambient shadow fades to `0 8px 12px rgba(0,0,0,0)`".
    - Floating label (starbucks:243-246): "`1.9rem` default, animates to `1.4rem` when active", "Active label translate: up to `-12px` with `-50%` Y translation".
    - Checked input (starbucks:250): "`0.3s option-label-marker-expansion cubic-bezier(0.32, 2.32, 0.61, 0.27)`", described at :254 as "a slightly \"springy\" 2.32 overshoot curve". My reading, not tested: with y2 = 0.27 the curve also dips back after the overshoot, so it is less "slight" than the label says.
    - Image load (starbucks:279): "`opacity 0.3s ease-in` transition on image load (`--imageFadeTransition`)".
    - Expander (starbucks:292-293): "Duration: `300ms` (`--expanderDuration`)", "Timing curve: `cubic-bezier(0.25, 0.46, 0.45, 0.94)` — a measured ease-out".
    - The file admits its own gap at starbucks:577: "Specific per-component animation timings beyond the few documented (`--duration: 0.4s`, `--iconTransition: all ease-out 0.2s`, `--expanderDuration: 300ms`) are not captured for every interactive surface".
  - The public previews drop the curves (getdesign.md, read 2026-11-03 10:04 PM ET).
    - The tesla preview.html has 10 `transition` rules and 0 `cubic-bezier`. Its text link is `transition: box-shadow 0.33s, color 0.33s`, without the tesla:110 curve.
    - The starbucks preview.html has `transition: transform 0.2s ease` on `.btn` and `.frap-button`, plus `.btn:active { transform: scale(0.95); }`. It has 0 `cubic-bezier`, so neither the expander curve nor the 2.32 overshoot is shown.
    - Neither preview has a `prefers-reduced-motion` rule, and neither DESIGN.md mentions reduced motion (grep).
- Quality problems found:
  - CONTRIBUTING:18 "Open a PR with before/after rationale" vs CONTRIBUTING:21 "We cannot accept DESIGN.md pull requests".
  - README:223-225 promises `preview.html` and `preview-dark.html` per site. The clone has 0 preview*.html files (`find`); they are served from getdesign.md instead, e.g. https://getdesign.md/design-md/tesla/preview.html (HTTP 200, public, this pass).
  - Badge says 84 (README:20) and there are 84 folders, but the README list has 83 entries; design-md/slack/ exists with no README and no list entry.
  - Every per-site README is a redirect stub, e.g. design-md/kraken/README.md:3 "Design system details have been moved to: https://getdesign.md/kraken/design-md".
  - Kraken contradicts itself: kraken:109 "Don't use pill buttons — 12px is the max radius for buttons" while kraken:95 lists `9999px` in the radius scale.
  - Runway buttons are guessed: runwayml:81 "likely transparent or dark", runwayml:83 "no heavy fills or borders detected", while README:98 calls them "pure black pill CTAs".

## c) read vs NOT SEEN
- Read in full:
  - README.md (248 lines), CONTRIBUTING.md (25), LICENSE (21)
  - design-md/kraken/DESIGN.md (125), design-md/runwayml/DESIGN.md (244), design-md/stripe/DESIGN.md (487), design-md/tesla/DESIGN.md (286), design-md/starbucks/DESIGN.md (580)
  - per-site README stubs for kraken, tesla, starbucks
  - `git log -1`, GitHub API repo JSON, file tree
- Grep only: all 84 DESIGN.md files for motion keywords (cubic-bezier is in tesla and starbucks only).
- getdesign.md, read this pass as public pages only (curl, HTML text, no sign-in, no download button, no `npx` run), 2026-11-03 10:04 PM ET:
  - https://getdesign.md: title "getdesign.md — DESIGN.md collection for AI coding agents"; the page says "Browse the catalog 550+ DESIGN.md analyses". There is also a paid upsell ("Video Templates — $ 29") and a "Sign in" link, neither opened.
  - https://getdesign.md/tesla/design-md and /starbucks/design-md: description and use line. Tesla: "Usage npx getdesign@latest add tesla". Disclaimer: "Independent analysis of publicly observable patterns … Not affiliated with or endorsed by Tesla". Each embeds a live preview iframe, `<iframe src="/design-md/tesla/preview.html" … sandbox="allow-same-origin">`.
  - https://getdesign.md/design-md/{tesla,starbucks}/{preview,preview-dark}.html: read for transition / cubic-bezier / animation / keyframes / reduced-motion rules (results in b). These are HTML/CSS text reads; the pages were not rendered to pixels.
- Scope: 5 of 84 DESIGN.md files were read in full (stripe, kraken, runwayml, plus tesla and starbucks because they're the only two with curves). Athena scoped this to 3-4 samples, so the other 79 DESIGN.md files and their 81 README stubs were left unread on purpose. The Stitch spec at stitch.withgoogle.com is also out of this scope. These are scope choices, not blocks.
- NOT SEEN: nothing within scope. Note on the 550+ vs 84 gap: the site catalog says "550+" while the repo has 84 folders, so most site entries are not in this repo (my reading of the two numbers; not counted on the site).

## d) where the good stuff lives
- design-md/stripe/DESIGN.md: the best model of the newer format (YAML tokens + `{token}` references + agent rules at stripe:481-484).
- Section 7 "Do's and Don'ts" in each file, e.g. stripe:448 "Don't bump display weight above 300 — at 400 the brand's editorial air collapses."
- Section 9 "Agent Prompt Guide" in each file: ready-made prompts.
- README:205-217: the 9-section outline to reuse as a template.

## e) how to see it, steal list, date/stars
- How to see it: nothing renders in the repo itself. Each site's page is at https://getdesign.md/<site>/design-md, with a public light and dark preview at https://getdesign.md/design-md/<site>/preview.html and preview-dark.html. For example, https://getdesign.md/design-md/starbucks/preview.html shows the pill buttons with `.btn:active { transform: scale(0.95); }` live. Motion check: open the preview and press a button. Curves are only in the DESIGN.md text (tesla:110, starbucks:250, :293), not in the previews.
- Steal:
  1. YAML token front-matter with `{colors.primary}` references (stripe:1-244), so one file is both readable and parseable.
  2. Tabular figures for numbers: stripe:326 "Any cell rendering currency, transaction amounts, or numeric counts uses `font-feature-settings: \"tnum\"`".
  3. The 9-section outline (README:205-217) plus a Do/Don't list, as the template for our own DESIGN.md.
  4. Give motion its own tokens, the way Starbucks names `--expanderDuration: 300ms` and `--buttonActiveScale` (starbucks:292, :141). Then the press (`scale(0.95)`, `all 0.2s ease`) and the reveal (`cubic-bezier(0.25, 0.46, 0.45, 0.94)`) are reusable. Add the reduced-motion rule that neither file has.
- Don't copy: any brand's identity wholesale, i.e. proprietary fonts (Sohne stripe:299, abcNormal runwayml:52-54, Kraken-Brand kraken:44) or exact palettes; README:248 says they don't own it either. Also don't treat hedged values like runwayml:81 "likely transparent or dark" as facts. Don't copy "universal" motion claims as specs either: tesla:18 says 0.33s cubic-bezier everywhere, but tesla:92 has 0.25s and only tesla:110 has a curve. And don't treat a preview.html as the motion spec, since it drops the curves.
- Last commit: `fcc7028` "docs: point starter kit banner to getdesign.md/website-starter-kit (#478)", `2026-10-28T18:45:37+03:00` = 2026-10-28 11:45 AM ET (EDT).
- Stars: 125474, forks 13903, pushed_at 2026-10-28T15:45:40Z, from api.github.com/repos/VoltAgent/awesome-design-md, fetched 2026-11-03 9:54 PM ET. README:69 "Ranked #150 globally on GitHub" (unverified).

library status: full
scope: 5 of 84 DESIGN.md read in full (stripe, kraken, runwayml, tesla, starbucks) per Athena's 3-4 sample scope plus the only 2 files with motion curves; the other 79 are out of scope, not blocked

read by Pixel, spot-checked by Athena 2026-11-03
