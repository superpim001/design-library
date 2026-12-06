# supahero.io

## a) one line + license
- one line:
  - title "Supahero - Website hero section library"
  - meta description "A handpicked library of stunning website hero sections designed to captivate and engage."
  - banner "supahero is now part of screensdesign 🎉 the biggest UX app library in the world." (https://supahero.io)
- license: none published. The site shows screenshots of other companies' sites. No code is offered and no repo is linked. Footer: "© 2026 Supahero.io - All rights reserved." So treat the shots as reference only: no reuse of the images or of the third-party designs. (No terms page exists in the footer links: "Pages Home Tools Templates Pricing Submit Contact".)

## b) how it's built
- stack: next.js (`_next/static`), images on cloudflare r2 (`https://pub-26e6aa63ed7942ecb7e9dbc72f09f164.r2.dev/heroes/<slug>.webp`), tailwind classes. Athena's capture says "Motion libraries / sources seen: none detected".
- grid card (home HTML, x573 each):
  - card `group block rounded-[10px] overflow-hidden border border-black/10 relative`
  - image `w-full aspect-[16/10] object-cover object-top transition-transform duration-500 ease-out group-hover:scale-105`
  - shade `bg-gradient-to-t from-black/80 to-transparent opacity-0 group-hover:opacity-30 transition-opacity duration-500`
  - label `text-white text-sm tracking-wide opacity-0 group-hover:opacity-100 group-hover:bottom-4 transition-all duration-500` (the label slides up from bottom-2 to bottom-4 and fades in)
- header: `sticky top-0 z-50 transition-all duration-300`. Its transitions measure "300 ms … `cubic-bezier(0.4, 0, 0.2, 1)`" on padding, border, radius and similar (/workspace/see-site/supahero.io/notes.md Motion inventory).
- detail page (e.g. https://supahero.io/hero/zed): "Back Zed Zed is a next-generation code editor designed for high-performance collaboration with humans and AI. November 3, 2024 Visit Website →", plus one big image.
- **hero "videos" are static images.** None of the 77 detail pages (slugs in /workspace/pxB/sh-slugs.txt) has a `<video>`, .mp4 or .webm in its HTML. 75 use `heroes/<slug>.webp` and 2 use .png (dialweb, monolith-studio). On zed, the play button is baked into `heroes/zed.webp`.
- see-site watch:3000 on zed reports "29 tiles … source 1 frames, 0 fps measured" and "(no new frame)" on every tile (img/supahero.io-zed-static-strip.jpg).
- look: white, clean, 2-up grid of 16:10 shots. Heroes range from bold 3d ("3D. Motion. Web."), loud type (Exat, ALINA, DECK DOCTORS) and dark saas glow to playful illustration (img/supahero.io-home.png).

## c) what was actually read
- https://supahero.io (HTML + Athena's see-site /workspace/see-site/supahero.io and supahero-click)
- https://supahero.io/pricing (curl)
- https://supahero.io/tools (see-site pxB-sh-tools + curl)
- 77 /hero/<slug> pages' HTML (curl): zed and lando-norris in full, the rest checked for media tags
- see-site pxB-sh-zed (watch 3000 ms)
- https://screensdesign.com (see-site pxB-sh-screensdesign, linked from the banner as `https://screensdesign.com?utm_source=supahero…`)

## d) where the good stuff lives
- the home grid (573 hero cards) and each /hero/<slug> page's big screenshot with "Visit Website →". The live site is where the real motion is.
- /tools: title "Useful Tools - Supahero", h1 "Useful tools", blurb "Discover the best and most useful tools for design, development, marketing, productivity, and more." It actually lists the same hero entries (Anubi, Womp, Naya Studio, TELEMETRY, TapRefer, KARO … Liveblocks, bmw), and all 573 links are `/hero/` pages. So it is not a separate tools directory.
- screensdesign.com (public home):
  - h1 "2,913 apps in the top charts. Ask them anything."
  - h2s "WORKS WITH YOUR AI AGENT", "Let your AI agent learn from apps that make millions.", "Ask your agent. See the real screens.", "Others show onboarding. We record everything.", "Loved by the people who build apps", "Browse the directory"
  - h3 "This app paywall made $73,800 last month"
  - nav: Library, MCP, Login; footer: Pricing, Developers, Articles, App Store Screenshots
  - motion: `sd-compare-rise` "duration 420 ms, delay 0/60/120/180/240 ms … keyframes cubic-bezier(0.2, 0.8, 0.2, 1)", `app-icon-field-bob` "4600–7300 ms … infinite … ease-in-out", `split-create-marquee` "66000 ms … linear … infinite", and video `mcp-loop.mp4` "loop=True, autoplay=True"

## e) surprises, paid/gated, how to see it, steal list, dates
- paid or gated: browsing is free. Paid items are advertising only (/pricing): "Featured Badge $79 / 30 days", "Premium Spot $149 / 30 days", "Featured Spot $279 / 30 days". screensdesign's library is behind "Login" (not opened).
- surprises: the "videos" are screenshots with a painted play button, and "Tools" is the hero list again.
- how to see it: any browser. Click "Visit Website →" to see real motion on the source site.
- dates: zed was added "November 3, 2024". No repo, so no stars.
- steal (piano coach / jose's sites):
  1. the gallery card hover: image `scale-105` 500 ms ease-out + gradient shade to 30% + label fades in and slides from bottom-2 to bottom-4. Pure tailwind, easy for any gallery.
  2. the zed hero layout: serif blue headline centered over a faint grid, two buttons, 3 feature columns, then a big product shot right under the fold. For piano coach, show the app screen under the headline.
  3. screensdesign's staggered `sd-compare-rise` (420 ms, 60 ms steps, cubic-bezier(0.2,0.8,0.2,1)) for list entrances
  - don't copy: the painted-on play button. A fake play control on a still image misleads users. Use a real muted autoplay loop or no button.

### seen / not seen
- seen:
  - home scroll (desktop and phone), the zed (plus 3 s watch) and lando norris detail pages
  - media tags on all 77 detail pages
  - /pricing, /templates and /tools text
  - screensdesign.com public home (desktop and phone, motion inventory)
- not seen:
  - any hero video playing: there are none (no video element on any detail page; zed watch = 0 fps)
  - code: none offered, no repo linked
  - the screensdesign library and app: behind "Login"
  - screensdesign /pricing and /mcp pages: not opened (only the home was in scope)
- captures:
  - Athena's: /workspace/see-site/supahero.io, supahero-click
  - this pass: pxB-sh-zed, pxB-sh-tools, pxB-sh-screensdesign
- img: img/supahero.io-home.png, img/supahero.io-zed-detail.png, img/supahero.io-zed-static-strip.jpg

library status: full

read by Pixel, spot-checked by Athena 2026-11-03
