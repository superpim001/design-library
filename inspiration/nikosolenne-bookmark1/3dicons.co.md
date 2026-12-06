# 3dicons.co

## a) one line + license
- one line: "Beautifully Crafted open source & premium 3D Icons. More than 1500+ hand made Open Source, Free & Premium 3d icons renders for ready to use." by vijay verma (@realvjy), overlayz studio, made in blender. (footer on /pro: "© 2021 - 2026 Overlayz Studio")
- license:
  - SPDX **CC0-1.0**: github.com/realvjy/3dicons (API `license.spdx_id`). The LICENSE file on the `develop` branch starts "CC0 1.0 Universal / Statement of Purpose".
  - faq: "The current version of 3dicons is under CC0 - Creative Commons License. Which you can use on any personal or commercial projects without any attribution required."
  - about: "It has been released under a Creative Commons CC0 license initially, and hence the initial version is free to use for personal and commercial projects, as well as copying, editing, remixing, sharing, and redrawing."
  - each icon page has its own field, e.g. https://3dicons.co (rocket): "LICENSE CC0 Downloads 2.41M COLLECTION". Check this field per icon.
  - gumroad V1 listing: "This file has been released 3dicons v1 as CC0".
  - what it allows: personal and commercial use, editing and redistribution, with no attribution.
  - the figma plugin is separate: github.com/realvjy/3dicons-figma is **MIT**.
  - the pro editor is a paid product. Its material and export terms: unverified (not read).

## b) how it's built
- stack (from the rocket page HTML and headers):
  - next.js: 51 `_next/static` refs
  - `server: Vercel` and `x-vercel-cache: HIT` from `curl -I https://3dicons.co`
  - mantine ui: 862 "mantine" refs
  - images from supabase storage: `supabase.co/storage/v1/object/public/size…`
  - umami analytics: `umami.is/script.js`
- the old repo github.com/realvjy/3dicons is the v1 gatsby site, not the current app.
- download menu, read from code (https://3dicons.co/_next/static/chunks/7307-f25bef61dec52bfd.js, one minified line):
  - Mantine Menu `trigger:"click-hover"`, button `className:"primary download-button"`
  - items, in order:
    - `"Download current"`
    - label `"Angle"` → `N.Lr.map(...children:[e," all"])` = "iso all", "dynamic all", "front all"
    - divider
    - label `"3d"` → `N.JD.map(...children:[".",e])` = ".fbx", ".blend"
    - `"Download All"`
  - a size Select maps the size list to `e+"x"+e`, with default "500"
- constants (https://3dicons.co/_next/static/chunks/5081-f6531947c2a98b8b.js):
  - `["iso","dynamic","front"]` (angles)
  - `["color","clay","gradient","premium"]` (styles)
  - `["fbx","blend"]` (3d formats)
  - `c=["100","200","400","500","2400"]` (download sizes)
  - `["20","60","100","200","400","500"]` (preview sizes)
  - gumroad link `https://s.vjy.me/3dicons-v1-gum`, figma links `https://bit.ly/3dicons-figma` and `https://bit.ly/3dicons-v1`
- download api (https://3dicons.co/_next/static/chunks/6069-da958fde5ba04594.js): `/api/icon/download/<id>?copy=&type=&size=`, default size "500".
- formats, then:
  - png per icon in 100/200/400/500/2400 px
  - per-angle "all" bundles
  - .fbx and .blend 3d files
  - "Download All"
  - /pro says free = "PNG exports up to 800px". That is the editor's export cap, not the library's 2400 size. How the two caps relate is unverified.
- look: white page, rounded cards, a rainbow-gradient "3DICONS PRO" banner, glossy soft 3d renders, black pill cta (see img/3dicons.co-rocket-detail.png)
- motion (Athena's capture /workspace/see-site/3dicons.co/notes.md, Motion inventory):
  - "CSSAnimation `Loader_panel__fdDaV`: duration 2200 ms … easing `linear`, iterations infinite … keyframes 0% / 20% / 40% / 60% / 80% / 100% (x108)" (the image skeletons)
  - font-size and padding transitions at "200 ms … `ease`"
  - "Motion libraries / sources seen: none detected"

## c) what was actually read
- https://3dicons.co (home), the rocket icon page, /about, /pro (HTML via curl, plus see-site /workspace/see-site/pxB-3d-pro with step `text:Monthly`), /figma
- JS chunks 7307-f25bef61dec52bfd.js, 5081-f6531947c2a98b8b.js and 6069-da958fde5ba04594.js (local copies in /workspace/pxB/3djs/)
- https://realvjy.gumroad.com/l/3dicons-v1 (public listing HTML; `s.vjy.me/3dicons-v1-gum` 302s there)
- github API for realvjy/3dicons and realvjy/3dicons-figma; LICENSE on `develop`
- redirects:
  - `bit.ly/3dicons-figma` → figma.com/community/plugin/1107546399747513238/3dicons
  - `bit.ly/3dicons-v1` → figma.com/community/file/1030350068466019692/3dicons---Open-source-3D-icon-library (403 to curl)
- earlier captures: /workspace/see-site/3dicons.co and 3dicons-click

## d) where the good stuff lives
- icons: each icon page, in 4 styles × 3 angles. Download sizes go up to 2400 px, plus .fbx/.blend.
- bulk:
  - gumroad V1: "$7" (price_cents 700). Summary "PNG, Blender, .fbx file". Body: "1440+ Rendered PNG files that contain - 120+ icons 4 colors style (including clay white) 3 camera angles 2400 x 2400 px image Blender file"
  - the gumroad note: "Because of Server issue all download is limited. Every icon can FREE download from website. If want to download all at once right now please pay $7 or more to bypass the limit"
  - the about page's "rough master blender files" link goes to the same gumroad listing, so it's still online as the $7 bundle.
- figma (/figma): "Seamlessly integrate 3dicons into your designs using our Figma plugin… Install plugin | Get Figma file | Open source… source code for this plugin on github"
- pro editor materials (/pro): "Gold Chrome Copper Ceramic Clear glass Aqua glass Plastic Clay Amber …". You can "upload FBX, GLB or self-contained GLTF".

## e) surprises, paid/gated, how to see it, steal list, dates
- paid or gated:
  - library: free, no login. The rocket page shows copy/download with no wall. /pro faq: "Yes. The icon library remains free to browse and download."
  - pro tiers (/pro):
    - Free "$0 … PNG exports up to 800px Essential materials & Looks"
    - Monthly "$7 / monthly" (seen after clicking the Monthly toggle; img/3dicons.co-pro-monthly.png), button "Get Monthly Pro"
    - Lifetime "$99 one time … PNG exports up to 4096px Premium materials & textures Upload your own textures Comic, Riso, Sketch & Holographic Looks"
    - "Secure payment with Lemon Squeezy"
  - gumroad V1 zip: $7, "4.8" from 20 ratings, sales_count 1274
- how to see it: any browser, nothing gpu-heavy on the library. The editor app (app.3dicons.co) needs an account.
- footer stats (/pro): "1400+ renders | 200 icons | 10m+ downloads"
- dates and stars:
  - realvjy/3dicons: 65★, pushed 2024-12-22 09:24 ET, default branch develop
  - realvjy/3dicons-figma: MIT, 60★, pushed 2024-12-20 16:04 ET
- steal (piano coach / jose's sites):
  1. CC0 3d icons for empty states and badges (trophy, medal, target, calendar, tick). Pick one style (clay or color) and one angle for consistency. Use the 500 or 2400 png.
  2. the detail layout: big preview, swatches for style, angle toggles and a copy/download split, as a pattern for a "pick your instrument skin" ui
  3. the 2200 ms linear skeleton loader on image cards, and collection cards with big numbers (21 icons, 230+ renders)
  - don't copy: don't ship pro-editor renders or premium materials as if they were CC0. Only library icons marked "LICENSE CC0" are free.

### seen / not seen
- seen:
  - home scroll (desktop and phone), the rocket icon page, /about, /pro (including the Monthly toggle), /figma
  - the download-menu code (labels, formats, sizes, api path)
  - the gumroad listing text and price
  - the github repos, license and dates
  - bit.ly redirect targets
- not seen:
  - the download dropdown on screen: see-site skips download controls ("'download' looks like a buy/sign-in/form action"). Its contents were read from the code instead.
  - the gumroad zip's file list: needs a $7 payment
  - the figma community file and plugin pages: figma returns 403 to curl, and they weren't opened in a browser
  - app.3dicons.co editor: needs an account
- captures:
  - Athena's: /workspace/see-site/3dicons.co, 3dicons-click
  - this pass: pxB-3d-pro, pxB-3d-dropdown (hover skipped)
- img: img/3dicons.co-rocket-detail.png, img/3dicons.co-pro-monthly.png

library status: full except: download dropdown read from code, not opened on screen (see-site never presses download controls); gumroad zip contents are paid ($7)

read by Pixel, spot-checked by Athena 2026-11-03
