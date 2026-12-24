# Hallmark Floor: banned-looks checklist for landing-page critiques (reference note, not a skill)

- Source: Nutlope/hallmark, https://github.com/Nutlope/hallmark , clone /workspace/reviews/bm61/repos/hallmark at commit 04977e1. Floor list from skills/hallmark/references/gates.md § 4 (39 Floor gates); judged notes from § 5.
- Licence: MIT.
- Jose, 2026-12-22, 2:43 PM ET, answering the #61 card: "Use Hallmark's banned-looks list as a checklist".
- Status: read-only checklist for critiques. Hallmark is not installed, and nothing here runs sloplint. Written by Athena, 2026-12-22.
- Use: when critiquing a landing page, walk the list and mark each line pass, fail, or n/a. A fail is a finding to list, not a change to make unasked. Our own rules and the brief win where they differ (see "Where it meets our rules").

## How Hallmark grades

- Floor: never waivable. Failing one is a FAIL and nothing ships. Four of them are Hallmark "house rules", stricter than the field: 54 eyebrow, 58 screen budget, 63 template punctuation, 67 tracked-caps label.
- Reflex: a default a model falls into; may be waived on the record. Finish: craft detail, answered, never blocking.
- The checklist below is the Floor only.

## Checklist (39 Floor gates)

### Colour and surface
- [ ] 2a No purple-to-blue, purple-to-pink or cyan-on-dark gradient anywhere, gradient text (`background-clip: text`) included. Fix: one anchor hue, solid ink.
- [ ] 7a No pure `#000` or `#fff` (or oklch 0% / 100%) as a colour outside the token block. Fix: tint toward the anchor hue.

### Type
- [ ] 38i No single italic word inside an otherwise roman heading. Fix: a line break, or set the whole head one way.
- [ ] 55a An uppercase display head that can wrap has line-height of at least 1.0 (1.02 to 1.08 recommended).
- [ ] 67 No tracked-caps label: a label, caption, table head, nav link, tag, chip or any text at 15px or under set uppercase or small caps, or letter-spaced past 0.03em. Allowed: a wordmark; a control on a page whose display is itself uppercase, tracked 0.04em or less. Fix: body face, a step smaller, sentence case, untracked.

### Structure and layout
- [ ] 4 No card inside a card.
- [ ] 6a Hero not sized in `vh`; use `dvh` or `svh`.
- [ ] 24a No raw padding, margin or gap length where a `--space-*` token exists.
- [ ] 34 No horizontal scroll at any width 320 to 1920; `overflow-x: clip` on `html` and `body`; no `100vw` widths.
- [ ] 44b At 1280 x 800, headline, lede, primary action and the visual's focal point are all visible without scrolling.
- [ ] 44d At 1920 x 1080 the container has a `max-width` (cap 1360 to 1520, centred), gutters of 120px or more, no extra grid columns, and the hero still fits.
- [ ] 50 Image-bearing grid tracks use `minmax(0, 1fr)`, not bare `1fr`; display heads have `overflow-wrap: break-word; min-width: 0`.
- [ ] 53 No CSS-only radio tabs at `position: absolute; top: 0` without a JS guard (the page jumps on each click).
- [ ] 56 No two `position: sticky; top: 0` elements (a section head sliding under the nav).
- [ ] 58 Screen budget: no more than about 80 words in any 900px window at 1440, and a hero has no more than two text blocks before its actions (headline, one sentence, actions).

### Chrome and copy
- [ ] 19 No copy tells: placeholder names (Jane Doe), startup clichés (Acme, Nexus), buzzwords (seamless, robust, empower, supercharge, elevate, effortless, unlock, unleash, next-generation, world-class, best-in-class, industry-leading, mission-critical, future-proof), the "Not a feature. A platform." cadence three or more times, "quietly trusted by", em or en dashes, filler openers ("Built for the modern team", "In today's landscape"), a stock second action beside the primary (Learn more, Get started, Book a demo).
- [ ] 20 The Hallmark stamp is in the first lines of the CSS. (Only applies to pages built with Hallmark; mark n/a for our own pages.)
- [ ] 46a No invented metric, testimonial, logo wall or case-study count.
- [ ] 47a No hand-drawn browser bar (traffic lights, URL pill) or OS window title bar. Use a real screenshot in a `<figure>`, or no chrome.
- [ ] 54 No eyebrow: short inert type before a heading that announces it, in any form (stacked, beside, pill, ordinal, category tag over a card, "TRUSTED BY" over logos). Allowed: figcaption, th, label, nav or tab label, byline or time, a unit after its figure, a real filename, a live status chip, one linked announcement. Test: delete the line; if nothing was lost but a name for what comes next, it was an eyebrow.
- [ ] 63 No template punctuation: meta strings joined with middle dots (A · B · C), an arrow glued to link or button text (Learn more →), decorative status dots before labels, "WORD - fragment" labels. Allowed: one dot in a byline, caption or live state; a marquee separator.
- [ ] 70 No fake send: no form or control that prints success ("Sent", "Reserved", "You're on the list") with no request behind it.

### Motion and interaction
- [ ] 10a No `transition: all`; no animating `width`, `height`, `top` or `left`. Use transform and opacity.
- [ ] 15 A focus ring does not fade in; it is instant.
- [ ] 17 Tooltip focus delay is not the hover delay: hover 800 to 1000ms, focus 0.
- [ ] 18 Auto-rotating content pauses on hover and focus, and has a visible pause control if it moves past 5 seconds.
- [ ] 26a Every interactive element has `:focus-visible`, with a ring at 3:1 or better against what it sits on; no outline removed with nothing in its place.
- [ ] 27 Every keyframe or transform transition has a `prefers-reduced-motion: reduce` fallback.
- [ ] 28a Autoplaying video is `muted` (with loop and playsinline); the LCP element is not `loading="lazy"`.
- [ ] 39a Input states hold: constant border width, focus ring from `outline` not `border`, input the same height as its adjacent button, disabled shown by more than opacity alone.
- [ ] 62 Nothing hidden at rest: no reveal that sets `opacity: 0` or `visibility: hidden` and waits for JavaScript, unless scoped under a `.js` class, self-running CSS, or `@starting-style`.

### Assets and access
- [ ] 30a No emoji standing in for an icon.
- [ ] 33 Every decorative svg, canvas or CSS-art element has `aria-hidden="true"` or a label.
- [ ] 76 No broken image; a library photo is credited on the page; no paid stock photo.
- [ ] 73 No text painted under another element (sticky and fixed chrome excepted).
- [ ] 40 Contrast: body text 4.5:1 (or APCA Lc 60); large text, icons, focus rings and field edges 3:1 (or Lc 45).
- [ ] 41 Button text is not within 5% L and 0.05 chroma of its fill; accent text has its paired ink; dark panels swap text colour; no grey text on a coloured surface.
- [ ] 48 No colour or `font-family` literal outside the token block.
- [ ] 49a No button label or primary nav link wraps at any width 320 to 1920.

## Related judged looks (not Floor, but useful in a critique)

- 38iii the accented word: one word in the accent colour, bold or on a highlighter band. Three themes carry it as a signature and stamp a waiver (below).
- 29 glow and wash: the bloom is the tell. Atmospheric earns two fixed blooms; elsewhere depth comes from lightness steps and offset shadows.
- 64 mono as costume (Reflex): monospace on labels when mono is not the theme's material.
- 65 the named look (Reflex): cream, high-contrast serif, terracotta.
- 66 decoration text (Reflex): rotated labels, scroll cues, version pills, mono-caps strips under the hero.

## Where some of Hallmark's own themes pull against its bans

Checked against the 50 theme files in skills/hallmark/references/themes/ (all read in full).

1. **Manifesto, Lumen, Riso: one accented word in the hero head** (judged clause 38iii). Manifesto: "one word on the whole page, inside the hero head" in the accent (stamps `waive 38iii`). Lumen: "the one accented word on the page, in the hero head only, always a verb" (stamps `waive 38iii`). Riso: "one focal word in the hero head prints in both drums" (stamps `waive 38iii`). gates.md § 5 names these three itself. 38iii is judged, not Floor, and each theme declares the waiver.
2. **Atelier: grain over its own texture budget.** atelier.md multiplies grain at opacity 0.16 over the air. texture.md § The budget caps page-wide grain at 0.08 (0.15 only inside one plate) and says the budget "binds every theme, whatever its file says". Not a Floor gate, but an internal conflict.
3. **Bloom: two warm blooms and a breathing ring.** bloom.md keeps "two warm blooms" on the ground and its primary's "ring breathes while the product listens". Genre is atmospheric, which judged clause 29 allows two fixed blooms, so this is allowed by the clause, but it is the glow look 29 calls the tell elsewhere. The breathing ring is an ambient loop.
4. **Ambient loops in several themes.** Atelier (a WebGL field "drifting upward"), Dose (window light "drifting over 90 s"), Dusk (hero photo "drifts 6% over 48 seconds", "the open dot breathes"), Refract (water and glass drifting), Ribbon ("one ambient canvas and one CSS loop at most"), Vantage (point cloud "turning slowly"). These are paused off screen and stilled under reduced motion. Floor 18 only covers auto-rotating content, so they do not break a Floor gate, but they are the idle motion our motion rules keep rare.
5. **Dose and Almanac: mono on labels.** Dose's material line names "DM Mono pharmacy labels", and its label is "DM Mono throughout". Almanac says "every turning point labelled in mono" on its chart, while its own Labels line says "Never mono". Reflex 64 (mono as costume) allows mono for figures and measurements, so chart labels of figures are fine; Dose's labels are product labels, which is close to the line.
6. **Uppercase controls on uppercase pages.** Werkstatt sets buttons in capitals ("following the display (the case gate 67 allows on an uppercase page)"), and Broadside uses "untracked capitals (legal under an uppercase display)". Both are inside 67's stated exception.
7. **Theme previews.** In an earlier check, all 50 theme preview .jpg files were looked at, and several showed small tracked or caps labels. At that size I could not tie them to named themes with certainty, so no theme is named for that here.

Not found: no theme file asks for an eyebrow, a tracked-caps label, or an italic word in a heading. The themes that mention italic limit it to running text.

## Where it meets our rules

- Overlaps our banned motion and look defaults (purple/blue gradients, glow, fade-and-slide-up) and frontend-design's tells (tracked-caps eyebrow, middle-dot meta strings).
- Stricter than us on eyebrows and tracked caps: it bans them outright as house rules. A brief that asks for them wins with us ("change only what he asked"; the brief wins).
- Gate 20 (Hallmark stamp) only applies to Hallmark builds.
