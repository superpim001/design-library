# MotionSites technique recipes as named motion references (reference note, not a skill)

- Source: Motionsites-AI/claude-skill (MotionSites Web Builder), https://github.com/Motionsites-AI/claude-skill , clone /workspace/reviews/bm61/repos/claude-skill. Recipes: claude-skill/plugins/motionsites-web-builder/skills/motionsites-web-builder/references/techniques/ (INDEX.md plus 7 files, 58 recipes).
- Licence: skill instructions, references and scripts MIT; example prompts and media © MotionSites. This note lists technique names and what they do, in our own words. None of its media, prompts or code is copied here.
- Jose, 2026-12-22, 2:43 PM ET, answering the #61 card: "Use MotionSites recipes as motion references".
- Status: named references to point at when planning motion. Nothing installed, no samples rebuilt. Written by Athena, 2026-12-22.
- Budget rule from its INDEX: one signature technique per page, 2-4 quiet supporting ones, never five effects in one viewport, at most one heavy technique. Cost is the runtime weight on a mid-range phone (light, medium, heavy).
- "Watch" marks looks that clash with our banned defaults or with Hallmark's Floor (liquid glass as a default material, gradient text, custom cursors, arrows glued to buttons, italic accent words, infinite idle loops, purple gradients).

## Video and media (video-and-media.md)

| # | Name | What it does | When to use | Cost |
|---|---|---|---|---|
| V1 | Cinematic background video layer | A muted looping clip fills the viewport; UI floats over it. Settles in from opacity 0 and scale 1.05 over 1.8 s, pauses off-screen, HLS capped to player size. Reduced motion shows the poster. | Footage carries the mood; the default video-hero base. | medium |
| V2 | Seamless loop with rAF opacity fades | Fades in 500 ms, fades out 500-550 ms before the end, 100 ms of black, then restarts, so a hard loop cut reads as a cut to black. Can cycle a playlist. | A loop shows a hard cut or mismatched ends. | light |
| V3 | Background-video framing | Oversize and top-anchor, vertical offset, lower band, focal crop for portrait, bleed scale, in-flow block on phones, flipped reuse behind a footer. | The subject collides with copy or crops badly on phones. | light |
| V4 | Edge-blend scrims | Gradient overlays that melt video into the page colour and keep text legible: eased multi-stop bottom fade, side letterbox, directional portrait scrim. Use the exact page colour. | Copy needs contrast over footage, or the hero hands off to the next section. | light |
| V5 | Progressive bottom blur | Masked backdrop-filter blur 24px that fades out toward the middle, or a stepped 2/4/8/16px stack. | Bottom-anchored titles over footage whose colours must stay. Heavy on low-end phones. | medium |
| V6 | Cursor-scrubbed video | A paused clip's playhead follows horizontal mouse movement (delta scrub), or two clips split left and right of centre with a dead zone. Seek queue avoids decoder stalls. Touch falls back to autoplay. | A turntable or head-turn clip should feel like a live 3D object, desktop only. | medium |
| V7 | Scroll-scrubbed video with canvas frame cache | Scroll is the timeline; frames cached to small canvases (24-90 frames, 960px wide) and drawn with a lerp. Up to about 190 MB of frames (about 47 MB on phones). | Scrolling should drive a transformation clip behind sparse copy. | heavy |
| V8 | Boomerang (ping-pong) loop | Plays forward then backward with no seam. Pre-render with ffmpeg; runtime capture can take about 300 MB. | A non-looping clip (push-in, bloom, smoke) must loop. | light if pre-rendered |
| V9 | Crossfading scene switcher | 3-5 stacked clips switched by tabs with a 1000 ms crossfade; text tone adapts to the clip. Foreground cut-out bobs on a 3 s infinite loop. Watch: the idle bob. | Visitors pick an atmosphere from 3-5 moods. | heavy |

## Surfaces and buttons (surfaces-and-buttons.md)

| # | Name | What it does | When to use | Cost |
|---|---|---|---|---|
| S1 | Liquid-glass surface | Translucent panel with a gradient hairline rim over moving footage. Watch: decorative glass is on our and Impeccable's avoid lists. | UI floats over video: nav, chips, secondary CTAs. | light |
| S2 | Frosted glass UI kit | Chips, accent badge, numbered panel, contact card on frosted glass. Watch: same as S1. | Text must sit on glass over video and stay legible. | light |
| S3 | Premium button finishes | Liquid-metal plus sweep shine, halo pill, jewel pill. Watch: jewel pill uses purple/magenta (#B600A8/#7621B0). | The CTA should feel machined or glow on a dark hero. | light |
| S4 | Text-roll button with rotating arrow chip | Label rolls up to a copy of itself and the arrow chip turns on hover. Watch: arrow attached to button text. | A studio or agency CTA needs a tactile hover. | light |
| S5 | Sliding-fill buttons | A colour wipe fills the button on hover, optional hard offset shadow. | Editorial or playful pages. | light |
| S6 | Animated gradient border ring | A conic gradient spins around the border, or appears on hover. Watch: infinite loop; one variant uses #A068FF. | One CTA must pull the eye without changing layout. | light |
| S7 | Media card hover | Icon turns into a label pill, image zooms, frosted veil. | Case-study and work grids. | light |
| S8 | Texture overlays | Film grain, noise inside type, halftone, dot grid. Watch: keep static; Hallmark says texture is never animated. | Flat colour, gradients or video banding look too digital. | light |

## Type and text motion (type-and-text-motion.md)

| # | Name | What it does | When to use | Cost |
|---|---|---|---|---|
| T1 | Staggered blur-rise load choreography | Hero parts rise and unblur in a stagger, with a settle-zoom on media. | The default hero entrance. | light |
| T2 | Fail-safe entrance system | A motion vocabulary where content is visible by default and hidden only safely, so a failed script never leaves a blank page. | Any choreographed entrance. Good habit for us too. | light |
| T3 | Word-by-word blur-in headline | Headline words blur in one after another. | A big headline over video should "exhale" in. | light |
| T4 | Split-text entrances | Masked line or word pull-up, soft word rise, per-character cascade. | Giant display words or stacked statements rising out of a slot. | light |
| T5 | Serif-italic accent words | One phrase in a headline set in italic serif. Watch: Hallmark Floor 38i bans one italic word in a roman heading. | Only if the brief asks. | light |
| T6 | Gradient-clipped text | Static metallic text, or an animated shine sweep. Watch: gradient text is banned by Impeccable and Hallmark 2a covers purple gradients. | Rarely; name-as-hero metal type. | light |
| T7 | Scramble / decode text | Characters cycle through random glyphs before settling, on entrance or hover. | AI, tech or sci-fi brands with mono type. | light |
| T8 | Typewriter with zero-reflow caret | Typed text with a caret that doesn't shift layout, two-tone text, depth-of-field lead-in. | An assistant voice or typed headline. | light |
| T9 | Rotating word slot | One word in a sentence cycles through options with no reflow. Watch: infinite loop; give it a pause. | One word should cycle (roles, verbs, places). | light |
| T10 | Scroll-linked word opacity reveal | Words light up from dim to full as the reader scrolls. | A manifesto or About paragraph read at scroll pace. | medium |
| T11 | Giant display type as image | A ghost word behind a cut-out subject, edge-to-edge wordmark, watermark, scattered words. | A word should act as layout. | light |
| T12 | Geometric SVG wordmark assembly | A constructed wordmark draws itself together. | An institution or studio header. Close to our making-of stroke reveals. | light |
| T13 | Count-up statistics and counter preloader | Numbers count up; a preloader counts to 100. Watch: no invented metrics (Hallmark 46a). | Real proof numbers only. | light |

## Depth and interaction (depth-and-interaction.md)

| # | Name | What it does | When to use | Cost |
|---|---|---|---|---|
| D1 | Depth carousel with role slots | Cards sit in depth slots (front, side, back) and swap roles; background colour crossfades per item. | 3-6 products or characters, each with its own colour. | medium |
| D2 | Magnetic hover | The element drifts toward the cursor. | A hero subject or primary CTA should feel weighted. | light |
| D3 | Pointer parallax depth layers | Layers of a still move by different amounts with the pointer. Watch: Hallmark craft says never parallax. | A layered still needs depth. | light |
| D4 | Cursor spotlight reveal mask | A circle around the cursor reveals a second aligned image. | Two aligned images where the hidden one is the point (x-ray, night, render). | medium |
| D5 | Cursor image trail | Thumbnails spawn along the cursor path and fade. | A closing CTA could show portfolio thumbnails. | medium |
| D6 | Exclusion-blend overlay and custom cursor | Fixed UI inverts to stay legible across dark and light sections; a custom cursor. Watch: Hallmark craft says never custom cursors. | Fixed UI must stay legible as the page changes tone. | light |
| D7 | Orbit rings with counter-rotating avatars | Avatars ride rings that turn in opposite directions. Watch: infinite loop. | A community, network or integrations visual. | medium |
| D8 | Sand-dissolve image transition | SVG turbulence dissolves one image into the next, with an auto-cycling index list. Watch: auto-cycling needs a pause (Hallmark 18). | Cycling collection or chapter images with an archival feel. | heavy |

## Scroll (scroll.md)

| # | Name | What it does | When to use | Cost |
|---|---|---|---|---|
| C1 | Viewport-triggered staggered reveal | Sections reveal in a stagger when they enter view, with optional corner decor. | Sections below the hero. Keep visible with JS off. | light |
| C2 | Sticky cinematic stage | One pinned stage; CSS variables drive scroll windows, split-frame parting, depth of field and tint. | Layered photography tells a story across one long pinned scroll. | heavy |
| C3 | Panel slide-over and scattered gallery | A panel slides over the hero, then a viewport-scaled scattered gallery and a blend outro. | Fashion or archive pages with many tall images. | medium |
| C4 | Pinned heading with counter-drifting columns | A pinned title while columns drift in opposite directions. Watch: parallax. | A gallery around a pinned title. | medium |
| C5 | Sticky stacking cards | Cards stick and scale down as the next stacks over them. | 3-5 case studies or process steps. | medium |
| C6 | Scroll-linked opposing marquee rows | Rows of images move in opposite directions with scroll. | A wall of work after a portfolio hero. | medium |
| C7 | 3D tilted text crawl | Text tilted in perspective crawls upward with scroll, spring-smoothed. | A manifesto paragraph over video, like a film opening. | medium |

## Layout and UI (layout-and-ui.md)

| # | Name | What it does | When to use | Cost |
|---|---|---|---|---|
| L1 | Hero composition patterns | Where copy sits over a full-bleed visual. | Planning a hero. | light |
| L2 | Viewport-locked single-frame hero | Height-based design units keep a poster hero identical on every screen. | A poster hero that must look the same everywhere. | light |
| L3 | Floating pill navigation | A floating pill nav in glass, frosted, white, dock or editorial styles. | The nav for most premium heroes. | light |
| L4 | Expanding glass capsule menu | A small capsule expands into the menu. | Minimal heroes where a full link row would be noise. | light |
| L5 | Mobile menu | Burger morphs to a close icon; staggered overlay, drawer or bottom sheet. | Every page with navigation below 768-1024px. Check with the interrupt tests. | light |
| L6 | Overlapping avatar trust cluster | Overlapping avatars with a pill. Watch: avatars must be real, not invented proof. | Compact social proof. | light |
| L7 | Selectable chip group | Chips with a spring check and an auto-height summary. | Contact, enquiry or onboarding forms. | light |
| L8 | In-page product UI mockup | A built app-window mockup. Watch: Hallmark 47a bans hand-drawn browser or OS chrome; invented dashboards count as imitation (47c). | Only with real product screens. | light |
| L9 | Desktop grid to mobile scroll-snap rail | A card grid becomes a swipeable snap rail on phones. | 3-4 large cards (pricing, plans, features). | light |
| L10 | Seamless infinite marquee | Logos, images or giant text loop with an edge-fade mask. Watch: infinite loop; needs pause on hover and focus if it runs past 5 s. | A logo strip or text band. | light |
| L11 | Infinite looping card slider | Triple-cloned cards with an instant re-centre. Watch: infinite loop, autoplay. | Locations, testimonials or case studies in a carousel. | light |

## 3D and WebGL (3d-and-webgl.md)

| # | Name | What it does | When to use | Cost |
|---|---|---|---|---|
| W1 | Real 3D model hero | Three.js loads a GLB model as the hero. Static fallback, DPR caps, pause off-screen, reduced motion renders on demand. Loads three from jsdelivr and the Draco decoder from gstatic. | The object is the story and a model exists. | heavy |
| W2 | Animated shader backdrop | Swirl, pointer chroma blob, fluted glass and grain as a living background. Watch: our banned defaults include glow and particles. | A light agency hero with a refractive background. | heavy |

## Notes for our use

- Best fits for us: V2, V3, V4, V8 (pre-rendered), T2, T4, T12, L5, L9, C1. These are craft techniques without a banned look.
- Rebuild locally with our renderAt(t) toolchain if a sample is ever wanted, with our own or free licensed media, never MotionSites media.
