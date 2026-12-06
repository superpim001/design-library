# cta.gallery

## a) one line + license
- one line: "The Best Call-to-Action (CTA) Design Inspiration". A free, curated gallery of CTA sections from real sites, made by webestica (the sidebar has "Webflow and Framer templates by webestica").
- license: none. The footer says "All screenshots © of their respective owners." (/workspace/pxB/cta-home.html). Use it for reference only and don't reuse the screenshots. The linked sites' code belongs to them.

## b) how it's built
- the gallery is built in Framer: `<meta name="generator" content="Framer 1683339">` (/workspace/pxB/cta-home.html), with framerusercontent cdn and `motion.DYek0sJj.mjs`. The only CSS hover Athena's capture found was link color: `color` 0.4s `cubic-bezier(0.44, 0, 0.56, 1)` on `a.framer-text…` (/workspace/see-site/cta.gallery/notes.md). Entries are static screenshots, so the gallery shows no CTA motion.
- layout: a dark sidebar with an icon chip for each category and a purple-pink glow in the corner. A masonry grid of screenshots shows a logo and name under each, followed by "Load More".
- detail page: a desktop view and a mobile view in browser frames, then "View website", Category, Industry, Mode (light/dark) and "Related CTA's" (img/cta.gallery-plnty-detail.png).
- categories, each fetched from https://cta.gallery/categories/<slug>. Titles follow the pattern "Best CTA Designs for <X> | Call-to-Action Examples". Entry counts are unique /cta/ links in /workspace/pxB/cat-<slug>.html.

| category | entries | examples |
|---|---|---|
| Button | 276 | — |
| Call-to-Buy | 29 | bee, cleanshot, clickup, shopify, kinsta |
| Download | 39 | cursor, discord, sketch |
| Form | 40 | chilipiper, ideo, wrike, unicorn-studio |
| Modal / Pop-up | 28 | ramp, ray, teachable, thursdayboots |
| Navigation | 40 | baseten, framer, jitter, motion, x-ai |
| Newsletter | 81 | auth0, betterstack, finsweet, savvycal |
| Pricing / Subscription | 38 | mobbin, tines, webflow, savvycal |

- the real CTA motion lives on the linked sites. I captured 4 of them with see-site. The values below come from each capture's notes.md, in the "Hover/state transitions declared in CSS" and "Motion inventory" sections:
  - **plnty.app** (/workspace/see-site/pxB-cta-plnty): "Plnty · The agentic space for professional creators", "Page has: 3 canvas, 116 video". Motion library: Lottie. Main CTA "Request access".
    - `button.cta.pop-skin`: background 0.28s `cubic-bezier(0.33, 0, 0.2, 1)`
    - `img.cta-face`: scale 0.36s, same curve
    - `button.pill.pill-group`: background/color/transform 0.18s `cubic-bezier(0.16, 1, 0.3, 1)`
    - `img.landed-avatar`: transform 0.34s `cubic-bezier(0.34, 2.4, 0.64, 1)` (a strong overshoot)
    - `path.tile`: transform 0.22s `cubic-bezier(0.34, 1.9, 0.5, 1)` (x433)
    - loops: `marquee` 66000 ms linear, `logos-loop` 60000 ms, `maker-drift` 39000 ms
  - **tines.com** (/workspace/see-site/pxB-cta-tines): "Tines | The secure environment for AI agents, apps and automation", 6 canvas, 0 video, "none detected" for motion libraries.
    - filled button `span.Button-module…buttonInner.filled`: filter + background-color 0.1s ease
    - `buttonText`: opacity 0.1s ease
    - use-case tabs: flex-grow 0.3s `cubic-bezier(0.22, 1, 0.36, 1)`
    - togglePill: clip-path 0.28s, same curve
    - mascot: blink 4000 ms, floatZ 3000 ms, breathe 3800 ms
    - InteractiveCursor: spin 6000 ms
    - triangle: transform 0.3s `cubic-bezier(0.34, 1.56, 0.64, 1)`
  - **animos.app** (/workspace/see-site/pxB-cta-animos): "animos — Motion templates for design showcases", "0 canvas, 15 video", "none detected" for motion libraries.
    - pill links `a.rounded-full.px-3.5`: color/background/border 0.15s `cubic-bezier(0.4, 0, 0.2, 1)`
    - `span`: filter/opacity/transform 0.2s ease-out (x23)
    - section reveal `section.dt-section-reveal`: opacity 0.7s + transform 0.9s `cubic-bezier(0.22, 1, 0.36, 1)`
    - hero stagger `dt-stagger-item`: opacity/transform/filter 0.95s `cubic-bezier(0.16, 1, 0.3, 1)` with delays 0 / 0.07 / 0.095 / 0.14 / 0.19 / 0.285s
    - FAQ icon `span.dt-faq-icon`: rotate 0.2s ease
  - **augustus.com** (/workspace/see-site/pxB-cta-augustus): "Augustus // The Global Dollar Bank", "2 canvas, 2 video", motion libraries "Lenis, THREE" (smooth scroll + a 3D canvas).
    - CTA button `a.Link-module…button`: color + background-color 0.3s ease-out
    - CTA arrow `svg…arrow.icon`: transform 0.3s ease-in-out (x58)
    - icon container: color 0.3s ease-in-out
    - notch `span…notchWrapper`: width 0.3s ease-in-out
    - nav items: opacity 0.3s ease-in-out
    - divider lines: background-color 0.3s ease (x95)

## c) what was actually read
- seen:
  - home scroll on desktop and phone (/workspace/see-site/cta.gallery) and the click pass (cta.gallery-click)
  - home HTML (/workspace/pxB/cta-home.html)
  - all 8 category pages (/workspace/pxB/cat-*.html)
  - the plnty detail page (/workspace/pxB/cta-plnty.html, img/cta.gallery-plnty-detail.png)
  - the templates page
  - "CTA writing tips" in full (https://cta.gallery/cta-tips → /workspace/pxB/cta-tips.html)
  - the live sites behind 4 entries: plnty, tines, animos, augustus (see-site captures above)
- not seen:
  - the template contents inside Framer: "Use for FREE" opens a Framer remix, which needs a Framer account
  - the live CTAs of every other linked site: out of scope, sampled 4
  - industry filter pages: not opened one by one

## d) where the good stuff lives
- browse by goal: /categories/newsletter (81) and /categories/call-to-buy (29) are the most useful for piano coach signup and upgrade CTAs.
- the copy rules live on /cta-tips. Each rule has a bad/good table, e.g. "Highlight the Benefit … Submit → Get your free template", "Remove the Risk … Subscribe → Subscribe, cancel anytime", "Get started → Try it free, no credit card required", and "Keep It Short … Sign up to get your free PDF today → Get the free PDF".
- the motion is never on the gallery. You have to open "View website" and capture that site.

## e) surprises, paid/gated, how to see it, steal list, dates
- surprises:
  - the gallery itself has almost no motion (one 0.4s link color hover)
  - the sites it points to are motion-heavy: plnty has 116 videos and 433 tile pops
  - the counts are uneven: Button has 276 entries, while Modal / Pop-up has only 28
- paid/gated: nothing to browse is gated. There are ads ("Iconstica icon pack - 4000+ icons", "Bootstrap 5 templates") and an "Add your logo" slot. Templates are "Use for FREE", but remixing needs a Framer login.
- how to see it: open https://cta.gallery/categories/<slug> and click an entry for the desktop+mobile frames, then "View website". To get the real hover values, run see-site on the target site.
- steal list (3 to reuse):
  1. the tines button feel: a 0.1s ease background/filter change on the filled button, plus tabs that grow with flex-grow 0.3s `cubic-bezier(0.22, 1, 0.36, 1)`. It's quick and calm, a good fit for the piano coach "Start practice" button.
  2. the animos hero stagger: opacity+transform+blur filter at 0.95s `cubic-bezier(0.16, 1, 0.3, 1)`, with ~0.07–0.1s steps between headline, sub and CTA.
  3. the /cta-tips copy rules: first person ("Start my free trial"), benefit plus risk removal ("Try it free, no credit card required"), and a short label ("View plans"). Pair them with the "claim your handle" pattern (big headline over one dark input with an @ prefix) for piano coach "pick your first song".
- 1 not to copy: plnty's `cubic-bezier(0.34, 2.4, 0.64, 1)` avatar overshoot and 433 popping tiles. It's fun once, but too bouncy and busy for a practice app. Keep overshoot ≤ ~1.56 like the tines triangle.
- dates/stars: no dates or stars on the site. Read on 2026-11-03 (ET).

Framer check (2026-11-03): free Framer account made (superr@, passwordless email link, no card). Remixing the Kraftline template copied it into the workspace for free (project "Kraftline (copy)"; an auto-made "Shaggy Satisfaction" project also exists). Free-plan limits not read; template internals not inspected.
library status: full except: template internals not inspected beyond the remix

read by Pixel, spot-checked by Athena 2026-11-03
