# Visual References — Bookmark #68 (@isagi1000x / Skillry Opus 5.5 Gallery + @dyfwsammy Motion Studio Article)

Saved: 2026-12-23 (ET) under Jose's 4:19 PM ET auto-approval for Athena's review picks.
Reference only — do not reuse third-party footage, demos, or brand assets.
Not installed, not cloned: `yihui-dev/awesome-opus5-5-videos` (README and license already read from saved copy; repo previously indexed in `how-to/robinstetic-awesome-opus-videos-repo.md`) and `yihui-dev/skillry-skills`.

## Sources
- Bookmarked post: https://x.com/isagi1000x/status/2118605635461779637
- Author self-reply (repo link): https://x.com/isagi1000x/status/2118802152424350204
- Repo (MIT): https://github.com/yihui-dev/awesome-opus5-5-videos
- Gallery shown in video: https://skillry.dev/ai-videos/opus-5-5
- Quoted post: https://x.com/dyfwsammy/status/2117905023145267550
- Quoted X article: https://x.com/i/article/2117626780584431616 ("Design Engineering: Build a Motion Studio Around Opus 5.5")
- Full copy read: `/home/box/shared/articles/2026-12-23-x-isagi1000x-2118605635461779637.md`

## Palette & Typography (sampled from saved frames and images)
### Skillry gallery & side-by-side compare UI (`v01`–`v08`)
- Page background: `#F0EEE4` (warm paper beige)
- Compare stage surface: `#ECECE8` (warm light gray)
- Active filter pill: `#F0FE66` (acid lime-yellow)
- Primary ink / pill buttons (`Play both`, `Copy prompt`, header CTA): `#181410` / `#141414`
- Prompt outer card: `#F8F8F4`, inner code well: `#EEEAE2`
- Dark media bottom bar: `#121212`
- Fonts: geometric neo-grotesk sans (Inter / Geist style) for headings, pills, and handles; clean monospace (JetBrains Mono / Geist Mono style) for the XML prompt block.

### Quoted article cover (`a01`, @dyfwsammy)
- Cream speckled background: `#F8F8F4`
- Display serif & code tile: `#242062` (deep indigo-navy)
- Italic serif subtitle & MP4 tile: `#E45A2A` / `#E65C2A` (vermilion orange)
- Play button tile: `#544CC2` (periwinkle purple)
- Fonts: high-contrast editorial serif (roman + italic) paired with wide-tracked uppercase sans metadata.

## Images & Notes (see `contact-sheet.jpg`)
1. `v01-skillry-gallery-00.0s.jpg` — Skillry "Opus 5.5 videos" gallery opening. Filter pills read `All 389`, `Motion graphics 223`, `Explainers 47`, `3D scenes 51`, `Games 68` (223+47+51+68 = 389) + `Compare` toggle.
   - **Good:** warm off-white canvas lets wildly different colorful thumbnails sit together without fighting; single acid-yellow active pill gives instant orientation.
   - **Bad:** 4-column dense grid gets tiny on a 390px phone screen unless collapsed to 1–2 columns; tiny icon badges under cards are hard to decode at a glance.
2. `v02-motion-graphics-grid-02.5s.jpg` — Motion graphics filtered grid, cursor hovering `@twoclipping` ("motion study 02", 0:14) with prompt snippet overlay.
   - **Good:** hover preview reveals the prompt opening right on the card before clicking in.
   - **Bad:** semi-transparent prompt text overlaps the card's own dark UI chrome, reducing legibility.
3. `v03-compare-player-06.0s.jpg` — Side-by-side comparison header (`@twoclipping`, `Motion graphics` tag, `Play both`, `View original post`) with Original (left) vs Remake (right), music player morph state.
   - **Good:** 1:1 paired cards with dark bottom attribution bars (`Original @twoclipping` vs `Remake @skillry_dev`, both `0:14`) make visual fidelity and drift immediately testable.
   - **Bad:** on narrow mobile screens, side-by-side shrinks both stages; needs stacked or toggle-compare mode on phone.
4. `v04-compare-toggle-08.0s.jpg` — Side-by-side liquid toggle morph state.
   - **Good:** instantly exposes a real remake difference (original track is dark charcoal with crisp circle thumb; remake track is lighter gray with wider stretched pill) — proves why side-by-side beats single-video claims.
   - **Bad:** subtle timing offset between the two players can make a fair comparison harder unless playback is tightly synced.
5. `v05-compare-chart-10.0s.jpg` — Side-by-side chart state (`84,320 total views`) with `Prompt` card peeking below and `SVG` tag pill on the right.
   - **Good:** placing the prompt immediately below the live compare cards ties technique directly to visual output.
   - **Bad:** right-hand rail is mostly empty white space except for one tiny `SVG` pill.
6. `v06-prompt-card-top-12.4s.jpg` — Prompt card expanded showing `<inputs>`, `<direction>`, and start of `<structure>`, with `Copied` pill state.
   - **Good:** explicit `Banned:` line inside `<direction>` kills AI defaults upfront; structured XML tags make each block scannable.
   - **Bad:** long monospace block has no jump links or collapsible sections.
7. `v07-prompt-card-build-gotchas-13.1s.jpg` — Prompt card scrolled to `<build>` (7 numbered pure-time `seek(t)` + closed-form spring + `tmix` motion-blur + beat-grid rules) and `<gotchas>` (no `will-change` on scaled text, separate swap timing, exact loop closure).
   - **Good:** concrete engineering guardrails written as numbered, checkable rules rather than vague adjectives.
   - **Bad:** still assumes external tools (Playwright + numpy + ffmpeg) without stating fallback paths.
8. `v08-gallery-scroll-wall-31.3s.jpg` — Fast scroll through mixed styles (editorial serif, kinetic type, 3D cubes, geometric patterns, UI explainers).
   - **Good:** demonstrates range beyond dark-neon "AI slop" (warm paper, bold flat pink/blue, editorial monochrome).
   - **Bad:** rapid scrolling in a promo video blurs individual craft details; works as a mood wall, not a deep study.
9. `a01-quoted-article-cover.jpg` — `@dyfwsammy` cover: "Opus 5.5 / design engineering / BUILD A MOTION STUDIO · 6 PROJECTS · 7-DAY PLAN".
   - **Good:** balanced editorial serif + warm orange italic + floating rounded squircle tool icons give a friendly, tactile craft vibe without dark-mode clichés.
   - **Bad:** cover promises "6 PROJECTS · 7-DAY PLAN" while the article body actually delivers 1 component example (`Sheet`) and a 5-step one-week starter plan.
10. `a02-github-repo-card.jpg` — GitHub social preview card for `yihui-dev/awesome-opus5-5-videos` (`2 Contributors`, `11 Issues`, `18k Stars`, `2k Forks`).
    - **Good:** clean information hierarchy (repo split weight, 3-line summary, icon stat footer).
    - **Bad:** social proof stats can change quickly and don't verify prompt completeness.

## Number Audit (claims vs verified counts)
- Bookmarked post (`@isagi1000x`): claims **475** video demos (mirrors `@robinstetic`'s older Oct 23 post).
- Video gallery UI (`skillry.dev/ai-videos/opus-5-5` at recording time): shows **All 389** (= 223 Motion graphics + 47 Explainers + 51 3D scenes + 68 Games).
- Saved README (`yihui-dev/awesome-opus5-5-videos`, pushed 2026-12-22): claims **703** prompts in `prompts/` and `data/videos.json`, **418** with a live remake on Skillry, and **100** remade videos highlighted in the README.
- Verified by counting the saved 179-line README directly: **100** unique Skillry remake demo links across 4 categories (58 Motion graphics + 16 Explainers + 14 3D scenes + 12 Games & interactive) + **30** entries in `Latest prompts` = **130** unique prompt files and X status links in the README itself (the remaining prompts live in `prompts/` and `data/videos.json`, not inlined in the README).
