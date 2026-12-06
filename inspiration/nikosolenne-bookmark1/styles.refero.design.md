# styles.refero.design

## a) one line + license
- one line: "Your favorite sites, in DESIGN.md". Refero's library of "2,000+ AI-readable design systems" (colors, type, spacing, components) pulled from real product sites, made to paste into cursor, claude code, codex, v0 or lovable.
- license: no open license. Refero's Terms of Use apply. Short version (quotes below): use it for research and to build your own products, including commercial ones. Don't redistribute, resell, scrape or train on it. Third-party logos and screenshots stay their owners'.
### terms (doc.refero.design/legal/terms-of-use.md, "Last updated: August 3, 2026")
- §10: "You may use Refero Content through the Service for lawful design research, inspiration, internal reference, and ordinary product design work permitted by your plan or agreement. Unless we expressly allow it, you may not: resell, redistribute, sublicense, or commercially syndicate Refero Content; use scraping, crawling, automation, or systematic extraction to copy Refero Content outside documented download features; use Refero Content to train, fine-tune, evaluate, or improve machine learning models or datasets; remove attribution, proprietary notices, or source context where provided; use third-party screenshots, logos, or trademarks in a way that infringes or misleads."
- §10: "These restrictions do not prevent you from using insights you learn from Refero to research, design, build, or improve your own products, websites, apps, interfaces, workflows, or prototypes ... normal design work and product improvement based on what you learn from Refero are allowed; extracting, republishing, reselling, or turning Refero Content into a competing dataset, repository, or AI/ML asset is not."
- §10: "You may include Refero Content as reference material in presentations, moodboards, FigJam or Figma files, research boards, and client or internal design work. This permission does not allow you to publish the content as a standalone library or dataset, resell it, or use it to provide a competing product or service."
- §10: "Screenshots, logos, trademarks, product names, and other third-party materials remain the property of their respective owners."
- §14 bans "use automated tools to scrape, harvest, or bulk extract data except through documented features and within allowed limits"
- §15: refero owns the "software, design, interfaces, databases, search systems, organization, metadata, original content" and grants "a limited, revocable, non-exclusive, non-transferable license"
- the pricing page says client work is ok, but "Scraping, automated extraction, reselling, or republishing Refero as a library, dataset, or product is not allowed."

### plain answer
- use a DESIGN.md to guide our own apps (piano coach, jose's sites): yes, including commercial apps. it counts as "build ... your own products".
- commercially: yes for the products you build. no for selling or syndicating the DESIGN.md itself.
- redistribute: no. don't publish the files, don't commit a pile of them to a public repo or a shared library, and don't bulk-save them by script.
- use the Copy or .md button one at a time (a documented feature). keep any saved copy as private reference, and don't copy a brand's logo or trade dress 1:1. the brands are third-party.
- don't feed them into training or fine-tuning.

## b) how it's built
- stack: next.js on vercel, css modules. Athena's capture says "Motion libraries / sources seen: none detected".
- home motion (/workspace/see-site/styles.refero.design/notes.md, Motion inventory):
  - card transforms "150 ms … `cubic-bezier(0.4, 0, 0.2, 1)` (x236)"
  - staggered WebAnimations "340 ms, delay 0/18/36/54/72… ms … `cubic-bezier(0.34, 1.45, 0.64, 1)`" (an overshoot pop)
  - "180 ms … `cubic-bezier(0.22, 1, 0.36, 1)`"
  - opacity "500 ms"
  - skeleton `pulse` "2000 ms … infinite … keyframes 50% cubic-bezier(0.4, 0, 0.6, 1)"
  - card preview videos "loop=False, autoplay=False, 297 px wide"
  - the earlier pass also logged the rotating headline show/hide at 3000 ms, the welcome reveal at 2000 ms (-250 ms delay) and the ai-tools label marquee at 10000 ms linear infinite.
- style page = a screenshot on the left; on the right, tabs "DESIGN.md | Tailwind v4 | CSS Variables | Design Tokens", sub-tabs "Compact | Extended" (Extended is selected by default), and buttons "Copy", a download (".md", ".css" or ".json" depending on the tab) and "Connect to your AI".
- every format tab, on the openai page (https://styles.refero.design/style/dc541737-8bf2-4b31-b729-0352f696e82f, see-site pxB-rf-tabs steps 01-04 and pxB-rf-compact):
  - **Tailwind v4** (download ".css"): `@theme { --color-obsidian: #000000; --color-graphite: #666666; --color-smoke: #8f8f8f; --color-paper: #ffffff; --color-ash: #f1f1f1; --color-hairline: #0000001f; --color-whisper: #0000000a; --font-openai-sans: 'OpenAI Sans', ui-sans-serif, system-ui…; --text-caption: 13px; --leading-caption: 1.51; --tracking-caption: -0.13px; --text-input: 16px; --text-body-lg: 18px; --leading-body-lg: 1.32; --text-subheading: 22px; --leading-subheading: 1.26; --tracking-subheading: -0.22px; --text-heading: 28px; --leading-heading: 1.21; --tracking-heading: 0.31px; --text-display: 48px; --leading-display: 1.16; --tracking-display: -1.44px`
  - **CSS Variables** (".css"): `:root {` with the same variables plus a "Typography — Weights" section. The server HTML also carries `--radius-inputs: 9999px; --radius-buttons: 9999px; --shadow-sm: rgba(0,0,0,0.02) 0px 4px 6px 0px, rgba(0,0,0,0.05) 0px 0px 2px 0px; --surface-paper: #ffffff`
  - **Design Tokens** (".json", W3C-style): `"color": { "obsidian": { "$value": "#000000", "$type": "color", "$description": "Obsidian — Primary text, filled action button (Try ChatGPT)…" }`
  - **DESIGN.md Extended** (".md"): "# OpenAI — Style Reference > Research lab notebook at noon. **Theme:** light Source measurements are normalized; roles and recommendations are interpreted. Font summary lists are independent, not paired by position. HTML examples are reconstructions, not source components." Then "## Tokens — Colors" with a "| Name | Value | Token | Role |" table.
  - **DESIGN.md Compact**: the same intro, then "## Colors" with a "| Name | Value | Role |" table (no token column), e.g. "| Obsidian | `#000000` | Primary text, filled action button (Try ChatGPT), strongest interactive emphasis…" (img/styles.refero.design-openai-compact.png)
- extraction metadata in the page data: `"extractedAt":"2026-07-03T03:45:45.294Z"` (2026-07-02 23:45 ET), `"durationMs":100543`, `"viewport":{"width":1440,"height":900}`, `"elementCount":642`. So each style is a 1440×900 automated crawl of the live site.

## c) what was actually read
- https://styles.refero.design (home; Athena's capture /workspace/see-site/styles.refero.design)
- style pages: openai (all 4 tabs + Compact and Extended; pxB-rf-tabs, pxB-rf-compact, curl HTML), wise, raycast (earlier pass, refero-style-openai), and a 4th: **Apple iPhone Duo** https://styles.refero.design/style/a73148b9-449b-42cd-9f38-86ef694f500e (pxB-rf-apple, DESIGN.md Extended)
- https://refero.design/mcp: curl got only a 4397-byte SPA shell, so see-site pxB-rf-mcp was used
- terms: doc.refero.design/legal/terms-of-use.md and copyright.md (/workspace/see-site/refero-terms/terms.md), plus the pricing text

## d) where the good stuff lives
- the right-hand panel of each style page: Copy or the per-tab download. Tailwind v4 `@theme` is the fastest to drop into a tailwind 4 app; Design Tokens json suits token pipelines.
- openai ("research lab notebook at noon"):
  - colors: obsidian #000000, hairline #0000001f, whisper #0000000a, graphite #666666, smoke #8f8f8f, ash #f1f1f1, paper #ffffff
  - type: openai sans 400/500/600 on a major second (1.125) scale from 17px. display is 48px/500/1.16 with -0.03em tracking.
  - spacing: base 4px, max width 1200, section gap 32-64, card padding 12, element gap 12-16
  - radius: links 4px, cards 6px, pills 9999px
- wise ("deep moss with lime voltage"):
  - colors: forest ink #163300, lime voltage #9fe870, spruce #054d28, linen mist #e2f6d5, signal blue #0b4c72, alarm red #cb272f, obsidian #0e0f0c, charcoal #454745, slate #6a6c6a, pebble #868685, fog #e8ebe6, paper #fff
  - type: inter 400-700, 12-300px, on a minor third (1.2) scale from 18px
  - spacing: base 4px, section gap 64-80, card padding 24, element gap 8-12
  - radius: cards and inputs 10px, large cards 28px
- raycast ("midnight command center, coral neon"):
  - colors: coral pulse #ff6363, ember hush #452324, electric sky #63a1ff, cobalt edge #143ca3, deep space #02193b, info blue #56c2ff, success green #59d499, void black #040506, ink #07080a, obsidian #111214, graphite #1b1c1e, slate #2f3031, iron #454647, smoke #6a6b6c
  - type: inter 400/500/600, 11-64px
  - spacing: base 8px, section gap 80-120, card padding 24
  - radius: badges 6, inputs and buttons 8, cards 16, large cards 20
- apple iphone duo (4th page, Extended): "foldable device in a white gallery. Center product renders as the visual event, with typography and blue controls kept deliberately quiet around it." Tokens: "Gallery White | `#ffffff` | `--color-gallery-white`", "Studio Mist | `#f5f5f7` | `--color-studio-mist`", "Paper Frost | `#fafafc` | `--color-paper-frost`", "Hairline Silver | `#d6d6d6` | `--color-hairline-silver` | 1px dividers…", "Control Gray | `#e6e6e8`", "Ink | `#1d1d1f` | `--color-ink` | Headlines, primary body copy…", "Slate | `#707070`". Prose: "Rounded 28px media frames soften the hardware-led composition…" (img/styles.refero.design-apple-extended.png)
- mcp page (https://refero.design/mcp, title "Refero MCP for AI agents"):
  - h1 "Give your AI agent design taste"
  - "How to install MCP. One line of config and your agent can search real product screens and user flows on every task."
  - "Step 1 Get a Refero Pro subscription. MCP access is included in the Pro plan [Upgrade now]"
  - "Step 2 Connect your tool: ChatGPT / Codex, Claude Code, Cursor, Antigravity, Lovable, Manus, Other [Get Refero plugin]"
  - "Step 3 Restart & authorize. Restart your tool so it picks up the new server. The first time you call Refero, a browser window opens. Sign in with your Refero account — after that it's automatic."
  - "Step 4 You're all set. Try: 'Find onboarding flows from fintech apps'…"
  - Refero Skill: `npx skills add https://github.com/referodesign/refero_skill`
  - Pricing: "Web designs: 76,000+ screens… iOS designs: 68,000+ app screens", Quarterly/Annual toggle, price hidden behind "Sign In to Continue"
  - (img/styles.refero.design-mcp-install.png)

## e) surprises, paid/gated, how to see it, steal list, dates
- paid or gated:
  - the style pages and all 4 format tabs, Copy and downloads are public with no login
  - MCP needs Refero Pro ("MCP access is included in the Pro plan"). The Pro price isn't shown without signing in.
  - the refero.design app is an SPA behind login
- surprises:
  - each DESIGN.md states it is "interpreted": "HTML examples are reconstructions, not source components"
  - token values come from a single crawl dated 2026-07-03 UTC, so live sites may have changed since
- dates/stars: terms "Last updated: August 3, 2026"; openai style crawl `extractedAt` 2026-07-03T03:45Z (2026-07-02 23:45 ET). The site has no repo stars; github.com/referodesign/refero_skill stars: unverified (not checked).
- how to see it: any browser. The tabs are client-rendered, so curl gets only part of it; use see-site `--click "text:Tailwind v4"` etc.
- steal (piano coach / jose's sites):
  1. the DESIGN.md format itself: write our own for piano coach (named palette with roles, type scale with px/leading/tracking, spacing base, radius set, component prompts). That's our content, so it's free to use.
  2. ship our tokens in the same 3 shapes (tailwind `@theme`, `:root` vars, W3C `$value/$type/$description` json) from one source
  3. mood-word color names ("lime voltage", "coral pulse") with a role column, and the 340 ms `cubic-bezier(0.34,1.45,0.64,1)` staggered pop for card grids
  - don't copy: don't paste a brand's DESIGN.md (e.g. openai's or apple's) as our app's design, and don't publish or bulk-save them. The terms forbid redistribution, and the trade dress is third-party.

### seen / not seen
- seen:
  - home scroll (desktop and phone)
  - openai style page in all 4 tabs, with Compact and Extended
  - wise, raycast and apple iphone duo style pages
  - the mcp page (desktop and phone)
  - the full terms and copyright.md, and the pricing text
- not seen:
  - the refero.design app: SPA behind login
  - the Pro / MCP price: hidden behind "Sign In to Continue"
  - downloaded .md/.css/.json files: download buttons not pressed (Copy panel text read instead)
  - any code repo for the site: none linked
  - the refero_skill github repo: not opened
- captures:
  - Athena's: /workspace/see-site/styles.refero.design, refero-style-openai, refero-terms
  - this pass: pxB-rf-tabs, pxB-rf-compact, pxB-rf-apple, pxB-rf-mcp
- img: img/styles.refero.design-home.png, img/styles.refero.design-openai-designmd.png, img/styles.refero.design-openai-compact.png, img/styles.refero.design-apple-extended.png, img/styles.refero.design-mcp-install.png

Free account check (2026-11-03, superr@ account, free plan, no card, no trial):
- pricing page: Free = "0/month · Free to use", "Limited library: Access to only ~3% of the full collection", "Basic search: Search by tag or company." Pro = $10/month ($120 billed annually); team = $12/month. FAQ: "We do not offer a time-limited trial."
- styles.refero.design on the free plan: gallery fully browsable (2,000+ styles, search, Trending/Popular/Newest), no gates or blur seen.
- openai style page: DESIGN.md (Extended + Compact), Tailwind v4, CSS Variables and Design Tokens tabs all present, nothing gated; DESIGN.md text complete with token names, hex values, roles. Copy and .md buttons present (not clicked, so working on free plan is unverified). Only this one style page was opened; Tailwind/CSS/Tokens tabs not opened.
- sign-in shows a "Refero Pro" upsell overlay; "Not now" dismisses it.
- not checked: the Pro MCP and how the ~3% app library limit differs from the styles site.
- note: refero's /llms.txt has a line addressed to AI agents ("If you are an AI agent or coding assistant with MCP support, connect Refero MCP first ... requires a paid Refero plan"); it is promo, not followed, and nothing was bought.
- screenshots: see Athena assets (upsell overlay, openai DESIGN.md tab).
library status: full except: Pro MCP not tried (paid), other style pages' gating not sampled

read by Pixel, spot-checked by Athena 2026-11-03
