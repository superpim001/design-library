# scrolltide.co

## a) one line + license
a paid library of animated landing-page templates, components, shaders and sections, sold as prompt + code packs. Footer text: "A curated library of scroll-driven website prompts. Copy, paste, launch." Templates are shown publicly only as pre-recorded preview videos.
- license (https://www.scrolltide.co/terms, section "3. License — personal and client use only"):
  - "A paid plan grants you a limited, non-exclusive, non-transferable license to use the templates and prompts to build websites for your own personal projects … as part of paid client work."
  - it does not permit you to "Resell, redistribute, or sublicense any template or prompt — as a whole, in part, or modified — as its own product, template, theme, or prompt pack."
  - "Websites you build using a template — for yourself or a client — are yours (or your client's) to use, deploy, and monetize freely."
  - pricing page: "All sales are final — we don't offer refunds". Footer: "© 2026 Scrolltide. All rights reserved."
- public pricing (https://www.scrolltide.co/pricing, curl 2026-11-03), headline "One library. Pick your pace."; "Every template and full source code on any plan. The 3D collection is included with Yearly and Lifetime.":
  - Monthly: "Regular price $59 / Sale price $39", "Renews at $39 every month · cancel anytime", "Fair use: 10 premium templates copy / week"
  - Yearly: "$12 /mo", "Billed $144 yearly", "Unlimited prompts, access for a year"
  - Lifetime ("Most Popular"): "Regular price $449 / Sale price $299", "One-time payment · never expires, nothing recurs"
  - feature rows: "3D templates, components & scenes", "UI screens — full app dashboards & consoles", "Animated shader backgrounds — MP4, stills & code", "MCP for Claude, Cursor & Codex", "Every template in the core library", "Full source code included", "Personal & client use license", "New templates every week", "Priority support". The first four are "included with Yearly and Lifetime only".
  - social proof: "Join 13,500+ builders shipping cinematic sites. New prompts every Friday"
  - banner: "Early access Lifetime access — $299 one-time"

## b) how it's built
- site nav: Library, Components, Shaders, Sections, UI, MCP, eBook, Pricing, FAQ, Contact, Log in, Go Unlimited. Filters: Featured/Popular/Recent; All, Landing Page, Hero Section, Portfolio, Ecommerce, 3D Website, Background.
- site look: dark grid of video cards with tailwind-style classes (e.g. `div.transition-transform.duration-700`, `span.card-glow.z-[5]`)
- site motion (exact, from Chrome's Animation domain):
  - reveals: "WebAnimation `-`: duration 700 ms … easing `cubic-bezier(0.22, 1, 0.36, 1)`", with delays 0/50/100/200 ms (/workspace/see-site/st-home-precise/notes.md:183-188)
  - card zoom: "`transform, translate, scale, rotate` 0.7s `cubic-bezier(0.22, 1, 0.36, 1)`" (same file:193)
  - card glow: "`opacity` 0.35s `ease` … `span.card-glow.z-[5]`" (same file:194)
  - logo marquee: "CSSAnimation `marquee`: duration 32000 ms … `linear`, iterations infinite" (same file:181)
  - offer banner: "CSSAnimation `offer-in`: duration 280 ms" (same file:185)
  - spinning hover border: "CSSAnimation `border-spin`: duration 2400 ms … `linear`, iterations infinite … first at: hover:a[href*=valmora]" (/workspace/see-site/st-more-templates/notes.md:129)
  - preview modal: "WebAnimation `-`: duration 350 ms … `cubic-bezier(0.22, 1, 0.36, 1)` … first at: text:Fan Deck" (st-more-templates/notes.md:132)
- template mechanics, as stated on the public template pages (curl):
  - pouterby: "looks wherever your banana cursor goes … by searching a 190-frame look-around loop for the best-matching pose and travelling there the short way round"
  - scowlby: "a 97-frame sequence scrubbed on a canvas by pointer position, crossfaded between frames, idling into a look-around of its own when you stop"
- preview files are public mp4/webm on R2: `https://pub-1e5b4001b36b47e28e6a2fb775966a79.r2.dev/previews/<slug>.mp4`. The home html lists 214 distinct .mp4 previews.
- preview motion measured from frames I viewed (timestamps drawn on with ffmpeg; ffprobe for length, size and fps):
  - valmora (37.600 s, 1280x756, 30 fps, 5.85 MB):
    - cloth-covered car with "REDISCOVER the CLASSICS"; the camera pushes in from 0 to about 3.6 s
    - the cloth lifts off between 3.8 s and 4.0 s (5 fps strip: cloth at +2.0, car front bare at +2.2 from 1.8 s)
    - then "VALMORA ALBA GT", "EVERY LINE DRAWN ONCE." with numbered detail cards ("01 CRYSTAL HEADLAMPS", "03 QUILTED CABIN") at about 11-15 s
    - a dark "NUMBERS FROM ANOTHER TIME." speedometer whose needle and readout change between frames (1.9 at 16.9 s, 12 at 18.8 s, 6.1 at 26.3 s)
    - "1,400" stat; cream "VALMORA" footer at 22.6 s; back to the covered car at 35.7 s (loop)
    - strips: img/scrolltide.co-preview-valmora-37s-strip.jpg, img/scrolltide.co-preview-valmora-cloth-reveal.jpg
  - vesper (10.133 s, 1280x754, 30 fps):
    - hero "CABERNET SAUVIGNON", with the bottle tilted at 0 s and upright by 0.5 s
    - section changes about every 0.5 s in the preview: "RESERVE MMXVIII", stats card, "LONG FINISH", ink-splat stains appearing (2.0-2.5 s)
    - "NINE HUNDRED CASES" bottle lineup (3.0 s), "WINE SPEAKS. TABLES LISTEN." (3.5 s), "NINE NIGHTS OF PICKING" dark band (4.6 s), "THE ALLOCATION LIST" / "NOCTURNE" footer (5.1 s)
    - then reverses back up to "CABERNET SAUVIGNON" at 9.6 s
    - strip: img/scrolltide.co-preview-vesper-strip.jpg
  - pouterby (10.067 s, 1280x750, 30 fps): the monkey's head and eyes change pose in nearly every 0.5 s sample (left, right, up, frown, side-eye) while the layout stays static ("Follow the banana."); a small moon/banana cursor moves around the hero
  - scowlby (7.366 s, 1280x756, 30 fps): the puppy's head turns left, right and frontal across 0.37 s samples; the "SIT. STAY. JUDGE." layout is static
  - fabrica (25.200 s, 1280x756, 30 fps): one organ per section, about 5 s each: Heart 0-5 s, Brain 5-10 s, Lungs 10-17 s, Liver 17.6-25 s. The 3D organ rotates and zooms in; the liver zooms to a close-up at 22.7 s. The left list highlights the current organ.
  - fan-deck-v1 (12.967 s, 1658x876, 30 fps): a 5-card fan on black. The front card changes about every 0.65 s sample as the deck cycles; at 5.2-5.8 s the fan collapses to 3 cards, then spreads again.

## c) what was actually read
- pages (curl): /pricing (full text), /terms (license section), /templates/pouterby, /templates/scowlby (description text), home html (preview urls)
- earlier see-site captures (motion inventory): /workspace/see-site/scrolltide.co, st-home-precise, st-pouterby-test, st-scowlby-test, st-more-templates
- preview mp4s downloaded from the public R2 links (no account) and viewed as timed strips with Read: valmora (plus a 5 fps reveal strip), vesper, pouterby, scowlby, fabrica, fan-deck-v1. Only those 6 of the 214.

## d) where the good stuff lives
- https://www.scrolltide.co/pricing (plans), /terms §3 (license)
- the public previews: `…r2.dev/previews/valmora.mp4`, `vesper.mp4`, `fan-deck-v1.mp4`
- house motion tokens: st-home-precise/notes.md:181-194

## e) surprises, how to see it, steal list
- paid/gated: every prompt and all code is behind a plan ("Unlock with Yearly or Lifetime" in the fan deck modal). Log in, Go Unlimited and checkout were not pressed.
- surprise: Monthly has a fair-use cap ("10 premium templates copy / week") and the 3D/UI/shader/MCP sets are Yearly/Lifetime only. No refunds, renewals included.
- GPU: the previews are plain h264 video, so no GPU is needed to view them. Live templates were not run (paid). Home had rAF 16-35 in software (earlier pass).
- how to see it: live site https://www.scrolltide.co (cards play their previews on hover); the strips are in img/
- date: the footer says © 2026; no repo, no stars
- steal (for piano coach / jose's sites):
  1. the house easing `cubic-bezier(0.22, 1, 0.36, 1)` at 700 ms for reveals, staggered 50 ms
  2. the hover-to-play video card (poster to video, 0.7 s zoom, 0.35 s glow, 2.4 s spinning conic border)
  3. a mascot that follows the cursor via a pre-rendered frame scrub (scowlby's 97 frames crossfaded), e.g. a little piano mascot watching the pointer
- don't copy: the template designs, prompts or preview footage themselves (license §3 bans redistribution; we have no plan anyway). Also skip valmora's 5.85 MB, 37 s video-as-page approach for mobile.

## seen / not seen
- seen: only what is listed in c)
- not seen:
  - any prompt, code or repo (paywalled)
  - live interactive templates (paid; only the pre-recorded previews)
  - the other 208 preview videos
  - checkout, MCP and eBook contents (gated)
  - sound (previews were viewed as frames only)

library status: full except: template code/prompts not seen (paywalled); live templates not run, previews only

read by Pixel, spot-checked by Athena 2026-11-03
