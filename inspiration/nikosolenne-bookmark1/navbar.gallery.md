# navbar.gallery

## a) one line + license
a free curated gallery of real website navbars ("Sponsored by Mobbin", home html). Each entry has a desktop view, a mobile view, a "Visit Website" link and tags.
- license: none published. The home html (curl, 2026-11-03) has no ©, "license" or "terms" text, and its links are only type/blog/browse/external. /terms, /terms-of-service, /privacy, /license, /legal, /about and /info all return 404 (curl, 2026-11-03). The gallery shows screenshots of other companies' sites, so treat every item as reference only; nothing is offered for reuse.

## b) how it's built
- stack: webflow (cdn.prod.website-files.com), gsap from cdnjs (`gsap/3.11.4/gsap.min.js` in the home html), one .lottie file, behind cloudflare
- load motion: "WebAnimation `-`: duration 300 ms, delay 0 ms, easing `ease` … (x39, first at: load)" (/workspace/see-site/navbar.gallery/notes.md:107)
- hover transitions (same notes.md:110-120):
  - "`color, box-shadow, background-color` 0.2s, 0.1s, 0.2s `ease…` (x17, e.g. `a.navbar_link.w-inline-block`)"
  - "`transform, background-color, box-shadow` 0.3s, 0.2s, 0.2s `cubic-bezier(0.455, 0.03, 0.515, 0.955)…` (e.g. `div.button`)"
  - "`all` 0.4s `ease` (e.g. `img.ad-block-image`)"
- correction to the earlier "26 looping videos" claim: the home html has 13 `<video>` tags, all `src=""` with class `video w-condition-invisible` (e.g. `<video src="" loop="" muted="" … thumbnail="https://cdn.navbar.gallery/Screenshot%202026-06-06%20at%2019.49.17.avif" class="video w-condition-invisible">`). see-site counted 26 (desktop + phone) and logged "video ``: 0 s … 0 px wide" (notes.md:123). So the home cards are .avif screenshots, not playing videos.
- detail-modal motion (gsap, /workspace/see-site/pxA-nb-src/nbhome.html:886-887): "tl.from(lightbox, { opacity: 0, duration: 0.2 }); tl.from(lightboxModal, { y: '5em', duration: 0.2 }, '<');". The overlay fades in over 0.2 s while the modal rises 5em, also 0.2 s and at the same time; the body is set to overflow hidden.
- look: dark ui with a fixed left sidebar of colored category icons and a mobbin ad card. The main column stacks large screenshot cards of each navbar opened (img/navbar.gallery-orchid-detail.png).
- categories, with page titles (curl of each /type/ page):
  - static: "Best Fixed/Static Top Navbar Examples"
  - dropdowns: "100+ Best Examples of Dropdown Menu Designs" (h1 "Best Dropdown/Fly-out Menu Navbar Examples")
  - mega-menu: "75+ Best Examples"
  - side-bar: "25+ … SideBar Menu Designs"
  - search-bar: "10+ … Search Bar Designs"
  - announcement: "15+ … Announcement Bar Designs"
  - full-screen: "25+ … Full Screen Menu Navigation Designs"
  - breadcrumbs: "10+ … Breadcrumb Navigation Trail Designs"
- the one real loop video found on the 8 type pages is on /type/full-screen, entry "thonik" (/navbar/thonik): `https://cdn.navbar.gallery/nnavbar%20(1).mp4`. ffprobe: h264, 1280x724, 60 fps, 7.367 s. Frames read from strips (img/navbar.gallery-thonik-loop-strip.jpg, 2 fps, timestamps drawn on):
  - 0.0-1.0 s: hero photo, outlined type, a small black/white concentric-ring (target) menu button
  - open: black rectangular bars shuffle/wipe at about 1.3-1.7 s; the full-screen concentric-ring menu (work / stories / about / contact / home, × in the center) appears at about 1.8 s, overshoots larger at about 1.9 s, and settles by about 2.0-2.1 s. So the open takes about 0.8 s, measured from 10 fps frames.
  - menu open, about 2.0-6.0 s: the backgrounds behind the rings cycle (thumbnails, gray, black, red concentric stripes)
  - close: the rings collapse to the small target at about 6.5 s; red pill/blue shapes show at 6.6-6.7 s; the page (city photo, "M+") is back by about 6.8 s. So the close takes about 0.3-0.4 s.
- blog (https://www.navbar.gallery/blog, public, h1 "Blog"). All 11 posts were read in full. The text is in /workspace/see-site/pxA-nb-src/blog/<slug>.txt, and each line below gives the slug, the word count and the first date on the page:
  1. best-dropdown-navigation-bar-designs (2748 words, Mar 7, 2026). Its motion rules:
     - "a 100 to 150ms open delay prevents accidental triggers" (:58)
     - "A simple fade-in combined with a subtle downward translate of 4 to 6px … Duration should be between 120ms and 180ms" (:64)
     - "Pressing Escape should close the panel and return focus to the trigger" (:74)
     - it also describes a "safe triangle" (:58, :83)
  2. best-mega-menu-navigation-designs (2979 words, Mar 7, 2026):
     - "subtle upward translate (2-4px)" (:65)
     - "longer than 200ms starts to feel sluggish" (:66)
     - "transition: opacity 150ms ease, transform 150ms ease on the panel element paired with a visibility toggle" (:67)
     - keyboard: open on Enter (:74)
     - mobile: hamburger plus accordion (:79)
  3. best-mobile-navigation-bar-designs (1077 words, Sep 19, 2024): hamburger, bottom bar and tab bar. Bottom bar: "Limit the number of items to four or five" (:22-23).
  4. best-side-bar-navigation-menu-design-examples (1232 words, Mar 7, 2026): Swag App, FC88, Sana AI, Supabase, Buttery, Raw Materials, Robin Spielmann, Paul Hanaoka (:20-37). Its FAQ: "between 200px to 300px" width (:44).
  5. best-static-navigation-bar-designs (3338 words, Mar 14, 2026):
     - examples: Factory, Pebble, Droppable, Jordan Gilroy, Nitta Studio, Atoll Digital, Eisner and Co, Lassco, Ribbit (:15-55)
     - "Static navbars work best when … five or fewer primary destinations" (:6-8)
     - a section "Sticky vs. static: make the decision deliberately" (:74)
  6. best-webflow-navigation-bar-cloneables (920 words, Mar 7, 2026): 10 cloneables, including "GSAP ScrollTrigger Navbar": "The logo seamlessly transitions from the hero section to the navbar as you scroll" (:3-5). Also Stripe mega menu, Liquid Links, Magnetic Mega Menu Hover and Bento Cards full screen (:13-41).
  7. breadcrumb-navigation (1191 words, Sep 24, 2024): hierarchy, attribute and history types (Dovetail, Nordstrom, Adidas; :16-22). SEO via structured data (:37-39).
  8. how-to-change-navbar-color-on-scroll (894 words, May 09, 2025). This is the only code post (GSAP):
     - `gsap.defaults({ ease: "power2.out", duration: 0.5 })` (:30)
     - `backgroundColor: "rgba(0,0,0,0.8)" … start: "top top+=50", toggleActions: "play reverse play reverse"` (:32)
     - variant: `duration: 0.4, ease: "power1.inOut"`, start "top top+=80" (:34)
     - scrubbed: `scrub: 0.3`, start 50, end 200 (:36)
     - `gsap.matchMedia()` at 768px with "#111" and `scrub: 0.5` (:38)
  9. sidebar-navigation (604 words, Mar 7, 2026): "Vertical Orientation", "Scalability … expandable menu options like accordions" (:9-11). Examples: Buttery, Raw Materials, Robin Spielmann.
  10. website-navigation-bars-types (1048 words, Sep 18, 2024): 8 types. Static nav "requires no interaction to reveal options" (:3-6).
  11. what-is-a-mega-menu (909 words, Mar 7, 2026): "recommended to use solely CSS for handling the navbar" (:31-32). Examples: Outerbase, Customer.io, Plants to the Rescue (:35-40).

### 4 more detail pages, opened live (one per category, beyond orchid)
- Fields come from the detail html in /workspace/see-site/pxA-nb-src/nbd-*.html.
- The "Built with Webflow" and "Built with Framer" badges are both in each page's html (Webflow conditional), so which one applies is unverified.
- No `<video>` tags on these pages.
- The motion values come from /workspace/pixel-bm1/pxA-nav-probe.mjs (hovers the first 5 nav items; frames at +0/80/160/300/600/1000 ms) and see-site click captures.
- Frames: img/navbar.gallery-pxA-live-nav-motion-strips.jpg (rows: cloudflare, bigdirty, greptile).
1. **cloudflare** (/navbar/cloudflare; Mega Menu, SaaS; submitted by Christina Liubynska). Live https://www.cloudflare.com/, /workspace/see-site/pxA-nb-cloudflare/nav-probe.json.
   - The hover pill `div.absolute.top-0.box-border` slides between items with `left` and `width` 300 ms `cubic-bezier(0.19, 1, 0.22, 1)`, plus opacity 300 ms on the same curve.
   - Links: `filter` 200 ms on the same curve.
   - Panel and overlay are Web Animations: `div.fixed.inset-0.z-40` opacity 200 ms ease-out, `div.origin-top` 100 ms ease-out, `div.w-full.min-w-0.shrink-0` 150 ms ease-out.
   - Frames: the Products mega panel is fully open by +80 ms; hovering Solutions swaps to a smaller panel.
2. **greptile** (/navbar/greptile; Dropdown, AI). Live https://www.greptile.com/, /workspace/see-site/pxA-nb-greptile-click/notes.md.
   - Hovering a nav item turns its background green: `background-color` and `color` 150 ms `cubic-bezier(0.4, 0, 0.2, 1)`.
   - Clicking FEATURES opens a panel with `opacity`, `visibility` and `transform` 200 ms `cubic-bezier(0.4, 0, 0.2, 1)`, `min-height` 700 ms `cubic-bezier(0, 0, 0.2, 1)`, and a chevron `transform` 150 ms.
   - Frames: the panel is in by about 2.46 s in the clip; capture at 11 fps, so ±0.1 s.
   - Also "CSSAnimation `lizard-glow`: duration 6000 ms … infinite" on `div.absolute.bottom-0.right-0`.
3. **bigdirty** (/navbar/big-dirty-agency; Side Bar). This replaced aveon (/navbar/aveon; Side Bar, Framer Template, Muhammad Talha), whose live site shows only the logo and "BROOKLYN - NEW YORK" at 1440 px with no sidebar (pxA-nb-aveon-see).
   - Live https://www.bigdirty.agency/, /workspace/see-site/pxA-nb-bigdirty-click/notes.md:34-48.
   - Clicking the heart menu button `div.heart-button.w-nav-button` slides a dark panel `nav.nav-menu-2.w-nav-menu` in from the right: "`all, transform` 0s, 0.4s `ease, ease`".
   - The links grow in with "CSSTransition `font-size`: duration 200 ms … easing `ease`" (x28) and `line-height` 200 ms.
   - Frames: the first change is at 1.94 s and the panel covers the view by 2.12 s; the links "BIGDIRTY.AGENCY / PROCESS / PRICING / CAPABILITIES" are settled by 2.46 s.
4. **daytona** (/navbar/daytona; static with an announcement bar). This replaced arc (/navbar/arc; Static, SaaS), because https://arc.net now reads "A farewell to Arc / Arc is sunsetting on December 22, 2026" and has no nav (pxA-nb-arc-see/desktop-stop1.png).
   - Live https://www.daytona.io/, /workspace/see-site/pxA-nb-daytona/nav-probe.json. Framer `nav.framer-D8NZI…`.
   - Hover swaps the item to the Framer hover variant class `framer-1904hah`, and the text color becomes `rgb(46, 204, 113)`.
   - Duration/easing: unverified (Framer JS). The frames at +0…1000 ms show no visible change at strip scale.
   - `div.framer-1trq3nw[data-framer-name=item]` mutates continuously: a ticker, not hover.

## c) what was actually read
- home (see-site scroll, desktop + phone, and the curl html)
- detail https://www.navbar.gallery/navbar/orchid (see-site click)
- the 8 /type/ pages (curl: title, h1, video tags)
- /blog index and all 11 post bodies (curl → /workspace/see-site/pxA-nb-src/blog/*.html, *.txt)
- 404 checks: /terms, /terms-of-service, /privacy, /license, /legal, /about, /info
- 4 more detail pages (curl /navbar/cloudflare, greptile, aveon, arc, big-dirty-agency, daytona) and their live sites:
  - nav probes: pxA-nb-cloudflare, pxA-nb-greptile, pxA-nb-daytona
  - click captures: pxA-nb-greptile-click, pxA-nb-bigdirty-click
  - see-site: pxA-nb-aveon-see, pxA-nb-arc-see
- the thonik mp4: 2 fps full strip, plus 10 fps strips of 1.0-2.1 s and 6.0-7.1 s, all viewed with Read
- captures: /workspace/see-site/navbar.gallery, navbar.gallery-click

## d) where the good stuff lives
- https://www.navbar.gallery/type/full-screen (thonik, the only real motion clip found) and /type/mega-menu, /type/dropdowns (the largest sets)
- https://www.navbar.gallery/blog/how-to-change-navbar-color-on-scroll (the only code post: GSAP ScrollTrigger color change) and /blog/best-dropdown-navigation-bar-designs, /blog/best-mega-menu-navigation-designs (concrete timing rules)
- detail tags: "Navbar Type", "Website Type", "Built with" (Webflow/Framer), Designed by, Submitted by

## e) surprises, how to see it, steal list
- paid/gated: nothing gated, free to browse. The ads go to mobbin (paid, external), "Subscribe" leads to a substack newsletter, and /submit returns a 404.
- surprise: the "videos" on home are empty, hidden Webflow conditional elements (see b)
- surprise: of the 4 extra live sites, arc.net is sunsetting (no nav), and aveon's sidebar isn't visible at desktop width. The gallery's screenshots outlive the live navs.
- no GPU needed. Live: https://www.navbar.gallery. Screenshots: img/navbar.gallery-orchid-detail.png, img/navbar.gallery-thonik-loop-strip.jpg, img/navbar.gallery-pxA-live-nav-motion-strips.jpg
- date/stars: n/a (no repo). The blog titles say "2026".
- steal (for piano coach / jose's sites):
  1. orchid-style dropdown: a white panel with a 3x2 grid of use-case tiles (icon, title, one line), e.g. a "lessons for: beginners / kids / adults / teachers" menu
  2. an announcement bar above the nav (one line plus a link) for a new feature
  3. a cloudflare-style sliding hover pill: `left, width 300ms cubic-bezier(0.19, 1, 0.22, 1)`, with the panel faded in at 200 ms ease-out. This matches the blog's own rule of 120-180 ms and a 4-6px translate for dropdowns.
  4. the full-screen open feel from thonik: a short wipe, then the menu with a slight scale overshoot (open about 0.8 s, close faster at about 0.3-0.4 s)
- don't copy: thonik's concentric-ring menu itself. It is that studio's signature, and the rotating background imagery behind the menu hurts readability.

## seen / not seen
- seen: exactly what is listed in c)
- not seen:
  - any code beyond the blog's GSAP snippets: the gallery offers none
  - a license or terms text: none exists (all the paths in a) return 404; the home has no ©)
  - the submit flow: 404
  - which "Built with" badge applies on each detail page (both are in the html as Webflow conditionals)
  - daytona's hover duration/easing: Framer JS, not exposed
  - live navs for arc (site sunset) and aveon (no sidebar rendered at 1440 px): replaced by daytona and bigdirty as stated in b)

library status: full except: daytona hover duration/easing (Framer JS, not exposed); which "Built with" badge applies per detail page (both in html as conditionals); no license/terms text exists on navbar.gallery

read by Pixel, spot-checked by Athena 2026-11-03
