# Visual reference: @JaceSpidoodle UI/UX craft terms (bookmark new #6 of 29, poteto folder)

**Live glossary: [/home/box/shared/design-library/glossary/ui-ux-craft.md](../../glossary/ui-ux-craft.md).** All 70 terms from the post are defined there in plain English, grouped by the post's 11 categories. Bots building UI should read that file. The index of every glossary is [glossary/README.md](../../glossary/README.md). This page stays as the review record: source links, the mapping of each term, and the proof.

- Source post: https://x.com/JaceSpidoodle/status/2129396769113112592 by Jace (@JaceSpidoodle), Saturday, December 5, 2026, 9:05 PM ET. Chinese text, translated here.
- Quoted post: lauren (@poteto), "learn new words. you can only ask for what you can imagine", https://x.com/poteto/status/2128224903812006072, Wednesday, December 2, 2026, 3:28 PM ET
- Saved copy: /home/box/shared/articles/2026-12-25-x-JaceSpidoodle-2129396769113112592.md (191 lines, read in full). Raw JSON in raw/ next to it (8 files, no images).
- Saved: 2026-12-25 under Jose's 2026-12-23 auto-approval for references Athena wants to keep
- Proof of use: /workspace/reviews/bookmarks/new06-proof/new06-proof-board.png, new06-proof-phone.jpg, new06-proof-making-of.mp4

## Count note

The brief calls this "69 UI/UX craft terms". The saved post and the raw API text both contain **70** bullet terms across 11 categories (11 + 9 + 6 + 8 + 9 + 5 + 8 + 2 + 7 + 2 + 3 = 70). All 70 are mapped below. The folder name keeps "69" to match the brief.

## Images

None. The post and the quoted post carry no photos or GIFs. The only video in the thread is a 42.7 s clip on a comment's quoted post by @sorcererxw announcing a term tool (@SpellTip); it is outside the bookmark and was not watched. So there are no source crops, fonts or hex codes from the post. The proof board is our own labeled mockup that applies the terms.

## Where the glossary lives (updated 2026-12-25)

Jose asked for a real glossary, with every listed word defined and organized. The definitions now live in `glossary/ui-ux-craft.md`, and `glossary/README.md` lists every glossary. Jose allowed the glossary to grow past the old 30-entry lock, so `glossary-lint.py` now also checks the UI/UX craft glossary (M1 to M6). Jose's 30 core entries are unchanged.

## Status counts from the review (70 terms)

- already in core glossary: 2 (tabular figures #26, kerning #25)
- already covered elsewhere in the design library (skills, motion-words): 12
- newly kept in the review: 55
- noted as a backend term: 1 (eventual consistency)

All 70 are defined in the live glossary, including eventual consistency, which is defined and marked as a backend and distributed-systems term.

## Full mapped table (review record)

Definitions for use are in the live glossary linked at the top.

| # | Chinese | English | category | status | where already / why skipped | plain meaning | good / bad |
|---|---|---|---|---|---|---|---|
| 1 | 触摸容差 | touch slop (touch tolerance) | touch feel and precision | newly added | — | how far a finger can drift before a press turns into a drag or scroll | good: a tap still counts with a small wobble. bad: tiny drift cancels the tap, or a scroll starts from a tap |
| 2 | 滞回机制 | hysteresis | touch feel and precision | already covered | skills/apple-design/motion.md (about 10 px of hysteresis or hit padding) | a buffer around a switch point so the state does not flip back and forth at the edge | good: a toggle or hover menu does not flicker at its threshold. bad: jitter right at the boundary |
| 3 | 输入缓冲 | input buffering | touch feel and precision | newly added | — | holding an input that arrives while the UI is busy, then acting on it | good: a tap during a transition is not lost. bad: taps during animation do nothing |
| 4 | 手势消歧 | gesture disambiguation | touch feel and precision | newly added | — | deciding which gesture the user means when two look alike at the start, like a tap vs a swipe | good: one clear winner after a small threshold. bad: a swipe also fires a tap |
| 5 | 指针捕获 | pointer capture | touch feel and precision | newly added | — | keeping a drag tied to the element after the pointer leaves it | good: a slider keeps moving when the finger slides off it. bad: the drag drops as soon as the pointer exits |
| 6 | 指针取消 | pointer cancellation | touch feel and precision | newly added | — | handling a pointercancel, when the system takes the gesture (scroll starts, call arrives) | good: the control returns to rest, no stuck pressed state. bad: a button stays pressed or a drag half-commits |
| 7 | 触觉反馈 | haptic feedback | touch feel and precision | already covered | skills/apple-design (motion, review, macos) | a small vibration that confirms an action | good: sparingly, on meaningful moments. bad: buzzing on every tap |
| 8 | 惯性滚动 | inertial (momentum) scrolling | touch feel and precision | newly added | — | content keeps gliding after the finger lifts, then slows | good: release speed carries the list. bad: the list stops dead on lift |
| 9 | 滚动吸附 | scroll snapping | touch feel and precision | newly added | — | scrolling settles on set points, like one card per swipe | good: cards land aligned. bad: a carousel stops halfway between cards |
| 10 | 橡皮筋效应 | rubber-banding | touch feel and precision | already covered | skills/apple-design/motion.md (rubber-banding formula) | at an edge, the content resists more and more, then springs back | good: the edge feels soft and bounded. bad: a hard stop, or the whole page bounces |
| 11 | 悬停意图 | hover intent | touch feel and precision | newly added | — | waiting a short moment before a hover opens something, so passing over it does nothing | good: menus open only when the pointer pauses. bad: menus flash open as the pointer crosses |
| 12 | 感知延迟 | perceived latency | speed and motion | newly added | — | how slow it feels, not only how slow it measures; instant feedback makes the same wait feel shorter | good: feedback on press, progress shown. bad: a dead pause after a tap |
| 13 | 帧间隔稳定性 | frame pacing (frame-time consistency) | speed and motion | newly added | — | frames arrive at even intervals; uneven gaps look like stutter even at a high average frame rate | good: even frame times. bad: smooth then a hitch |
| 14 | 弹簧动画 | spring animation | speed and motion | already covered | skills/apple-design/motion.md (springs) | motion driven by spring physics instead of a fixed duration curve | good: natural settle, carries velocity. bad: bouncy springs on everyday controls |
| 15 | 可中断动画 | interruptible animation | speed and motion | already covered | inspiration/repos/emil-interrupt-ui-checklist.md; skills/apple-design/review.md | an animation that can turn around from where it is when the user changes their mind | good: closing a half-open menu reverses smoothly. bad: it must finish before it responds |
| 16 | 速度连续性 | velocity continuity | speed and motion | already covered | motion-words.md (release velocity carry); skills/apple-design/motion.md | speed carries over between a gesture and the animation that follows | good: release flows into the settle. bad: a jump in speed when the finger lifts |
| 17 | 对象恒常性 | object constancy | speed and motion | newly added | — | the same element stays recognizably itself as it moves or changes between views | good: a thumbnail grows into the detail view. bad: one thing vanishes and another appears elsewhere |
| 18 | 空间连续性 | spatial continuity | speed and motion | newly added | — | screens and panels keep a stable sense of where things are in space | good: a panel slides in from the edge it lives on. bad: content appears from unrelated directions |
| 19 | 乐观更新 | optimistic update (optimistic UI) | speed and motion | newly added | — | showing the result right away, before the server confirms, and rolling back if it fails | good: instant like or save with a quiet rollback. bad: a spinner for every small action |
| 20 | 渐进式渲染 | progressive rendering | speed and motion | newly added | — | showing content in stages as it arrives, instead of a blank screen until everything is ready | good: layout and text first, images fill in. bad: blank page, then everything at once with jumps |
| 21 | 滚动锚定 | scroll anchoring | state and continuity | newly added | — | keeping what you are reading in place when content loads above it | good: the line you read stays put. bad: the page jumps down when an image loads above |
| 22 | 滚动位置恢复 | scroll restoration | state and continuity | already covered | skills/apple-design/motion.md and web-app.md (restore scroll position) | returning to the same scroll spot when you go back | good: back returns to where you were. bad: back jumps to the top |
| 23 | 状态持久化 | state persistence | state and continuity | newly added | — | saving UI state (drafts, filters, toggles) so it survives leaving or reloading | good: a half-typed note is still there. bad: filters reset on every visit |
| 24 | 状态恢复 | state restoration | state and continuity | newly added | — | bringing saved state back when the app or page returns | good: reopen where you left off. bad: restart from scratch after a reload |
| 25 | 焦点管理 | focus management | state and continuity | newly added | — | moving keyboard and screen-reader focus to the right place when views open, close or change | good: a dialog takes focus and returns it on close. bad: focus lost or stuck behind a modal |
| 26 | 任务恢复延迟 | task resumption lag | state and continuity | newly added | — | the time and effort it takes to pick a task back up after an interruption | good: the app shows where you were. bad: you must find your place again |
| 27 | 优雅降级 | graceful degradation | architecture and reliability | newly added | — | still working, in a simpler way, when a feature or connection fails | good: a fallback that still does the job. bad: a blank or broken screen |
| 28 | 渐进增强 | progressive enhancement | architecture and reliability | newly added | — | starting from a basic version that works everywhere, then adding richer features where supported | good: core task works on any device. bad: nothing works without the newest feature |
| 29 | 本地优先 | local-first | architecture and reliability | newly added | — | data lives on the device first and syncs later | good: instant, works offline. bad: every action waits on the network |
| 30 | 离线优先 | offline-first | architecture and reliability | newly added | — | designed to work without a connection, syncing when one returns | good: clear offline state and later sync. bad: errors when the network drops |
| 31 | 幂等性 | idempotency | architecture and reliability | newly added | — | doing the same action twice has the same result as doing it once | good: a double tap on pay charges once. bad: duplicate orders or entries |
| 32 | 竞态条件 | race condition | architecture and reliability | newly added | — | the result depends on which of two overlapping actions finishes first | good: old responses are ignored when a newer one exists. bad: stale results overwrite fresh ones |
| 33 | 最终一致性 | eventual consistency | architecture and reliability | skipped | backend replication term; the user-facing issue is better named as stale or delayed sync, and local-first / offline-first already cover the design side | copies of data agree after some delay | kept in the table for lookup only; not added as a design word |
| 34 | 有限状态机 | finite-state machine | architecture and reliability | newly added | — | a fixed set of states and the allowed moves between them, so a control cannot land in an impossible state | good: idle, loading, success, error are explicit. bad: flags that combine into broken states |
| 35 | 直接操纵 | direct manipulation | HCI and cognition | already covered | skills/apple-design/motion.md; skills/code-motion-film/reference.md | acting on objects directly, like dragging, instead of through commands | good: the object follows the finger 1:1. bad: typing numbers to move something |
| 36 | 自然映射 | natural mapping | HCI and cognition | newly added | — | controls laid out so their position matches what they control | good: stove knobs match burner positions. bad: a row of identical knobs with no spatial link |
| 37 | 可供性 | affordance | HCI and cognition | already covered | skills/apple-design/foundations.md; skills/ui-critique/SKILL.md | a cue that shows how something can be used, like a raised button that looks pressable | good: controls look actionable. bad: flat text that is secretly a button |
| 38 | 执行鸿沟 | gulf of execution | HCI and cognition | newly added | — | the gap between what the user wants to do and how the interface lets them do it | good: the next step is obvious. bad: the user cannot tell how to start |
| 39 | 评估鸿沟 | gulf of evaluation | HCI and cognition | newly added | — | the gap between what the system did and the user's ability to tell what happened | good: clear feedback and state. bad: no sign whether an action worked |
| 40 | 模式错误 | mode error | HCI and cognition | newly added | — | doing the right action for the wrong mode, like typing while caps lock is on | good: modes are visible or avoided. bad: hidden modes that change what a control does |
| 41 | 认知卸载 | cognitive offloading | HCI and cognition | newly added | — | letting the interface remember or compute so the user does not have to | good: recent items, defaults, saved drafts. bad: making users remember codes or steps |
| 42 | 认知黏滞性 | cognitive viscosity | HCI and cognition | newly added | — | how much effort it takes to make a change (a Cognitive Dimensions term) | good: one edit updates everywhere. bad: the same change must be repeated in many places |
| 43 | 过早承诺 | premature commitment | HCI and cognition | newly added | — | forcing a choice before the user has the information to make it | good: choices can be deferred or changed. bad: a setup wizard demands decisions up front |
| 44 | 信息气味 | information scent | information architecture | newly added | — | how well a label or link hints at what is behind it | good: labels predict the destination. bad: vague labels like 'more' or 'stuff' |
| 45 | 信息觅食 | information foraging | information architecture | newly added | — | the theory of how people hunt for information, following scent like animals follow food | good: each step gives a clear trail. bad: dead ends with no hint where to go next |
| 46 | 渐进式披露 | progressive disclosure | information architecture | already covered | skills/apple-design/foundations.md and review.md | showing the basics first and revealing advanced options on request | good: simple first screen, details one tap away. bad: every option shown at once |
| 47 | 分面导航 | faceted navigation | information architecture | newly added | — | filtering a list by several attributes at once, like price, brand and size | good: filters show counts and combine cleanly. bad: filters that lead to zero results with no warning |
| 48 | 语义距离 | semantic distance | information architecture | newly added | — | how far the words or icons are from the meaning the user has in mind | good: names match user language. bad: internal jargon in labels |
| 49 | 变化盲视 | change blindness | perception and attention | newly added | — | failing to notice a change when it happens during a flicker, cut or while looking elsewhere | good: changes are animated or highlighted. bad: a value updates silently and is missed |
| 50 | 无意视盲 | inattentional blindness | perception and attention | newly added | — | missing something visible because attention is on another task | good: important alerts sit where attention already is. bad: a key notice in a corner nobody watches |
| 51 | 注意力捕获 | attentional capture | perception and attention | newly added | — | something grabbing attention automatically, like sudden motion | good: only real alerts capture attention. bad: decorative motion pulls the eye from the task |
| 52 | 凸显效应 | salience (pop-out) | perception and attention | newly added | — | how much an element stands out from its surroundings | good: one salient primary action. bad: everything loud, so nothing stands out |
| 53 | 图底关系 | figure-ground | perception and attention | newly added | — | which shape reads as the object in front and which as the background | good: cards clearly lift off the page. bad: surfaces blend so layers are unclear |
| 54 | 视觉重量 | visual weight | perception and attention | newly added | — | how heavy an element feels from its size, darkness, color or density | good: weight matches importance and the layout balances. bad: a heavy block pulls the layout to one side |
| 55 | 视觉节奏 | visual rhythm | perception and attention | newly added | — | the repeating pattern of spacing, size and contrast down a page | good: steady spacing with planned changes. bad: random gaps and sizes |
| 56 | 感知均匀性 | perceptual uniformity | perception and attention | newly added | — | steps in color or spacing that look evenly spaced to the eye, not just equal in numbers | good: gray ramps and palettes step evenly. bad: equal numeric steps that look bunched |
| 57 | 菲茨定律 | Fitts's law | ergonomics | newly added | — | time to reach a target depends on its size and distance: bigger and closer is faster | good: large, near targets for common actions. bad: tiny buttons far from the pointer or thumb |
| 58 | 导引定律 | steering law | ergonomics | newly added | — | time to move through a narrow path, like a cascading menu, grows as the path gets longer and narrower | good: menus keep a safe path to submenus. bad: a thin diagonal path that closes the submenu |
| 59 | 光学对齐 | optical alignment | visual craft and type | newly added | — | lining things up by how they look, not by their boxes, like letting a round or pointed shape hang slightly past the edge | good: edges look even. bad: math-aligned shapes that look off |
| 60 | 光学居中 | optical centering | visual craft and type | newly added | — | placing something where it looks centered, like nudging a play triangle right | good: icons look centered in buttons. bad: a play icon that looks left-heavy |
| 61 | 光学尺寸 | optical sizing | visual craft and type | already covered | skills/apple-design/foundations.md (variable fonts with dynamic optical sizes) | adjusting letter shapes for the size they are shown at: sturdier at small sizes, finer at large | good: small text stays readable, big text stays refined. bad: one cut scaled to every size |
| 62 | 字形超调 | overshoot (type) | visual craft and type | newly added | — | round or pointed letters extend slightly past the baseline and cap height so they look the same size as flat letters | good: O and A look level with H. bad: round letters look smaller |
| 63 | 基线对齐 | baseline alignment | visual craft and type | newly added | — | lining text of different sizes or fonts up on the same baseline | good: labels and numbers sit on one line. bad: mixed sizes floating at different heights |
| 64 | 等宽数字 | tabular figures | visual craft and type | already in glossary | glossary #26 tabular figures; rules.md typography checks | digits all the same width, so changing numbers do not shift | good: timers and counters stay still. bad: numbers jitter as they change |
| 65 | 字偶间距 | kerning | visual craft and type | already in glossary | glossary #25 kerning | spacing between single pairs of letters | good: even gaps in headings. bad: awkward gaps like AV or To |
| 66 | 动态字号 | Dynamic Type | accessibility | already covered | skills/apple-design/foundations.md, SKILL.md, macos.md, system-and-platforms.md | the system text-size setting; layouts must grow and reflow with it | good: larger text reflows without clipping. bad: fixed heights that cut off big text |
| 67 | 情境性能力受限 | situational impairment | accessibility | newly added | — | a temporary limit from the situation, like glare, one hand busy, or noise | good: readable in sun, usable one-handed. bad: designs that only work in ideal conditions |
| 68 | 混合主动性交互 | mixed-initiative interaction | AI interaction | newly added | — | user and AI both take turns leading, each acting when it is best placed to | good: AI suggests, user decides. bad: AI acts without a way to steer |
| 69 | 可调节自主性 | adjustable autonomy | AI interaction | newly added | — | letting the user set how much the AI does on its own | good: clear levels from suggest to act. bad: all-or-nothing automation |
| 70 | 信任校准 | trust calibration | AI interaction | newly added | — | helping the user trust the AI as much as it deserves, not more and not less | good: show confidence, sources and limits. bad: confident tone on unsure answers |

## Quoted @poteto terms (context, not part of the 70)

coyote time, hitstop, impact frame (game feel); perceived latency, optimistic UI, graceful degradation, progressive disclosure, information scent (also in Jace's list); liveness, deadlock freedom, linearizability, vacuously true (formal methods / distributed systems). The formal-methods four are not design words for our work and were not added. The three game-feel words are noted only; they were not added this round because they are not in the bookmarked list.

## Overall good / bad

- Good: real, standard terms that name specific craft, especially touch feel (touch slop, hysteresis, pointer capture), motion (interruptible, velocity continuity, object constancy), type craft (optical alignment, optical centering, overshoot, baseline alignment) and attention (change blindness, salience). Naming them makes a critique or brief precise.
- Bad: the post gives no definitions, examples or pictures, so each term needs its own meaning before use. Some are engineering terms (idempotency, race condition, eventual consistency). Comments warn that dumping dozens of terms into one prompt makes the model lose focus or reinvent existing components; pick the 2-3 that hurt most and pair each with a scene and an acceptance check.
