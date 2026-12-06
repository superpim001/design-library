# glass.samasante.com

## a) one line + license
docs, playground and examples for `@samasante/liquid-glass`: a headless react lens that refracts the live dom, apple-style, through one component, `<Glass>`. by sam asante.
- license: MIT. package.json `"license": "MIT"`; GitHub API `"spdx_id": "MIT"`. MIT allows use, copy, modify, merge, publish, distribute, sublicense and sell, as long as the copyright notice is kept.
- version 0.1.1. package.json describes it as "Zero runtime dependencies". npm lists the peers as react >=18 and react-dom >=18.
- repo: https://github.com/samasante/liquid-glass

## b) how it's built
- technique (from README/src): a rounded-rect sdf is rasterized to a displacement map. R is the x displacement, G is y (0.5 = neutral), and B is a specular mask. The map feeds svg `feDisplacementMap` through `filter: url(#id)`.
  - neutral map background: `feFlood floodColor="rgb(128,128,128)"` (src/Glass.tsx:124)
- chromatic dispersion is a 3-pass RGB split:
  - R pass: `scale={dispScale * (1 + DISPERSION_SPREAD * 0.5 * lens.dispersion)}` (Glass.tsx:171). G uses the base scale and B uses `(1 - …)`.
  - the passes are recombined with feComposite arithmetic k2=1 k3=1 (Glass.tsx:206-225)
  - `DISPERSION_SPREAD = 0.22` (src/displacement.ts:147)
- specular: B is lifted with `values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 1 0 ${-128 / 255}"` (Glass.tsx:263) and composited at k2={spec} (Glass.tsx:271)
- sizes and limits:
  - normaliser `dispNorm = √((w²+h²)/2)` (Glass.tsx:102-106)
  - displacement cap `maxDisp = Math.max(fullW, fullH) * 0.6` (Glass.tsx:775)
  - filter margin `m = Math.ceil(dispMax + depth + 28)` (Glass.tsx:825); bleed formula at Glass.tsx:670-680
- tint: `color-mix(in srgb, ${color} ${100*tintOpacity}%, transparent)` (Glass.tsx:960)
- frost: backdrop `blur(${merged.frost}px)` (Glass.tsx:1608)
- container style: `contain: "layout"` (Glass.tsx:1368)
- perf (quoted code):
  - geometry updates are batched with `queueMicrotask` (Glass.tsx:977)
  - map regeneration is debounced with `setTimeout(..., 90)` (Glass.tsx:1234)
  - the `live` prop runs a rAF loop (Glass.tsx:1258-1267)
  - zoom detection uses `outerWidth/innerWidth` and snaps when |z-1|<0.04 (Glass.tsx:997-1000)
- safari fixes:
  - `useIsWebKit` regex `/^((?!chrome|chromium|android).)*safari/i` (Glass.tsx:38-47)
  - the filter id is bumped on every update: `lg-${baseId}-v${versionRef.current}` (Glass.tsx:901-902)
  - README:115: "filterResolution … Forced to 1 in Safari"
- render routing:
  - `src`/`draw` go to GlassSurface (WebGL2) (Glass.tsx:1683)
  - the `isMaterial` conditions go to GlassMaterial (Glass.tsx:1748-1770)
  - everything else goes to GlassDOM (Glass.tsx:1792)
- files in src/ (line counts from wc):
  - Glass.tsx 1806
  - GlassMaterial.tsx 700
  - GlassSurface.tsx 656
  - displacement.ts 598
  - glassWebGL.ts 470
  - signal.ts 192
  - interaction.tsx 166
  - index.ts
  - the site is vite + react, in site/
- playground defaults (site/src/views/Playground.tsx:38 on, e.g. `strength: 0.14`): strength 0.14, depth 0.95, curvature 0.5, dispersion 0.2, bend 0.4, width 0.07, sheen 1.2, thickness 3.5, specular 1.6, glow 0.1, frost 1, lens 150x150, radius 150
- site motion (/workspace/see-site/glass-motion-test/notes.md):
  - no css keyframes
  - L43: "`transform` 0.12s `ease` delay 0s (x3, e.g. `a`)"
  - L46: "video `clip.mp4`: 12 s, loop=True, autoplay=True"
- fps, software render (swiftshader, no gpu):
  - lens move "22.6 fps measured … page rAF 22 fps" (glass-motion-test/notes.md:24)
  - hoverpath "10.3 fps … page rAF 10 fps" (L28)
  - "Page frame rate … 28 fps" (L35)

## c) what was actually read
- src/Glass.tsx: all 1806 lines (70002 bytes), from the shallow clone at /workspace/references/ui/liquid-glass
- src/displacement.ts:147
- package.json
- README.md, BROWSERS.md, CONTRIBUTING.md
- site/src/views/Playground.tsx
- git log (last commit 4e7b769 "chore(release): 0.1.1", 2026-06-23 01:37:44 +0100 = 2026-06-22 8:37 PM ET)
- npm page: https://www.npmjs.com/package/@samasante/liquid-glass (via WebFetch; curl got 403)
- npm registry downloads API
- GitHub API repo + issues: https://github.com/samasante/liquid-glass/issues (#1, #2)
- site: home, docs (saved as /home/box/shared/articles/2026-10-31-glass-samasante-docs.md), playground, examples (?view=examples)

## d) where the good stuff lives
- src/Glass.tsx:120-275: the whole svg filter chain (flood, 3-pass dispersion, specular)
- src/displacement.ts: `createLensMapGenerator`, the sdf to map
- src/glassWebGL.ts: one webgl2 context drawing many lenses. Its fragment shader mirrors the svg chain (per the file header)
- BROWSERS.md: the per-browser support table and known limitations
- site/src/views/Playground.tsx: the tuned defaults

## e) surprises, how to see it, steal list
- paid/gated: none. MIT, public docs and source.
- GPU: BROWSERS.md says "**SVG filters are GPU-bound.**"
  - very wide lenses "blooms an oval" (BROWSERS.md:39), so use frost-only for wide bars
  - real-GPU fps is unverified. README:93 claims it "animates at 60fps"; CONTRIBUTING.md:40 sets the target "the lens holds 60fps on drag". Neither is a published benchmark, and a web search found none.
- browsers (docs quotes; Firefox 159 run on the PC 2026-11-03, Safari 27.0 run on the Mac Studio 2026-11-05):
  - README:5 "renders in **Chrome, Safari, and Firefox**"
  - BROWSERS.md table: "**WebKit** (Safari, iOS) | ✅ | ✅ | ✅ | Runs at 1× (see below); identical look, no supersample." and "**Firefox** (Gecko) | ✅ | ✅ | ✅ | Works via `filter: url()`."
  - BROWSERS.md:13 "Verified with Playwright against **Chromium** and **WebKit** (WebKit ≈ Safari)." So Firefox is not listed as Playwright-verified.
  - README:40 "In **Safari and Firefox** a wrapped `<Glass>` still frosts + tints + edge-lights". Bending there needs refract/in-place/src modes.
- open issues (GitHub API, 2 open, 0 comments each):
  - #2 (2026-06-30) "WebGL renderer fails permanently under React StrictMode (loseContext on dispose kills the reused canvas context)", with log "[liquid-glass] WebGL renderer unavailable, falling back: Error: glass-webgl shader: null"
  - #1 (2026-06-23) "Unexpected pixelated edge", tested in Arc (Chromium 149.0.7827.115)
- stats:
  - GitHub API: 658 stars, 51 forks, pushed 2026-06-23T00:37:45Z (= 2026-06-22 8:37 PM ET)
  - npm: "Weekly downloads: 15135", "Dependents: 3", published 2026-06-23 (UTC)
  - registry: 43269 downloads 2026-10-04 to 11-02
- how to see it: live at https://glass.samasante.com. It ran without a GPU on the box (software 22-28 fps). Screenshots: img/glass.samasante.com-examples.png, img/glass.samasante.com-lens-move-strip.jpg
- use (for piano coach / jose's sites):
  - `npm i @samasante/liquid-glass`
  - wrap a styled box: `<Glass style={{background:"rgba(255,255,255,.25)",borderRadius:14}}>Play</Glass>`
  - keep lenses small and few
  - test in safari
- credits: README:233 credits "Aave's team"; README:235 credits liquid-dom
- steal:
  1. the sdf to displacement map with R/G/B channel packing (R=x, G=y, B=specular)
  2. shape-only map regeneration, debounced at 90ms (Glass.tsx:1234), with per-frame motion on values/uniforms
  3. the WebKit filter-id version bump (Glass.tsx:901-902) to defeat the Safari filter cache
- don't copy: the WebGL `src` mode under React StrictMode until issue #2 is fixed

## seen / not seen
- seen: everything listed in c). Captures: /workspace/see-site/glass.samasante.com-view-examples, glass-motion-test.
- not seen:
  - real-GPU fps: can't be measured on the box (no GPU) and no public benchmark exists
  - Safari and Firefox rendering: only Chrome is on the box, so docs quotes only
  - the other src files line by line (only headers and the quoted lines)

## real-GPU measurement (2026-11-03, Jose's PC, RTX 3080)
- setup: Chrome 156.0.8078.80 headless on the PC with a throwaway profile (deleted after); WebGL renderer reported "ANGLE (NVIDIA, NVIDIA GeForce RTX 3080 (0x00002216) Direct3D11 vs_5_0 ps_5_0, D3D11) / WebGL 2.0". 1440x900, same mouse path as the box test (760,640>1190,520>1190,740>760,520>975,627 over 3.5 s, three runs) at /home/box/shared/design-library/inspiration/nikosolenne-bookmark1/img/glass.samasante.com-gpu-examples.jpg.
- result (page requestAnimationFrame during the drag): 675 frames, avg 182.8 fps, median 5.3 ms, p95 6.2 ms, max 6.5 ms; run 2 182.4 fps (max 7.8 ms); run 3 182.5 fps. Canvas sweep path (4 s): avg 182.6 fps, max 6.5 ms. An empty page measures the same ~183 fps here (idle rAF 184), so the glass adds no measurable frame cost and never dropped a frame on this GPU. The box's software number was 22.6 fps.
- caveat: headless Chrome rAF runs unthrottled (about 183 fps) instead of locking to a 60 Hz display, so read it as "no dropped frames, about 5 ms per frame", not as a display refresh rate. raw: /workspace/gpu-probe/result-2026-11-03.json.
- Firefox and Safari: both run, see the Firefox check and Safari check sections below.

library status: full except: none known (real Safari 27.0 rendering run 2026-11-05 on the Mac Studio, window screenshots only; not measured: Safari fps, because 'Allow JavaScript from Apple Events' is off and I did not change Jose's Safari settings). Firefox 159 rendering run 2026-11-03. real-GPU fps measured on the RTX 3080: 182.8 fps avg, max frame 6.5 ms

## Firefox check (2026-11-03, Athena, Jose's ok via MOMO)
- run: Firefox 159.0.1 (Mozilla-signed installer, extracted, not installed; now kept at E:\athena-tools\firefox (357 MB) on the PC for re-runs, Jose ok 2026-11-03 10:39 PM ET), headless, throwaway profile, driven over WebDriver BiDi by a stdlib python script (/workspace/gpu-probe/ff_probe.py), on Jose's PC (RTX 3080). raw: /workspace/gpu-probe/ff-result-2026-11-03.json
- the Examples page renders in Firefox: the video lens page has 1 playing video (`frames/clip.mp4`, readyState 4, currentTime 7.98 s) and 2 canvases; the play/seek lenses bend the sunflower and the roaming lens bends the wave lines. screenshots: img/glass.samasante.com-firefox159-examples.jpg and -components.jpg, -home.jpg
- components page in Firefox: the notification and context-menu glass show frost + tint + edge light over the wallpaper (no obvious live-page bend), which matches README:38-42 ("In Safari and Firefox a wrapped <Glass> still frosts + tints + edge-lights ... can't bend the live page").
- home (playground) in Firefox: the 150px lens sits over the hero photo cards and magnifies/bends the image under it; 0 canvases on that page.
- pointer sweep over the canvas lens (60 moves): rAF 64.8 fps, median 15.5 ms, max 16.6 ms. headless Firefox is capped near 60 Hz, so this says "no dropped frames at 60", not a faster number than Chrome's 183.
- caveat: Firefox masks the WebGL renderer string ("ANGLE (NVIDIA, NVIDIA GeForce GTX 980 Direct3D11 vs_5_0 ps_5_0), or similar"), so that string is not the real GPU. the PC's real GPU is the RTX 3080.
- first try (`firefox --screenshot`, no wait) caught the video and canvas blank; the BiDi run waited 8 s after load and they rendered.

read by Pixel, spot-checked by Athena 2026-11-03

## Safari check (2026-11-05 12:00 AM ET, Athena, Jose's ok via MOMO)
- where: Jose's Mac Studio, macOS 26.6.2, Safari 27.0, one new Safari window (closed after), window screenshots only. Nothing installed, no Safari setting changed, my temp files on the Mac deleted.
- examples page (?view=examples): renders. The page itself says "Safari won't SVG-filter a live video or canvas, so each runs on one WebGL renderer". Video player: sunflower clip plays, the three transport buttons are glass lenses. Canvas: a round lens sits over the wave lines (the lines look flat inside the circle; static shot, I did not drag it).
- components: notification and context menu show frost + tint + soft edge over the wallpaper, no obvious live bend. Matches README:38-42.
- controls: switch and slider render (pill and thumb), static shots only.
- playground (home): the lens bends the live page text ("Liquid glass." is visibly warped inside the circle) and the photo cards. So the lens path does bend live DOM in Safari, which README:5 claims.
- not measured: fps (JavaScript from Apple Events is disabled; left as is), pointer drag (screenshots only).
- screens: img/glass.samasante.com-safari-{examples-video-canvas,examples-components,examples-controls,playground}.jpg
