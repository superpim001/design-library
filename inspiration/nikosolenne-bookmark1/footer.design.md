# footer.design

## a) one line + license
"Footer — The only footer gallery on earth." A free, curated gallery of website footers. "Site by NOOON" (/workspace/see-site/pxA-nb-src/footer.design-info.html:259).
- license: none published. https://www.footer.design/info (200) says it is a "passion project curated gallery of the best website footer inspiration on earth by Benten Woodring, Matt Cram, Devin Fountain, and Fons Mans" (footer.design-info.html:1, meta description). That page has no © text (`grep -c "©\|&copy;"` = 0).
- /terms, /terms-of-service, /privacy, /license, /legal and /about all return 404 (curl, 2026-11-03).
- The items are screenshots of other companies' sites, so treat them as reference only. Nothing is offered for reuse.

## b) how it's built
- gallery stack: Webflow (data-wf-site, website-files cdn) and Cloudflare. No motion library detected.
- gallery motion is fades only: "WebAnimation `-`: duration 300 ms, delay 0 ms, easing `ease` … (x39, first at: load)" (/workspace/see-site/footer.design/notes.md:132). The detail page has the same at x13 (footer.design-click/notes.md:62).
- gallery look: white, minimal, editorial. A 3-up grid of footer screenshots with tiny captions, and a sticky top bar with a black "Submit" pill.
- styles (top nav, from the home html `href="/styles/..."`): typographic, small-type, illustrative, grid, flat, animated, cards, bright, dark, large-type, bold
- detail page fields: View Website, style tags, Type, Date Added, Designed By, Submitted By, mobile view, "Similar designs"
- /styles/animated lists 12 sites (`href="/sites/..."`): aperios-design, bleibtgleich, buzz, digital-metal, dirt, eclipse-space, hellohello, juggle, marina-rachello, simile, the-content-architecture, turion-space. Each detail page's "View Website" button links out to the live site (e.g. dirt goes to https://dirtverse.co/).

### How the 12 live footers were read
- Each site was opened live with see-site (capture /workspace/see-site/pxA-ft-<site>/).
- Each footer was then probed with /workspace/pixel-bm1/pxA-footer-probe.mjs, writing /workspace/see-site/pxA-ft-probes/<site>.json. The probe scrolls through the page and records, inside the footer element only:
  - document.getAnimations()
  - the declared transitions/keyframes
  - a MutationObserver on style/class, which catches JS-driven motion
- So every value below names the footer element it drives.
- JS-driven tweens (Framer, gsap) show up only as changing inline styles. Their easing and duration are not exposed, so those are marked "unverified".
- Frames:
  - img/footer.design-animated-4sites-footer-strips.jpg: rows aperios, bleibtgleich, dirt, contentarch; last 6 s of each scroll.mp4 at 2 fps
  - img/footer.design-animated-8more-footer-strips.jpg: rows buzz, digitalmetal, eclipse, hellohello, juggle, marina, simile, turion; last 6 s at 1 fps, except digitalmetal, which is desktop-stop8 only
  - Timing in the frames follows see-site's scroll speed, not intrinsic durations.

### The 12 footers (root element, then each value with the element it drives)
1. **aperios design** (https://aperios-design.co.uk/, Framer). Root: `footer.framer-8JHuX…[data-framer-name=L]`.
   - What it looks like: a white "Ready to become unmistakably you? / Book an intro ↗" panel over a black footer, with a huge gray "aperios design" wordmark marquee.
   - The marquee is the Framer ticker: `ul` style mutated 338× ("transform: translateX(-1199px)"), and `li.ticker-item` at "translateX(3597px)". Easing/speed: unverified (JS).
   - `opacity 0.18s ease` on `div.framer-pc67i7`.
   - The letter-stagger reveal (0.6s `cubic-bezier(0.22, 1, 0.36, 1)`, 0.018 s per letter; pxA-ft-aperios/notes.md) is page-wide. Whether it is in the footer is unverified.
2. **bleibtgleich** (https://bleibtgleich.dev/, gsap + Lenis). Root: `footer#w-node-a204f672-…footer`.
   - Blur-in: `div.social-item.w-dyn-item` style mutated 423× ("filter: blur(19.162px); opacity: 0.0419", then the blur falls and the opacity rises, e.g. "blur(18.395px); opacity: 0.0803"). `a.link-button.left-offset` and `div.p1` do the same.
   - Wordmark clip reveal: `div.footer-logo-cell` mutated 72× ("clip-path: inset(0% 0% 95.8099%)" → "91.7386%" → "87.7842%" …).
   - Easing/duration of the blur-in and clip reveal: unverified (gsap).
   - Declared: "`transform | 0.3s | ease`" on `div.social-item.w-dyn-item`.
   - Frames: the split words "bleibt" and "gleich" merge into one wordmark.
3. **buzz** (https://buzz.xyz/). Root: `footer#download` (chartreuse).
   - Typewriter headline ("Stop building alone!" → "Get your dream tea…" in the frames). Its caret is "`@keyframes caret-blink | 1s | steps(1) | infinite`" on `span.type-caret`.
   - "`@keyframes buzz-marquee | 42s | linear | infinite`" on `div.buzz-marquee-track`.
   - Web Animation, 700 ms, `cubic-bezier(0.16, 1, 0.3, 1)`, on the opacity of a `div`. A `div` also mutates "opacity: 0; transform: translateY(31.6412px)" → 11.9 px (a rise-in).
   - Floating bits: `span` style mutated 15392× ("transform: translate(422.815px, 481.847px) rotate(288.188deg) scale(0.58)"). This is JS physics; easing unverified.
   - Pills: "`background-color, color, opacity | 0.16s … ease`" on `a.buzz-pill.footer-pill` and `button.buzz-pill.footer-pill`.
4. **contentarch** (https://www.contentarchitecture.dev/). Root: `footer.bg-off-white.text-black` (2 canvas inside, which painted on the box).
   - "`@keyframes statusPing | 1.8s | cubic-bezier(0, 0, 0.2, 1) | infinite`" on `span.absolute.animate-status-ping`.
   - "`transform, translate, scale, rotate | 0.52s | cubic-bezier(0.23, 1, 0.32, 1)`" on 58× `span.absolute.inset-x-0.top-0`.
   - `opacity 0.15s cubic-bezier(0.4, 0, 0.2, 1)` on `div.pointer-events-none.absolute.top-0`.
   - The spiral text and the pixel-dither dissolve sit just above the footer element (frames).
5. **digital metal** (https://www.digitalmetal.io/). Root: `footer#quote.relative.overflow-hidden.bg-black`.
   - Mosaic reveal: "`opacity | 0.7s | cubic-bezier(0.4, 0, 0.2, 1)`" on 360× `div.mosaic-cell.bg-black.transition-opacity`. These are mutated 87× ("opacity: 0" … "0.7152…"), over a dark blue image and a giant "Digital Metal" wordmark (desktop-stop8).
   - Links: 0.15s color on `a.hover:text-white.transition-colors`.
6. **dirt** (https://dirtverse.co/, Framer). Root: `footer.framer-vvu5n…[data-framer-name=Desktop]` (1 canvas).
   - Line scale-in: `div.framer-y3gjch[data-framer-name=Line]` mutated 121× ("transform: translate3d(-705px, 0px, 0px) scale(0, 1)"). The variant `Line Animation Active` (`framer-v-17mweu1`) is set. Easing unverified (JS).
   - The chrome "dirt" wordmark canvas stayed blank in software render.
   - The 2000 ms `cubic-bezier(0.23, 0.98, 0.56, 1)` reveals and the `__c3db` floats (pxA-ft-dirt/notes.md) are page-wide and were not seen inside the footer root.
7. **eclipse** (https://www.eclipse.space/, Webflow + gsap/Lenis). Root: `footer.footer.w-variant-f218a352-…` (2 video).
   - Frames: a glowing eclipse ring over mountains and an "Eclipse. Owned by you" headline.
   - "`width, opacity, transform | 0.35s, 0.25s, 0.25s | cubic-bezier(0.16, 1, 0.3, 1), ease, ease`" on 10× `div.footer_link-indicator`
   - `opacity 0.25s ease` on `div.footer_indicator-link_wrapper`
   - `font-weight 0.25s ease` on `a.footer_left-content-link`
   - `color 0.2s ease` on `a.footer_bottom-text`
   - `opacity 0.2s ease` on `span.omoi_link`
8. **hellohello** (https://www.hellohello.is/, Lenis). Root: `footer` (1 video).
   - "Let's make it happen." with a "©26" badge (frames).
   - Line slide-up: a `div` style mutated 213× ("transform: translate3d(0px, 181.268%, 0px)" → "164.87%" …). This is scroll-linked; easing/duration unverified (JS).
9. **juggle** (https://www.joinjuggle.com/). Root: `footer.ft`.
   - Tile puzzle that forms a blue smiley (frames): "`transform, outline-color, background-color | 0.3s, 0.6s, 0.12s | cubic-bezier(0.3, 1.25, 0.45, 1), ease, ease`" on 12× `button.pz__tile`. The 1.25 control point overshoots.
   - Landing bumps: CSSAnimations `pz-land-y` and `pz-land-x`, 200 ms, on `button.pz__tile.is-land-y` and `.is-land-x`. `div.pz__board.is-play` is set.
   - `ft-legal-toss`, 780 ms, on the transform of a `path` in `span.ft__legal-toss.is-tossing`.
   - `background, color 0.16s ease` on `button.pz__join`, and `color 0.14s ease` on 7× `a`.
10. **marina rachello** (https://www.marinarachello.com/). Root: `footer#contact.is-revealed` (the parent of `.footer-marquee`).
    - Giant red "Bye Thank you" marquee: CSSAnimation `footer-marquee`, 16000 ms, linear, infinite, on the transform of `div.footer-marquee-track`.
    - The class `is-revealed` is added to `footer#contact` on scroll. A `div.footer-spacer` sits above it, a curtain-style reveal.
11. **simile** (https://www.simile.com/). Root: `div.FooterGamePortal-module__0eIQqG__portalLayer` (1 canvas).
    - Dark footer with "© 2026 Simile AI, Inc. All rights reserved." and a mascot logo (desktop-stop8). The mascot is `button.…entryButton` ("Open hidden game"), with `opacity, transform 0.15s, 0.18s ease, cubic-bezier(0.23, 1, 0.32, 1)`.
    - Hidden arcade game: "`opacity | 0.42s | cubic-bezier(0.22, 1, 0.36, 1)`" on `canvas.FooterGamePortal-module__0eIQqG__shaderCanvas`, and `opacity 0.56s` on the same curve on `div.…crtTexture`.
    - The page also has `arcadeCabinet` and `cabinetPlane*` classes (curl of the home).
    - Hovering, then clicking, the entry button (pxA-ft-simile-click) produced no new frame in 4.5 s; the canvas stayed "off screen / hidden". The game was not seen open.
12. **turion** (https://www.turionspace.com/, Framer). Root: `div#footer.framer-1we75c8-container`.
    - "Ready for your mission" over a giant "TURION" wordmark (frames).
    - Easter-egg drifters: Web Animations of transform, linear, infinite, at 8000, 9000, 9400 and 10000 ms on `div.framer-*[data-framer-name=Easter-egg-d]`. One of them is mutated 764× ("rotate(-0.492862deg)").
    - Rise-ins: `div` "opacity: 0; transform: translateY(80px)" (214×); `div.framer-1n1gg64-container` translateY 10px and `div.framer-1541jkx-container` translateY 16px (65× each). Easing unverified (JS).
    - `color 0.1s ease` on 161× `span`.

## c) what was actually read
- gallery:
  - home scroll (desktop and phone)
  - the chaosmos detail page
  - /styles/animated (see-site click and curl)
  - the 12 animated /sites/ detail pages (curl, for the View Website links)
  - the submit page text
  - /info (curl), plus a 404 check of /terms, /terms-of-service, /privacy, /license, /legal and /about
- live sites, all 12:
  - see-site captures /workspace/see-site/pxA-ft-{aperios,bleibtgleich,buzz,contentarch,dirt,eclipse,hellohello,juggle,marina,simile,turion}. Each has notes.md, desktop stops and scroll.mp4.
  - pxA-ft-digitalmetal has desktop stops only.
  - pxA-ft-simile-click (entry-button click)
  - 12 footer probes in /workspace/see-site/pxA-ft-probes/*.json
- earlier captures: /workspace/see-site/footer.design, footer.design-click

## d) where the good stuff lives
- https://www.footer.design/styles/animated (the 12 motion footers) and /styles/large-type
- best motion references:
  - https://www.joinjuggle.com/ (overshoot tile puzzle)
  - https://www.marinarachello.com/ (16 s marquee plus a curtain reveal)
  - https://www.digitalmetal.io/ (a 360-cell mosaic fade)
  - https://bleibtgleich.dev/ (blur-in, clip reveal, split-word merge)
  - https://www.contentarchitecture.dev/ (spiral text and a pixel dissolve)

## e) surprises, how to see it, steal list
- paid/gated: nothing on the gallery. There is a sponsored slot (humblytics) and a newsletter (footr substack).
- surprise: the "Animated" category is still screenshots on the gallery; the motion only exists on the live sites. Two footers hide toys: simile's arcade game behind the mascot, and juggle's tile puzzle.
- GPU: these WebGL canvases stayed blank in software render: dirt's wordmark canvas ("still blank or one colour after 15 s (sd 0)", pxA-ft-dirt/notes.md) and aperios (several "sd 0"). View them on a real GPU.
- how to see it: the live URLs above, plus the two strip images in b) and the still at img/footer.design-chaosmos-detail.png
- date: n/a (no repo)
- steal (for piano coach / jose's sites):
  1. Overshoot tiles: `transform 0.3s cubic-bezier(0.3, 1.25, 0.45, 1)` with a 200 ms land bump (juggle), e.g. piano keys dropping into place.
  2. A footer marquee at "`footer-marquee` 16000 ms linear infinite" plus a curtain reveal class (marina), e.g. a giant "Keep playing" marquee.
  3. Split-word merge and blur-in socials (bleibtgleich), e.g. "piano" + "coach".
  4. A mosaic fade: a grid of black cells, each `opacity 0.7s cubic-bezier(0.4, 0, 0.2, 1)` (digitalmetal).
- don't copy: dirt's chrome 3D wordmark (heavy WebGL, that studio's brand asset) or simile's hidden game (heavy, and specific to their brand).

## seen / not seen
- seen: exactly what is listed in c), covering all 12 animated sites
- not seen:
  - dirt's and aperios's WebGL canvases at GPU quality: blank in software render (SwiftShader, no GPU on the box)
  - simile's hidden arcade game opened (the shaderCanvas/crtTexture state): hover plus click on `button[class*=entryButton]` produced no new frame and the canvas stayed hidden (one attempt, pxA-ft-simile-click/notes.md). The game likely needs a real browser or GPU: unverified.
  - digitalmetal's scroll.mp4 frames: see-site failed twice ("Error: Not attached to an active page"), so it was not retried (stop rule). desktop-stop8 and the footer probe were used instead.
  - easing/duration of JS-driven footer tweens: aperios ticker, bleibtgleich blur and clip, buzz physics, dirt line, hellohello slide-up, turion rise-ins. Framer/gsap set inline styles per frame, so no curve is exposed.
  - a license or terms text: none exists on the site (404s listed in a); /info has no ©)
  - the other style pages (typographic … bold): not part of this task
  - any code or repo (none offered)

## real-GPU capture (2026-11-03, Jose's PC, RTX 3080)
- same Chrome 156 + throwaway profile as the glass test (renderer "ANGLE (NVIDIA, NVIDIA GeForce RTX 3080 ... D3D11) / WebGL 2.0"), scrolled to the bottom of each site.
- dirt (https://dirtverse.co/): 1 canvas (1395x588 at y=4598 of a 5201 px page) now paints; a 64x32 sample has 414 distinct colors (box with SwiftShader: blank). Footer = an outlined chrome-glass "dirt" wordmark that refracts the page behind it (img/footer.design-gpu-dirt-bottom.jpg). page rAF at the bottom: 461 frames, 184.4 fps avg, max 6.5 ms.
- aperios (https://aperios-design.co.uk/): 10 canvases exist mid-page (y 2531 to 9979, none at the footer); the footer itself is plain DOM: big grey "aperios design" marquee wordmark on dark, wash-care labels (img/footer.design-gpu-aperios-bottom.jpg). rAF at the bottom 450 frames, 180.1 fps avg, max 7.3 ms. so aperios's WebGL is its work-gallery canvases, not the footer.
- still not captured: the WebGL internals (shader source), since see-site doesn't read scripts; the wordmark's refraction motion is visible only in the still, not as a clip.

library status: full except simile hidden game (one hover/click try, no new frame), digitalmetal scroll video (capture failed twice, values from probe + screenshot), JS-tween easings on aperios, bleibtgleich, buzz, dirt, hellohello, turion (inline-style only, not exposed); no license text exists. dirt WebGL now captured on the RTX 3080; aperios footer is plain DOM

read by Pixel, spot-checked by Athena 2026-11-03
