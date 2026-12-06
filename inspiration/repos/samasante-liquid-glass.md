# samasante/liquid-glass (repo note)

Clone read: /workspace/references/ui/liquid-glass (shallow). Site note with the full Glass.tsx read: ../nikosolenne-bookmark1/glass.samasante.com.md. Anything marked "(site note)" comes from that note and was not re-checked here. Everything else was read in this clone (src/, examples/, site/ read line by line with leading whitespace and blank lines stripped. The first pass cut lines at 110-200 chars, so every line over 110 chars in those files was then printed and read uncut: 22 lines across 10 files, mostly SVG paths, rule comments and shadow strings).

## a) one line + license
Headless React `<Glass>` lens that refracts the live DOM through an SVG displacement filter, with a WebGL path for video/canvas. README:3-6: "A headless React lens that refracts the live DOM … with zero runtime dependencies. React is the only peer."
- License: MIT. LICENSE:1 "MIT License", LICENSE:3 "Copyright (c) 2026 Sam Asante"; package.json `"license": "MIT"`; GitHub API `spdx_id: MIT`.
- What MIT allows (LICENSE:7-10): "use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies". The one condition (LICENSE:12-13) is to keep the copyright and permission notice. No warranty (LICENSE:15).

## b) how it's built (real values)
- Package: `@samasante/liquid-glass` 0.1.1, ESM only (`"type": "module"`, exports `./dist/index.js`), built with tsup (package.json `"build": "tsup"`). Peers `"react": ">=18"`, `"react-dom": ">=18"`; no `dependencies` block. Only `dist`, README, LICENSE are published (`"files"`).
- Build (tsup.config.ts:14-21): `entry: ["src/index.ts"]`, `format: ["esm"]`, `dts: true`, `sourcemap: true`, `treeshake: true`, `splitting: false`, `external: ["react", "react-dom", "react/jsx-runtime"]`. tsup.config.ts:9-11: "ships NO CSS (any required styles are inlined on the elements) … Zero runtime dependencies."
- tsconfig.json:3-15: `"target": "ES2020"`, `"moduleResolution": "bundler"`, `"jsx": "react-jsx"`, `"strict": true`, `"noUnusedLocals": true`, `"isolatedModules": true`; `"include": ["src"]` (tsconfig.json:19).
- Lockfiles, skimmed for dependency names and versions only (the `importers:` block, not the full resolution tree): root pnpm-lock.yaml (974 lines, `lockfileVersion: '9.0'`): react 19.2.7, react-dom 19.2.7, tsup 8.5.1, typescript 5.9.3, prettier 3.8.4, @types/react 19.2.17. site/pnpm-lock.yaml (823 lines): vite 8.0.16, tailwindcss 4.3.1, @tailwindcss/vite 4.3.1, @vitejs/plugin-react 6.0.2, react 19.2.7.
- CI (.github/workflows/ci.yml): node 20, `pnpm install --frozen-lockfile`, `pnpm typecheck`, `pnpm build`, then the same for `site/`. No test step. The PR template asks for a manual check in Chromium, WebKit/Safari and Firefox, and that "the lens holds ~60fps on drag" (.github/pull_request_template.md). That is a checkbox, not a benchmark.
- Technique, README:89-94: "A rounded-rect **signed-distance field** is rasterized to a displacement map (red and green encode X/Y displacement, blue a specular mask) … `feDisplacementMap` … with a 3-pass RGB split for chromatic aberration."
- Displacement map (src/displacement.ts, read in full): pixel encoding at :7-9 "R — X displacement (0.5 = neutral) / G — Y displacement (0.5 = neutral) / B — specular/glow mask (128 = none, 255 = full)". Only one quadrant is computed and the other three are mirrored (:283-288). The dome is a spherical cap, `R = (a² + h²) / 2h` (:178-182). The edge feather uses `erf(x) ≈ tanh(√π · x)` (:149-152). The rim "meniscus" bump is `6.75 * s * s * (1 - s)`, which peaks inside the contour (:488-499). The sheen keeps "The 0.16 floor … a faint edge all the way around" (:524-531). `DISPERSION_SPREAD = 0.22` (:147).
- Default look, `DEFAULT_LENS_PARAMS` (displacement.ts:114-139): `mapSize: 512, strength: 0.06, depth: 0.65, curvature: 0.6, dispersion: 0.5, bend: 0, bendWidth: 0.16, frost: 0.5, brightness: 0.1, specular: 1, sheenAngle: 45, sheen: 0.3, sheenWidth: 3, sheenFalloff: 1.5, glow: 0.12`. The playground uses its own tuned set instead (site/src/views/Playground.tsx:21-48, "Sam-tuned in real Safari on the playground (2026-06-22)"): `strength: 0.14, depth: 0.95, curvature: 0.5, dispersion: 0.2, bend: 0.4, bendWidth: 0.07, frost: 1, specular: 1.55, sheen: 1.2`.
- Material mode (src/GlassMaterial.tsx, read in full): the backdrop string is built from `` `blur(${frost}px)` ``, `` `saturate(${sat})` `` and, in Blink only, `` `url(#${filterEl.id})` `` with a bumped id `` `lg-mat-${baseId}-v${versionRef.current}` ``, and is set on both `backdropFilter` and `-webkit-backdrop-filter` (:485-500). The `url(#…)` part "ships in Blink (Chrome/Edge) only. Safari and Firefox get the frost + tint + edge" (:31-33). The support check is a UA sniff that leans toward saying no (:41-76). `MATERIAL_OPTICS` (:84-102): `strength: 0.05, depth: 0.5, curvature: 0.3, bend: 0.45, dispersion: 0.32, frost: 6, saturate: 1.15, sheen: 0.32, glow: 0.1`. Edge (:578-586): `` `inset 0 1px 0 rgba(255,255,255,${(0.55 * g).toFixed(3)})` `` and `` `inset 0 0 0 1px rgba(255,255,255,${(0.12 * g).toFixed(3)})` ``, with the comment "No dark line anywhere — a dark edge reads as a bevel, which Sam rejects" (:580-581).
- WebGL path (src/glassWebGL.ts, read in full; src/GlassSurface.tsx, read in full): WebGL2 with three programs, blit, lens and blur (glassWebGL.ts:220-222). Frost is a separable Gaussian, "σ≈2.2, 9 taps", weights `0.1857 … 0.0414` (:74-90). The RGB split mirrors the SVG one: `disp * (1.0 + u_dispersion * 0.22)` red, `0.11` green, `1×` blue (:142-144). The lens edge is antialiased with an SDF rounded rect and `smoothstep(-1.0, 1.0, sdf)` (:131-136). There's a Safari note: "must NOT be named `half` — … Safari's (stricter) WebGL2 compiler rejects it" (:116-118). Frost mix is `Math.min(1, d.blur / 8)` (:444). Video frames use `requestVideoFrameCallback`, falling back to rAF when geometry is live (GlassSurface.tsx:352-359). Defaults: `lensW = 90`, `lensH = 90`, `maxDpr = 1.5` (GlassSurface.tsx:493-498). If WebGL fails, the raw `<video>` is shown instead, or "WebGL unavailable" for canvas (:619-646).
- Motion (src/signal.ts and src/interaction.tsx, both read in full):
  - `export const glassEase = cubicBezier(0.34, 1.36, 0.42, 1);`, commented "a gentle overshoot on settle" (signal.ts:134-135).
  - `animateGlassValue` defaults to `duration = 0.3` seconds and `ease = glassEase` (signal.ts:149-150).
  - `cubicBezier` uses a UnitBezier solver: Newton-Raphson, then a bisection fallback (signal.ts:90-132).
  - Wobble spring: `SPRING_STIFFNESS = 176; SPRING_DAMPING = 13.6` (interaction.tsx:14-15), integrated with explicit Euler (:74-79). Stretch is capped by `STRETCH_CEILING = 0.34` (:16).
  - The lens squashes as `lensW · (1 − 0.2·s)` / `lensH · (1 + 0.4·s)` (interaction.tsx:31).
  - `rubberBand` returns `limit * t * (3 + t * (t - 3))` (interaction.tsx:112-114).
- Examples motion signature (examples/GlassSwitch.tsx:35-39): `EASE = cubicBezier(0.34, 1.36, 0.42, 1)`, `SETTLE = cubicBezier(0.36, 0, 0.18, 1)`, `THUMB_ANIM` 0.52s, `EXPAND_ANIM` 0.26s, `COLLAPSE_ANIM` 0.46s. The slider is the same except expand is 0.27s (GlassSlider.tsx:33-34).
  - Press timings: a press turns into a hold after `170` ms (GlassSwitch.tsx:517-525). A drag starts past `3` px (:531). A tap collapses after `290` ms (:363-365, again at :585).
  - On expand the lens grows to `1.5 *` its rest size and the track scales from `0.85/0.525` to `0.95/0.975` (:246-252).
- Example looks:
  - Switch, light theme (`SWITCH_LIGHT`): `specular: 1.5`, `glow: 0.4`, `sheen: 1`, `sheenAngle: 30` (GlassSwitch.tsx:82-92). Switch shadow at rest: `"0 1px 3px rgba(0, 0, 0, 0.24), 0 4px 10px rgba(0, 0, 0, 0.14)"` (:72-73). Default colours `#e1dfdf` track and `#0a84ff` active (:378-379).
  - Slider: Safari gets more vertical bend, `SLIDER_SAFARI = { scaleY: 0.25 }` (GlassSlider.tsx:96-97), chosen by a UA regex (:99-108).
  - Notification card: `PANEL_LENS` `depth: 1, strength: 0.17, bend: 0.7, frost: 3, sheen: 1.3`, with card radius `20` and height `84` (GlassNotification.tsx:23-45, :79-80). Legibility comes from `linear-gradient(180deg, rgba(255,255,255,0.62) 0%, rgba(255,255,255,0.16) 100%)` over the glass (:188-189). Card shadow: `"inset 0 1px 0 rgba(255,255,255,0.95), inset 0 0 0 1px rgba(255,255,255,0.5), inset 0 0 24px rgba(255,255,255,0.55), 0 0 0 0.5px rgba(0,0,0,0.18), 0 14px 36px rgba(0,0,0,0.22), 0 2px 5px rgba(0,0,0,0.14)"` (:193).
  - Context menu: `MENU_LENS` `brightness: 0.55, frost: 3.5, bend: 0.65`, with `ROW_H = 24`, `MENU_W = 210`, `MENU_RADIUS = 9` (GlassContextMenu.tsx:19-41, :70-74). Menu shadow: `"inset 0 0 0 1px rgba(255,255,255,0.5), 0 0 0 0.5px rgba(0,0,0,0.18), 0 16px 40px rgba(0,0,0,0.26), 0 2px 6px rgba(0,0,0,0.18)"` (:218).
  - Video player: play disc `104` px, skip buttons `62`, scrub bar its own lens `strength: 0.03, frost: 6`, `SCRUB_RADIUS = 7` "a gentle rounded RECT, not a pill" (GlassVideoControls.tsx:48-83).
- Site chrome values:
  - The site uses `#060607` as the dark page colour and `#4c9aff` as the dark accent; the light accent is `#0a84ff` (site/src/theme.ts:30-72).
  - Settings window: `backdropFilter: "blur(34px) saturate(180%)"`, radius `16` (site/src/components/GlassControlPanel.tsx:240-245).
  - Mobile sheet slides with `transform 0.32s cubic-bezier(0.32, 0.72, 0, 1)` (Playground.tsx:246).
  - Buttons press with `transform 0.16s cubic-bezier(0.2, 0, 0.2, 1)` to `scale(1.05)` and release over `0.5s cubic-bezier(0.34, 1.55, 0.5, 1)` (Playground.tsx:52-62).
  - The hero lens grows to `GROW_SCALE = 1.22` while pressed (site/src/components/GlassDemo.tsx:174). When idle it drifts on an orbit `{ cx: 0.5, cy: 0.46, rx: 0.31, ry: 0.16, speed: 0.45 }` (:172), which stops under `prefers-reduced-motion` (:197-205, :319-322).
- Optics API (README:127-145), props table (README:104-116: `filterResolution` default `1`, "Chromium-only supersample … Forced to 1 in Safari"), motion-value props (README:118-120 "anything with `{ get(); on('change', cb) }`, including a framer-motion `MotionValue`").
- Key Glass.tsx values (site note): map regen debounced `setTimeout(..., 90)` (Glass.tsx:1234); Safari filter-id bump `lg-${baseId}-v${versionRef.current}` (Glass.tsx:901-902).
- Repo structure (57 files, excluding .git): `src/` 8 files (Glass.tsx 1806 lines, GlassMaterial.tsx 700, GlassSurface.tsx 656, displacement.ts 598, glassWebGL.ts 470, signal.ts 192, interaction.tsx 166, index.ts 66), `examples/` 5 components (GlassSwitch 639, GlassSlider 629, GlassVideoControls 331, GlassContextMenu 295, GlassNotification 255), `site/` (vite 8 + Tailwind 4 site; Tailwind is site-only, vite.config.ts:3,15), `docs/hero.jpg`, `docs/lens.gif`, README, BROWSERS, CHANGELOG, CONTRIBUTING.
- Release history: CHANGELOG:13 "[0.1.0] — 2026-06-22 First public release"; CHANGELOG:7-11 "[0.1.1] — 2026-06-23 … `homepage` now points to the live demo + docs site". From CHANGELOG:44: "**One balanced default look** out of the box (no presets)". CHANGELOG:55-61 lists the Safari workarounds: "a 1× filter supersample in Safari (a 2× one blows past Safari's filter source-graphic ceiling and silently drops the specular and dispersion passes)", debounced shape-only map regeneration, and a displacement cap that keeps a large lens "inside Safari's filter-region limit".

## c) read vs NOT SEEN
- Read this pass, in full:
  - top level: LICENSE (21 lines), README.md (240), CHANGELOG.md (63), package.json, tsup.config.ts, tsconfig.json
  - .github: workflows/ci.yml, pull_request_template.md, ISSUE_TEMPLATE/bug_report.md, ISSUE_TEMPLATE/feature_request.md
  - src/: index.ts, signal.ts, interaction.tsx, GlassMaterial.tsx, GlassSurface.tsx, glassWebGL.ts, displacement.ts
  - examples/: all 5 files
  - site/: package.json, vite.config.ts, tsconfig.json, index.html, src/index.css, main.tsx, router.ts, useMedia.ts, theme.ts
  - site/src/components/: SurfaceTiles.tsx, SiteHeader.tsx, GlassDemo.tsx, GlassControlPanel.tsx
  - site/src/views/: Examples.tsx, Playground.tsx, Docs.tsx
  - also: `git log -1`, file tree + `wc -l`, GitHub API repo JSON (curl)
- Skimmed only: both pnpm-lock.yaml files, for dependency names and versions (the `importers:` block). I didn't read the full resolution tree, since it holds no design values.
- Images viewed:
  - docs/hero.jpg (2400×1260). It is byte-identical to site/public/og.jpg (same md5).
  - site/public/frames/wallpaper-blue.jpg and wallpaper-purple.jpg (1100×1100 each).
  - tile-2.png. All five tiles also show in hero.jpg.
  - docs/lens.gif, first frame only (540×223, 129 frames). That frame matches the Docs live hero: a lens over wallpaper-blue with "Liquid Glass" text (the LiveHero component, Docs.tsx:230-330; the "Liquid Glass" text is at :326). The site note's lens-move-strip.jpg shows that hero moving.
  - clip.mp4 probed with ffprobe (h264 960×540, 25 fps, 12 s). It plays in the video tile of the site note's glass.samasante.com-examples.png.
- Reused from site note (not re-read now): src/Glass.tsx (all 1806 lines), BROWSERS.md, CONTRIBUTING.md, npm page, GitHub issues #1 #2.
- NOT SEEN:
  - real-GPU fps: can't be measured on the box (no GPU) and no public benchmark exists (site note). PR template's "~60fps" is a manual checkbox.
  - Safari rendering: run 2026-11-05 on the Mac Studio (Safari 27.0), see the Safari check in glass.samasante.com.md. Firefox was run on 2026-11-03.

## d) where the good stuff lives
- src/displacement.ts:289-598: the SDF → displacement-map generator (dome LUT, erf feather, meniscus, directional sheen, quadrant mirroring).
- src/glassWebGL.ts:98-157: the whole lens fragment shader, a compact GPU copy of the SVG chain.
- src/Glass.tsx:120-275: the SVG filter chain (site note). src/GlassMaterial.tsx:143-253: the backdrop-filter version of it.
- src/signal.ts + src/interaction.tsx: the zero-dependency motion kit (glassEase, tween, spring wobble, rubber band).
- examples/GlassSwitch.tsx:284-631: a full tap / hold / drag / rubber-band state machine around a real `<input type="checkbox" role="switch">`.
- examples/GlassVideoControls.tsx:265-282: many lenses over one video, with the scrub bar given its own optics.
- site/src/components/GlassControlPanel.tsx:41-103: every optic's slider range (e.g. `strength` 0-0.3, `dispersion` 0-2, `frost` 0-12, `brightness` 0-0.7 "a full white veil (1) blows the glass out").

## e) how to see it, steal list, date/stars
- How to see it:
  - Live demo: https://glass.samasante.com (README:10). The site's views are `?view=playground`, `?view=examples` and `?view=docs` (site/src/router.ts:9-16). Without a GPU it ran in software on the box at 22-28 fps (site note, /workspace/see-site/glass-motion-test/notes.md:24,35).
  - Local images: /workspace/references/ui/liquid-glass/docs/hero.jpg (the playground hero: a loupe over five photo tiles and the "Liquid glass." headline), docs/lens.gif (the Docs hero lens), site/public/frames/wallpaper-blue.jpg (dark navy fan of glossy blades), wallpaper-purple.jpg (lilac field of glassy pills and discs).
  - Screenshots already saved: ../nikosolenne-bookmark1/img/glass.samasante.com-examples.png and ../nikosolenne-bookmark1/img/glass.samasante.com-lens-move-strip.jpg.
- Browser catch, README:38-42: "Bending the _live_ page uses `backdrop-filter: url()`, which ships in **Chrome / Edge only**. In **Safari and Firefox** a wrapped `<Glass>` still frosts + tints + edge-lights … but it can't bend the live page".
- Steal:
  1. The motion signature: an overshoot `cubicBezier(0.34, 1.36, 0.42, 1)` to grow, a separate clean `cubicBezier(0.36, 0, 0.18, 1)` to settle, 0.26s in and 0.46s out (GlassSwitch.tsx:35-39). Add the 176/13.6 velocity wobble (interaction.tsx:14-15).
  2. Motion-value props (`{ get(); on('change', cb) }`, README:118-120) so geometry animates without React re-renders. `GlassDiv` writes `translateX(…) scale(…)` straight to the DOM (interaction.tsx:117-166).
  3. Engine on npm, components as copy-and-own files (README:222-224 "the engine ships on **npm** … while the components are **yours to own and restyle**"), plus one WebGL renderer drawing many lenses from one `lenses` array (README:160-165).
  4. No dark edge line: highlight-only inset edges (GlassMaterial.tsx:578-586). Legibility comes from a top-lit white gradient over the glass, not a heavy blur (GlassNotification.tsx:185-189).
- Don't copy:
  - README:5 says the lens "renders in **Chrome, Safari, and Firefox**", index.html:12 says "real refraction in Safari, Firefox, and Chrome", and the hero copy says "Works in Safari, Firefox and" Chrome (GlassDemo.tsx:123-124). Neither should be read as a promise of live bending everywhere: README:38-42 says live bending is Chrome/Edge only.
  - The WebGL `src` mode under React StrictMode until issue #2 is fixed (site note). My unverified guess at a cause: `dispose()` calls `WEBGL_lose_context` on the canvas (glassWebGL.ts:467-468).
  - The context menu's keyboard support: rows are `role="menuitem"` with `tabIndex={-1}`, with only `onMouseEnter`/`onMouseLeave`/`onClick` (GlassContextMenu.tsx:244-252) and no `onKey…` handler anywhere in the file (grep), so there is no arrow-key navigation.
  - `deriveGlass` subscribes to its deps and never unsubscribes (signal.ts:72-78). That's fine for the examples' mount-once `useMemo`, but it could leak if derived values are created per render (my observation, not tested).
  - The Docs live hero drifts on `0.5 + 0.26 * Math.cos(a)` / `0.5 + 0.14 * Math.sin(a)` (Docs.tsx:280-281), and Docs.tsx contains no `reduce` check at all (grep), unlike GlassDemo.tsx:197-205.
  - Small mismatches: the playground footer says `VERSION = "v0.1.0"` while package.json is 0.1.1 (Playground.tsx:13). The GlassDemo comment calls the press-to-grow "a critically-damped spring", but the code is a plain 0.2-per-frame ease toward the target (GlassDemo.tsx:216, :236).
- Last commit: `4e7b769` "chore(release): 0.1.1 — point homepage at glass.samasante.com", `2026-06-23T01:37:44+01:00` = 2026-06-22 8:37 PM ET (EDT).
- Stars: 658, forks 51, pushed_at 2026-06-23T00:37:45Z (= 2026-06-22 8:37 PM ET), from api.github.com/repos/samasante/liquid-glass, fetched 2026-11-03 9:54 PM ET.

## real-GPU measurement (2026-11-03, Jose's PC, RTX 3080)
- setup: Chrome 156.0.8078.80 headless on the PC with a throwaway profile (deleted after); WebGL renderer reported "ANGLE (NVIDIA, NVIDIA GeForce RTX 3080 (0x00002216) Direct3D11 vs_5_0 ps_5_0, D3D11) / WebGL 2.0". 1440x900, same mouse path as the box test (760,640>1190,520>1190,740>760,520>975,627 over 3.5 s, three runs) at /home/box/shared/design-library/inspiration/nikosolenne-bookmark1/img/glass.samasante.com-gpu-examples.jpg.
- result (page requestAnimationFrame during the drag): 675 frames, avg 182.8 fps, median 5.3 ms, p95 6.2 ms, max 6.5 ms; run 2 182.4 fps (max 7.8 ms); run 3 182.5 fps. Canvas sweep path (4 s): avg 182.6 fps, max 6.5 ms. An empty page measures the same ~183 fps here (idle rAF 184), so the glass adds no measurable frame cost and never dropped a frame on this GPU. The box's software number was 22.6 fps.
- caveat: headless Chrome rAF runs unthrottled (about 183 fps) instead of locking to a 60 Hz display, so read it as "no dropped frames, about 5 ms per frame", not as a display refresh rate. raw: /workspace/gpu-probe/result-2026-11-03.json.
- Firefox 159.0.1 was run on 2026-11-03 (extracted from Mozilla's signed installer, headless, BiDi probe): Examples page renders, video + canvas lenses work, rAF 64.8 fps (60 Hz cap), components show frost + tint + edge without live bend, matching README:38-42. details and screenshots in nikosolenne-bookmark1/glass.samasante.com.md. Safari: not run (Mac Studio locked at 10:34 PM ET on 2026-11-03).

library status: full except Safari rendering not run (Mac Studio locked 2026-11-03; Jose approved). Firefox 159 run 2026-11-03. real-GPU fps measured on the RTX 3080: 182.8 fps avg, max frame 6.5 ms

read by Pixel, spot-checked by Athena 2026-11-03
