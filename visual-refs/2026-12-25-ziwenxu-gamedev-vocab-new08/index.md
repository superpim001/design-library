# bookmark new #8: @ziwenxu_ game dev vocabulary

- post: https://x.com/ziwenxu_/status/2129076297951322265 (Dec 4, 2026, 11:52 PM ET)
- quotes: @poteto "learn new words. you can only ask for what you can imagine" https://x.com/poteto/status/2128224903812006072
- saved copy: /home/box/shared/articles/2026-12-25-x-ziwenxu_-2129076297951322265.md (4007 lines)
- glossary (every term defined): [glossary/domains/game-dev.md](../../glossary/domains/game-dev.md)
- ideas: [ideas.md](ideas.md)
- saved 2026-12-25, Jose's auto-approval for what Athena wants from a review

The post itself has no images. It is a bare list of 308 term names. The definitions live in the linked z-stack vocabulary, not in the post. Crops below are from the linked repo card and the two comment articles.

## what the post is

"As Poteto said we can only prompt what we know. So here's the game dev vocabulary to feed your AI to help you to build the game." Then 308 names under 16 headings. One bullet is missing its dash ("-Onboarding / first-time user experience (FTUE)"), and "Variable rate shading (VRS)" has no leading "- ", but both are terms. Counted: 308.

The quoted poteto post lists 12 of those words: coyote time, hitstop, impact frame, perceived latency, optimistic UI, graceful degradation, progressive disclosure, information scent, liveness, deadlock freedom, linearizability, vacuously true.

## sources and safety

| source | what it is | license | safety |
|---|---|---|---|
| duolahypercho/z-stack | Claude Code plugin. game-audit checks a game against the 308-term vocabulary. | MIT, Copyright (c) 2026 duola | not installed. copied game-audit files only. tally.py has no network and no deletes; `--write` rewrites the Totals section of the audit file. other skills in the README mention ElevenLabs, Tripo, Meshy, fal and AI image generators; those were not copied or run. |
| Game Dev Atlas https://gamedev-atlas.pages.dev/ | interactive OFF/ON demos of the concepts | no license stated in the saved copy | reference only. demos were not played. |
| Glitchless blog | "Anyone Can Prompt a Game Now. Winning Takes Retention, Performance, and Polish." | blog, reference only | not signed up. |
| @SamWalker100 "Rendering Tastefields" | prompt method that maps nearby ideas before writing an image prompt | X article, reference only | reference only. |

## counts

- post bullets: 308
- z-stack vocabulary.md: 308 terms, each with a one-line meaning and a check
- atlas home: header says 309 concepts; 309 cards ending in "Study"
- atlas routes: 314 `/worlds/...` links (5 world indexes + 309 leaves) and 16 category routes
- worlds: W01 Platformer 70, W02 UI & Net 64, W03 3D Shaders 126, W04 Audio 8, W05 Profiler 41
- the extra atlas card is **Sys Correctness** (`/worlds/ui-net/systems-correctness`), a demo of the systems-correctness section as a whole. It is defined at the end of the glossary.

Atlas home category counts: Game feel 37, Fun and motivation 32, Responsiveness 9, Interface 18, Responsiveness and multiplayer 37, Performance 31, Light 25, Shadows and darkness 11, Materials and surfaces 25, Reflections 6, Sky air and water 13, Camera 27, Geometry and detail 10, Nature 9, Audio 9, Production and quality 10.

vocabulary.md splits "Responsiveness and multiplayer" into Multiplayer 16, Systems correctness 16 and Testing 4, and splits Camera 27 into Camera 15 and Anti-aliasing and temporal 12. That is the 19 sections used in the glossary.

## categories and where they transfer

| section | terms | transfers to |
|---|---|---|
| Game feel | 37 | motion, buttons, transitions, hit feedback, squash and stretch, easing, hitstop |
| Fun and motivation | 32 | onboarding, progress, rewards, wayfinding, first-time experience |
| Responsiveness | 9 | UI latency, optimistic updates, skeletons, prefetch, loading masks |
| Interface | 18 | any app or menu: hierarchy, Fitts, focus, safe area, legibility |
| Multiplayer | 16 | shared state, prediction, lag |
| Systems correctness | 16 | state that must stay legal; "vacuously true" checks |
| Testing | 4 | fuzzing, property tests, golden snapshots, regression gates |
| Performance | 31 | frame time, hitches, draw calls, LOD, culling |
| Light | 25 | 3D and rendered visuals |
| Shadows and darkness | 11 | 3D |
| Materials and surfaces | 25 | 3D, product renders |
| Reflections | 6 | 3D, glossy UI |
| Sky, air and water | 13 | environments |
| Camera | 15 | camera moves in motion and games |
| Anti-aliasing and temporal | 12 | edges, flicker, upscaling in exports |
| Geometry and detail | 10 | 3D models |
| Nature | 9 | environments |
| Audio | 9 | sound paired with feedback |
| Production and quality | 10 | A/B captures, kill switches, blind review, visual regression |

Full definitions, checks and "when to use" for every term: [glossary/domains/game-dev.md](../../glossary/domains/game-dev.md).

## game-audit, worth keeping as a method

- read the project's own rules before judging it
- grade every term HAVE / HAVE (off) / PARTIAL / MISSING / N/A, with file:line evidence
- count totals with a script, never by eye. tally.py was run locally on a 6-row sample: it counted HAVE 2 (1 of them off), PARTIAL 1, MISSING 1, N/A 1, and 1 bug. A row with an unknown status was skipped. An empty file reports total 0 and still exits 0, so a zero count is not proof the audit ran.
- triage each gap: Build, Leave out with a reason, or Reframe (hitstop becomes a crash freeze when there is no combat)
- plan with a kill switch, an acceptance check and a size
- a focused audit starts from one complaint ("driving feels floaty") and maps it to terms

## Glitchless

Prompting a first build is cheap. What separates a game people keep is retention, performance and polish, measured on real players and real devices.

- performance: Starlift looked fine on iPhone (17.5 ms at the 95th percentile) but a Galaxy A15 home screen sat at 17 fps; a lighter look took it to 53 fps. A confetti leak in Zoomies pushed draw calls to 4,652 and 95th-percentile frame time to 33.1 ms; fixing the leak cut draw calls 94% to 286 and frame time to 16.8 ms.
- retention: 1 in 4 players who tapped Skip on the tutorial quit without a round (6 of 25). Skip dropped them on the main menu. After Skip launched Quick Play, 36 of the next 37 skippers played a round. Logs were clean; only behavior showed it.
- polish: ship, measure where players stall or frames hitch, fix the worst one, check the fix.

Not signed up. Product pitch, used here only for the loop.

## Tastefields

@SamWalker100 disagrees that you must already know the words. His method: ask what a specialist would ask for that you don't know to request, then put on a critic's hat. The Tastefield Compass maps the neighborhood around an idea: affinities, adjacents, bridges, contrasts. The example anchor is "shared space", kept as overlapping fields without collapse, not a crowd. Useful as a way to find the contrast a piece needs, not as a renderer. The six saved images are example renders; their positions in the article are not labeled in the copy.

## crops

| file | what |
|---|---|
| crops/github-card-z-stack.png | GitHub card for z-stack |
| crops/glitchless-og.jpg | Glitchless blog card |
| crops/glitchless-dash-performance.webp | Zoomies frame-performance dashboard |
| crops/glitchless-starlift-progress.webp | Starlift "where players stop" board |
| crops/glitchless-prompt-to-polish-loop.webp | prompt-to-polish loop diagram |
| crops/tastefields-cover.jpg | Tastefields cover |
| crops/tastefields-img-1.jpg … img-6.jpg | Tastefields example images |

Not saved: glitchless-card.jpg and wordfor-card.jpg are 0 bytes (X card URLs 404). wordfor and the Word Smith photo are comment links outside the design point, so they were not copied here.

## not seen

- atlas interactive demos were not played
- saved atlas concept pages: 195 html files, one empty (`_worlds_3d-diorama.html`). UI & Net and Profiler concept pages were not in that saved set; their home-card text was read.
- Koppie notes the 314 demo routes and 16 category routes were not opened one by one
- other z-stack skills were not copied
- comment media beyond the saved photos was not saved
