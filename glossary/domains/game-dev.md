# game-dev glossary

308 game-development terms from @ziwenxu_'s vocabulary post (Dec 4, 2026) and the matching z-stack game-audit vocabulary (MIT). Every term has a plain-English definition, where to use it, and a check. Built 2026-12-25 after Jose asked for real glossaries: every listed word defined, clean and organized, readable by any bot building games, interactive visuals or motion.

- source post: https://x.com/ziwenxu_/status/2129076297951322265
- vocabulary with meanings and checks: https://github.com/duolahypercho/z-stack (plugins/z-stack/skills/game-audit/references/vocabulary.md), MIT, Copyright (c) 2026 duola
- atlas of interactive demos: https://gamedev-atlas.pages.dev/
- saved copy: /home/box/shared/articles/2026-12-25-x-ziwenxu_-2129076297951322265.md
- review notes: [visual-refs/2026-12-25-ziwenxu-gamedev-vocab-new08/index.md](../../visual-refs/2026-12-25-ziwenxu-gamedev-vocab-new08/index.md)
- index of all glossaries: [README.md](../README.md)
- Jose's approved core 30 stay unchanged in [glossary.md](../glossary.md). This file is separate.

How to read an entry: **definition** says what the word means, in plain English. **when to use** says where the idea applies, including outside games. **check** is how a builder can tell the thing is actually there.

Use: put the 2 or 3 terms that matter most into a brief or critique, each tied to the moment it applies to and its check. Do not paste the whole list into one prompt.

Count: the post and vocabulary.md each list 308 terms in 19 sections. All 308 are defined here. The Game Dev Atlas home page shows 309 cards; the extra card, Sys Correctness, is defined at the end.

## contents

1. game feel: terms 1-37, 37 terms
2. fun and motivation: terms 38-69, 32 terms
3. responsiveness: terms 70-78, 9 terms
4. interface: terms 79-96, 18 terms
5. multiplayer: terms 97-112, 16 terms
6. systems correctness: terms 113-128, 16 terms
7. testing: terms 129-132, 4 terms
8. performance: terms 133-163, 31 terms
9. light: terms 164-188, 25 terms
10. shadows and darkness: terms 189-199, 11 terms
11. materials and surfaces: terms 200-224, 25 terms
12. reflections: terms 225-230, 6 terms
13. sky, air and water: terms 231-243, 13 terms
14. camera: terms 244-258, 15 terms
15. anti-aliasing and temporal: terms 259-270, 12 terms
16. geometry and detail: terms 271-280, 10 terms
17. nature: terms 281-289, 9 terms
18. audio: terms 290-298, 9 terms
19. production and quality: terms 299-308, 10 terms

## game feel

37 terms.

### 1. Coyote time

- definition: A jump still works for a few frames after walking off a ledge.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Jump pressed 50-150 ms after leaving ground still jumps.

### 2. Jump buffering

- definition: A jump pressed just before landing fires on landing.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Press 50-150 ms before touchdown, jump happens on the landing frame.

### 3. Input buffering

- definition: Any action pressed slightly early is queued, not dropped.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Input log shows early presses executing at the first legal frame.

### 4. Hitstop

- definition: Both attacker and target freeze for a few frames on impact.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Frame-step capture shows 3-6 held frames on a heavy hit.

### 5. Impact frame

- definition: One stylised frame (flash, inverted colours, smear) at the moment of contact.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Frame-step shows a single distinct frame at contact.

### 6. Screen shake / trauma

- definition: Camera shake driven by a decaying trauma value, squared for falloff.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Shake scales with hit size and returns to zero smoothly; off switch for comfort.

### 7. Camera lead / look-ahead

- definition: Camera shifts toward where the player is moving or aiming.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: More screen space ahead of motion than behind.

### 8. Camera damping / smoothing

- definition: Camera follows with a spring or exponential lag, not rigidly.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: No 1-frame snaps; frame-rate independent (same feel at 30 and 120 fps).

### 9. Acceleration curves

- definition: How quickly speed builds from rest.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Time-to-max-speed is a named tunable; plot speed vs time.

### 10. Deceleration / friction curves

- definition: How quickly speed bleeds off on release or turn.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Stop distance and turnaround time are tunables; no ice-skating.

### 11. Air control

- definition: How much the player can steer mid-air.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Air acceleration is a separate tunable from ground.

### 12. Variable jump height

- definition: Releasing jump early cuts the jump short.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Tap vs hold give clearly different apex heights.

### 13. Apex hang / gravity modulation

- definition: Lower gravity near the top of a jump, higher on the way down.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Rise time longer than fall time; fall feels snappy.

### 14. Fast fall

- definition: An input that increases fall speed.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Down-input in air raises terminal velocity.

### 15. Corner correction

- definition: Nudges the player around a ceiling corner instead of bonking.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Clipping a corner by a few px still passes.

### 16. Ledge forgiveness

- definition: Snaps or lifts the player onto a ledge they almost reached.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Near-miss within a set margin climbs.

### 17. Step-up / step offset

- definition: Walks up small steps and kerbs without jumping.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Kerb-height step is climbed without a hitch.

### 18. Slope handling

- definition: Speed, sticking and sliding on inclines.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: No launching off crests, no bouncing down slopes.

### 19. Animation cancelling

- definition: Later frames of an action can be interrupted by another input.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Cancel windows are data, not hard-coded.

### 20. Animation principles

- definition: Anticipation, follow-through, overshoot (from classic animation).
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Wind-up before, settle after, visible in frame-step.

### 21. Squash and stretch

- definition: Deforming a shape to show speed and impact while keeping volume.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Volume roughly constant across squash frames.

### 22. Easing curves

- definition: Non-linear interpolation (ease in/out, back, elastic).
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: No linear tweens on things the player watches.

### 23. Root motion

- definition: Movement driven by the animation's root bone instead of code.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Feet do not slide relative to ground.

### 24. Motion matching

- definition: Picks animation frames from a database to match desired motion.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Transitions without visible blends or pops.

### 25. Inverse kinematics (IK) / foot planting

- definition: Bones solved to reach targets, feet placed on uneven ground.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Feet on stairs and slopes touch the surface.

### 26. Procedural animation

- definition: Motion generated at runtime (legs, tails, look-at).
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Responds to terrain and speed without authored clips.

### 27. Ragdoll / active ragdoll

- definition: Physics-driven body, or physics that tries to hold a pose.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: No explosions, limbs stay inside joint limits.

### 28. Juice

- definition: Lots of small responsive feedback that makes actions satisfying.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Remove it with a switch; the A/B difference should be obvious.

### 29. Feedback layering

- definition: Sound + visual + haptic fired together for one event.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Each important event lists its three channels.

### 30. Haptics / rumble

- definition: Controller vibration matched to events.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Intensity and duration scale with event weight.

### 31. Adaptive triggers

- definition: Trigger resistance that changes with context.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Resistance profiles per weapon or action.

### 32. Aim assist / magnetism

- definition: Slows or bends aim near targets.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Assist strength is tunable and off-able; does not snap through walls.

### 33. Input dead zones / response curves

- definition: Ignore stick drift and shape stick-to-motion mapping.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Radial dead zone, no axis snapping; curve is tunable.

### 34. Turn rate / sensitivity curves

- definition: How fast the camera turns per stick or mouse input.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Separate x/y, acceleration optional, options menu.

### 35. Readability / telegraphing

- definition: The player can see what is about to happen.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Every enemy attack has a wind-up the player can react to.

### 36. Weight / heft

- definition: The sense that things have mass.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Combine accel curves, anticipation, camera and sound; A/B against a weightless version.

### 37. Momentum preservation

- definition: Speed carries through jumps, slides and transitions.
- when to use: Motion and interaction: buttons, cards, transitions, character movement, anything that should feel responsive and weighty.
- check: Speed in = speed out across a chain of moves.

## fun and motivation

32 terms.

### 38. Core loop

- definition: The action repeated every few seconds.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Can be stated in one sentence and is fun on its own.

### 39. Meta loop

- definition: The progression wrapping many core loops (upgrades, unlocks).
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Each session moves it forward.

### 40. Flow

- definition: Challenge matched to skill so the player is absorbed.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Playtest: no long frustration or boredom stretches.

### 41. Emergence

- definition: Interesting outcomes from simple interacting rules.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Testers do things nobody scripted.

### 42. Systemic design

- definition: Objects follow shared rules (fire burns wood everywhere).
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: One rule applies to all matching objects, not special cases.

### 43. Affordance

- definition: What an object lets you do. A ladder affords climbing; a button affords pressing.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Players try the intended action without being told.

### 44. Signifiers

- definition: The cue that shows the affordance (handle, paint, glow).
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Climbable ledges look climbable, consistently.

### 45. Discoverability / secrets

- definition: Rewards for exploring off the path.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Telemetry shows some but not all players find them.

### 46. Variable reward

- definition: Unpredictable rewards that keep players engaged.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Reward distribution is designed, not accidental; avoid exploitative loops.

### 47. Intrinsic vs extrinsic motivation

- definition: Playing for the activity vs for the reward.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Would the player still do it with rewards removed?

### 48. Mastery curve

- definition: How skill grows and stays rewarded.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Experts have more to do than novices.

### 49. Difficulty curve / pacing

- definition: How challenge rises and rests over time.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Plot intensity per minute; peaks have valleys.

### 50. Rubber-banding (difficulty)

- definition: Game quietly helps losers and slows leaders.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Tunable, and not obvious enough to feel unfair.

### 51. Risk vs reward

- definition: Bigger payoff for riskier choices.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: The safe option is never strictly best.

### 52. Meaningful choice

- definition: Options with real trade-offs and visible results.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Players disagree on the best pick.

### 53. Player agency

- definition: The player's actions change the world.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: List what persists from player action.

### 54. Player expression

- definition: Room for personal style (builds, routes, looks).
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Telemetry shows varied strategies.

### 55. Sandbox / toybox

- definition: Open space with tools and no fixed goal.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Fun with no objective active.

### 56. Environmental storytelling

- definition: The world tells the story through placement and detail.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: A tester can retell what happened in a room.

### 57. Ambient life

- definition: Background people, animals, traffic, weather.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: No empty stretches; ambient actors react to the player.

### 58. Points of interest density

- definition: How often something interesting is in view or reach.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Time or distance between POIs along the main routes.

### 59. Weenies / landmarks

- definition: Tall, distinctive objects that pull the player toward them.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Visible from most of the area; testers head to them unprompted.

### 60. Golden path

- definition: The intended main route. It is the route most players are meant to follow through a level or flow.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Walkable end to end; most testers find it.

### 61. Breadcrumbing

- definition: Small cues (lights, pickups, colour) leading along a path.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Testers follow without a marker.

### 62. Onboarding / FTUE

- definition: The first-time user experience.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Time to first fun; drop-off in the first minutes.

### 63. Teach by doing

- definition: Introduce a mechanic in a safe space where using it is required.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: No text wall; failure costs little.

### 64. Diegetic UI

- definition: Information shown inside the world (a watch, a dashboard).
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Readable at play distance and in all light.

### 65. Social presence

- definition: Feeling other players are there.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Visible traces of others (ghosts, messages, shared spaces).

### 66. Collections / completionism

- definition: Sets to complete. Players collect a visible, finite set and want to finish it.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Progress is visible; final items are findable.

### 67. Daily rhythm / day-night routines

- definition: World changes by time of day.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: NPCs, light and traffic differ by hour.

### 68. Photo mode

- definition: Free camera with framing and grading controls.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Pauses sim, hides UI, keeps TAA stable.

### 69. Replayability

- definition: Reasons to play again. Variety, unlocks or new rules that make a second run worth starting.
- when to use: Product and game design: onboarding, progress, rewards, navigation, and anything that should keep someone engaged.
- check: Second-run telemetry and tester intent.

## responsiveness

9 terms.

### 70. Perceived latency

- definition: How slow it feels, not how slow it is.
- when to use: UI and apps: loading, taps, saves, and any action where the wait is felt.
- check: Immediate acknowledgement under 100 ms even if the work takes longer.

### 71. Optimistic UI

- definition: Show the result before the server confirms, roll back on failure.
- when to use: UI and apps: loading, taps, saves, and any action where the wait is felt.
- check: Rollback path exists and is tested.

### 72. Graceful degradation

- definition: Lower quality instead of failing when resources run short.
- when to use: UI and apps: loading, taps, saves, and any action where the wait is felt.
- check: Low-end path runs; nothing hard-crashes.

### 73. Progressive enhancement

- definition: Base experience everywhere, extras where supported.
- when to use: UI and apps: loading, taps, saves, and any action where the wait is felt.
- check: Feature detection, not device lists.

### 74. Skeleton screens / placeholders

- definition: Show the shape of content while it loads.
- when to use: UI and apps: loading, taps, saves, and any action where the wait is felt.
- check: No layout jump when the real content arrives.

### 75. Instant feedback

- definition: Every input gets a response the same frame or next.
- when to use: UI and apps: loading, taps, saves, and any action where the wait is felt.
- check: Frame-step shows a reaction on press.

### 76. Debounce / throttle

- definition: Collapse or rate-limit rapid events.
- when to use: UI and apps: loading, taps, saves, and any action where the wait is felt.
- check: Rapid input does not flood work or double-fire.

### 77. Prefetching

- definition: Load what is likely needed next before it is asked for.
- when to use: UI and apps: loading, taps, saves, and any action where the wait is felt.
- check: Hit rate and wasted bytes measured.

### 78. Loading masking

- definition: Hide loads behind corridors, elevators, fades, squeezes.
- when to use: UI and apps: loading, taps, saves, and any action where the wait is felt.
- check: No visible loading screen on the main path.

## interface

18 terms.

### 79. Progressive disclosure

- definition: Show basics first, details on demand.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: First screen has few choices.

### 80. Information scent

- definition: Labels that tell users they are on the right track.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Testers pick the right menu first time.

### 81. Visual hierarchy

- definition: Size, contrast and position show what matters most.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Blur test: the most important item still stands out.

### 82. Gestalt principles

- definition: Proximity, similarity, alignment group things.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Related controls look related.

### 83. Fitts's law

- definition: Big, close targets are faster to hit.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Frequent actions have large targets near the pointer or thumb.

### 84. Hick's law

- definition: More choices, slower decisions.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Count options per screen; group or hide rare ones.

### 85. Recognition over recall

- definition: Show options instead of making users remember them.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: No hidden commands needed for core tasks.

### 86. Consistency / standards

- definition: Same thing, same look and place everywhere.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: One confirm button style, one back button place.

### 87. Mental model

- definition: What users believe the system does.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Ask testers to explain it; compare with reality.

### 88. Wayfinding

- definition: Knowing where you are and how to get where you want.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Testers can point toward a goal without the map.

### 89. Minimap / compass

- definition: Small map or bearing strip. A small overview that shows where you are and which way to go.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Readable at a glance; does not replace landmarks.

### 90. Waypoints / markers

- definition: World or screen markers for goals.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Clamp to screen edge, distance shown, occlusion handled.

### 91. Contextual prompts

- definition: "Press X to open" near the object.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Appear only when actionable; match the current input device.

### 92. Focus states / controller navigation

- definition: Every control reachable and visibly focused without a mouse.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Full UI pass with only a gamepad.

### 93. Readable text at distance (legibility)

- definition: Text size for a TV across a room.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Minimum size at 1080p and 4K at couch distance.

### 94. Safe area / overscan

- definition: Keep UI away from screen edges that TVs crop.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: UI inside a 90 % safe frame.

### 95. Accessibility

- definition: Remapping, subtitles, colour-blind modes, motion comfort, hold-to-toggle.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Each option exists and works.

### 96. Localization

- definition: Translated text, formats and layouts.
- when to use: UI/UX for any app, site, dashboard or game menu.
- check: Pseudo-localization with long strings; no clipped text.

## multiplayer

16 terms.

### 97. Client-side prediction

- definition: Client applies its own input immediately.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Own movement feels local at high ping.

### 98. Server reconciliation

- definition: Client replays unacknowledged inputs on top of the server's state.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Corrections are small and smoothed.

### 99. Rubber-banding (network)

- definition: Visible snap back when prediction was wrong.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Rate of corrections above a distance threshold.

### 100. Entity interpolation

- definition: Render others slightly in the past between known snapshots.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Smooth motion at low tick rate.

### 101. Extrapolation / dead reckoning

- definition: Guess others' positions forward from velocity.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Error bound before it snaps.

### 102. Lag compensation / rewind

- definition: Server checks hits against where targets were on the shooter's screen.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Hit registration at high ping; rewind window capped.

### 103. Rollback netcode

- definition: Predict remote input, rewind and resimulate when wrong.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Needs determinism and cheap resim; measure resim frames.

### 104. Authoritative server

- definition: Server decides truth, clients only request.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Client cannot set its own position or score.

### 105. Tick rate

- definition: Simulation and send rate per second.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Stated; bandwidth and CPU measured at that rate.

### 106. Snapshot compression / delta encoding

- definition: Send only changes since an acked state.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Bytes per snapshot vs full state.

### 107. Interest management / relevancy

- definition: Send each client only what concerns it.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Bytes per client stay flat as world grows.

### 108. Jitter buffer

- definition: Small delay that absorbs uneven packet arrival.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Smooth playback under simulated jitter.

### 109. Clock synchronization

- definition: Client and server agree on time.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Offset and drift measured.

### 110. Input-to-photon latency

- definition: Time from button press to pixels changing.
- when to use: Games and live apps where more than one person or machine shares state.
- check: High-speed camera or latency tester; report ms.

### 111. Bandwidth budget

- definition: Max bytes per second per client.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Worst-case scene stays under it.

### 112. Cheat resistance

- definition: Hiding information and validating actions server-side.
- when to use: Games and live apps where more than one person or machine shares state.
- check: Client never receives what it should not see.

## systems correctness

16 terms.

### 113. Liveness

- definition: Something good eventually happens.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Every request eventually completes or fails.

### 114. Deadlock freedom

- definition: No set of tasks waits on each other forever.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Consistent lock order; timeouts.

### 115. Livelock

- definition: Tasks keep running but make no progress.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Progress counters, not just CPU use.

### 116. Starvation

- definition: One task never gets a turn. A task keeps getting skipped while others are served, so it never finishes.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Fairness or max wait time.

### 117. Race conditions

- definition: Result depends on timing between threads.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Thread sanitizer; stress tests.

### 118. Linearizability

- definition: Each operation appears to happen at one instant in real-time order.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: History checker on concurrent ops.

### 119. Serializability

- definition: Concurrent transactions equal some serial order.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Conflict tests.

### 120. Eventual consistency

- definition: Replicas agree once updates stop.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Convergence test after partition.

### 121. Idempotency

- definition: Doing it twice equals doing it once.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Replay every message twice in tests.

### 122. Atomicity

- definition: All or nothing. An operation either fully happens or does not happen at all, never halfway.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Crash mid-operation leaves no half state.

### 123. Determinism

- definition: Same inputs give the same outputs.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Run twice, hash state each frame, compare.

### 124. Fixed timestep

- definition: Simulation advances in constant steps decoupled from frame rate.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Same result at 30 and 144 fps; render interpolates.

### 125. Floating-point determinism

- definition: Identical float results across machines and builds.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Cross-platform state hashes; strict float flags or fixed point.

### 126. Large-world coordinates / origin rebasing

- definition: Keep numbers near zero far from the origin.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: No jitter at the world's far edge; 64-bit or camera-relative positions.

### 127. Invariants

- definition: Facts that must always hold.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Asserted in code and tests.

### 128. Vacuously true

- definition: A check that passes because it tested nothing.
- when to use: Games and engineering: state, concurrency, saves, and checks that must not pass by testing nothing.
- check: Every gate reports how many items it checked; zero is a failure.

## testing

4 terms.

### 129. Fuzzing

- definition: Random or mutated inputs to find crashes.
- when to use: QA for games, apps and visual builds.
- check: Runs in CI with a corpus.

### 130. Property-based testing

- definition: Assert rules over generated inputs.
- when to use: QA for games, apps and visual builds.
- check: Properties stated; shrinking finds minimal failures.

### 131. Golden / snapshot tests

- definition: Compare output to a stored known-good result.
- when to use: QA for games, apps and visual builds.
- check: Update only with review; tolerance stated.

### 132. Regression gates

- definition: CI fails when a metric gets worse.
- when to use: QA for games, apps and visual builds.
- check: Threshold, baseline and owner named; never loosened to pass.

## performance

31 terms.

### 133. Frame budget

- definition: Time allowed per frame (16.6 ms at 60 fps, 8.3 at 120).
- when to use: Apps, motion exports and games that must stay smooth.
- check: Per-pass timings sum under it.

### 134. Frame pacing

- definition: Frames delivered at even intervals.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Frame-time graph is flat, not alternating.

### 135. Percentile frame times (p99 / 1 % lows)

- definition: Worst frames, not averages. Judge smoothness by the slowest frames, because those are the hitches people feel.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Report p50, p99, max.

### 136. Hitches / stutter

- definition: Single long frames. One frame takes much longer than the ones around it, so motion jumps.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Count frames over 2x budget per minute.

### 137. CPU-bound vs GPU-bound

- definition: Which side limits the frame.
- when to use: Apps, motion exports and games that must stay smooth.
- check: GPU timer vs CPU frame time; lower resolution and see if fps changes.

### 138. Bandwidth-bound / fill-rate-bound

- definition: Memory traffic or pixel writes limit the GPU.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Scales with resolution and target formats.

### 139. Draw calls

- definition: CPU commands to draw. Each call asks the graphics card to draw something; too many slow the CPU.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Count per frame.

### 140. State changes

- definition: Pipeline, material and buffer switches between draws.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Sort by state; count switches.

### 141. Instancing / batching

- definition: Many objects in one draw. Drawing many copies or objects together so the CPU sends fewer commands.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Draws per unique mesh.

### 142. GPU-driven rendering

- definition: GPU culls and builds its own draw list.
- when to use: Apps, motion exports and games that must stay smooth.
- check: CPU cost flat as object count grows.

### 143. Indirect draws

- definition: Draw arguments written by the GPU.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Used with GPU culling.

### 144. LOD (level of detail)

- definition: Simpler meshes far away. Show a simpler version of an object when it is far away and detail would not be seen.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Triangle count vs distance; no visible pops.

### 145. HLOD

- definition: Merge groups of far objects into one proxy.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Far draw count; transition seams.

### 146. Impostors

- definition: Billboards or baked cards standing in for far meshes.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Silhouette and lighting match at switch distance.

### 147. Culling (frustum, occlusion, distance, small-object)

- definition: Skip what cannot be seen. Do not draw objects that are off screen, hidden, too far, or too small to matter.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Drawn vs total objects per view.

### 148. Hierarchical Z-buffer (HZB)

- definition: Depth pyramid for fast occlusion tests.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Occluded objects skipped; no popping on camera cuts.

### 149. Streaming

- definition: Load and unload data as the player moves.
- when to use: Apps, motion exports and games that must stay smooth.
- check: No hitches crossing cells; memory stays bounded.

### 150. Asset compression (texture, mesh)

- definition: BC/ASTC textures, quantized meshes.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Memory and load time vs quality.

### 151. Shader precompilation / pipeline cache

- definition: Build GPU pipelines before they are needed.
- when to use: Apps, motion exports and games that must stay smooth.
- check: No first-use hitch.

### 152. Shader permutations

- definition: Variants per feature combination.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Count; prune unused.

### 153. Register pressure / occupancy

- definition: Too many registers per thread means fewer threads in flight.
- when to use: Apps, motion exports and games that must stay smooth.
- check: GPU profiler occupancy per pass.

### 154. Async compute

- definition: Compute work overlapped with graphics.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Overlap visible in a GPU timeline.

### 155. Time slicing / amortization

- definition: Spread expensive work across frames.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Per-frame cost bounded; latency of the result acceptable.

### 156. Job system / multithreading

- definition: Split CPU work into parallel jobs.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Core utilization; main-thread time.

### 157. Data-oriented design / cache locality

- definition: Lay out data for how it is processed.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Cache misses; struct-of-arrays where hot.

### 158. Memory pools / allocation-free frames

- definition: No heap allocations during a steady frame.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Allocation counter per frame is zero.

### 159. Dynamic resolution / upscaling

- definition: Lower render resolution under load, upscale.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Holds frame time; quality floor stated.

### 160. Variable rate shading (VRS)

- definition: Shade fewer pixels in low-detail regions.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Savings vs visible blur.

### 161. Profiling / GPU timers

- definition: Measured cost per pass. Measure how long each part of a frame takes, instead of guessing.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Timers around every pass; report per path.

### 162. Overdraw

- definition: Pixels shaded more than once.
- when to use: Apps, motion exports and games that must stay smooth.
- check: Overdraw view; transparent layers counted.

### 163. Thermal throttling

- definition: Device slows down when hot. When a phone or laptop gets hot, it lowers its speed, so performance drops over time.
- when to use: Apps, motion exports and games that must stay smooth.
- check: 20+ minute soak test; sustained, not first-minute, numbers.

## light

25 terms.

### 164. PBR (physically based rendering)

- definition: Lighting and materials that follow physics and conserve energy.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Material values inside real-world ranges.

### 165. Linear colour space

- definition: Lighting maths on linear values, gamma only at output.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Textures tagged sRGB vs linear correctly.

### 166. HDR rendering

- definition: Light values beyond 0-1, tone-mapped at the end.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Float render targets; sun and sky at real ratios.

### 167. Global illumination (GI)

- definition: Light bouncing off surfaces onto others.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Coloured bounce under overhangs and in rooms.

### 168. Multi-bounce GI

- definition: More than one bounce. Indirect light that has bounced off more than one surface before reaching the eye.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Interiors not black away from openings.

### 169. Path tracing

- definition: Random light paths per pixel, the reference for correct light.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Converges to ground truth; use to judge real-time approximations.

### 170. Ray tracing (hardware ray queries)

- definition: GPU tests rays against scene geometry.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Feature switch; cost per ray type.

### 171. BVH / BLAS / TLAS

- definition: Bounding-volume trees for ray tracing (per mesh / per scene).
- when to use: 3D scenes, shaders and rendered visuals.
- check: Build and refit cost per frame.

### 172. Radiance cache / irradiance cache

- definition: Stored lighting reused across pixels and frames.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Lag on light changes; leaks.

### 173. DDGI (dynamic diffuse GI probes)

- definition: Grid of probes updated by rays.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Light leaks through thin walls.

### 174. Surfels

- definition: Small surface discs caching lighting.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Coverage and stability.

### 175. Voxel GI

- definition: Lighting traced through a voxel copy of the scene.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Resolution vs leaks.

### 176. Screen-space GI (SSGI)

- definition: Bounce from what is on screen only.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Disappears at screen edges and behind objects.

### 177. ReSTIR (DI / GI)

- definition: Reuses good light samples across pixels and frames.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Many-light scenes converge with low noise.

### 178. Importance sampling

- definition: Shoot more rays where light contributes most.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Noise per sample count.

### 179. Next-event estimation

- definition: Sample lights directly at each bounce.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Small bright lights converge fast.

### 180. Russian roulette

- definition: Randomly end low-value paths, unbiased.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Same mean, less cost.

### 181. Light probes / reflection probes

- definition: Baked or captured lighting at points.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Placement density; blend seams.

### 182. Image-based lighting (IBL)

- definition: Lighting from an environment image.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Pre-filtered by roughness; matches sky.

### 183. Area lights

- definition: Lights with size, giving soft highlights and shadows.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Highlight shape matches emitter.

### 184. Photometric lights / IES profiles

- definition: Real lamp intensity and beam shape.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Lumens/candela, IES pattern on walls.

### 185. Light clustering / tiled lighting

- definition: Bin lights per screen tile or 3D cluster.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Overflow per cluster; cost vs light count.

### 186. Emissive surfaces

- definition: Surfaces that give off light.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Do they light their surroundings or only glow?

### 187. Caustics

- definition: Focused light through or off water and glass.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Present where expected; not noisy.

### 188. Physically based sun and sky intensity

- definition: Real lux values for sun and sky.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Sun:sky ratio at the time and place; exposure in EV.

## shadows and darkness

11 terms.

### 189. Shadow maps

- definition: Depth from the light's view.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Resolution per metre on screen.

### 190. Cascaded shadow maps

- definition: Several shadow maps at growing distances.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Cascade seams; far shadow quality.

### 191. Virtual shadow maps

- definition: Very large sparse shadow map paged on demand.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Page budget; cache invalidation cost.

### 192. Ray-traced shadows

- definition: Shadows by tracing to the light.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Soft penumbra by light size; denoise stability.

### 193. PCF / PCSS soft shadows

- definition: Filtered and contact-hardening soft shadows.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Sharp at contact, soft far away.

### 194. Contact shadows

- definition: Short screen-space rays for small-scale shadows.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Objects sit on the ground.

### 195. Shadow bias / acne / peter-panning

- definition: Offset to stop self-shadow stripes, too much and shadows detach.
- when to use: 3D scenes, shaders and rendered visuals.
- check: No stripes, no floating.

### 196. Ambient occlusion (SSAO / GTAO / RTAO)

- definition: Darkening in creases where sky light is blocked.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Subtle, only on indirect light.

### 197. Specular occlusion

- definition: Reflections dimmed in occluded areas.
- when to use: 3D scenes, shaders and rendered visuals.
- check: No glowing reflections in crevices.

### 198. Bent normals

- definition: The average unoccluded direction, for better AO and lighting.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Used in indirect lookup.

### 199. Capsule shadows (characters)

- definition: Soft character shadows from capsule proxies.
- when to use: 3D scenes, shaders and rendered visuals.
- check: Characters grounded in indirect light.

## materials and surfaces

25 terms.

### 200. BRDF

- definition: How a surface reflects light by direction.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: One model used consistently.

### 201. GGX / microfacet model

- definition: Standard specular model with long highlight tails.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Roughness maps to highlight size sensibly.

### 202. Multi-scatter / energy compensation

- definition: Restores energy lost at high roughness.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Rough metals not too dark.

### 203. Clear coat

- definition: Second specular layer (car paint, varnish).
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Two highlights visible.

### 204. Sheen

- definition: Soft rim reflection of cloth and velvet.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Rim brightening at grazing angles.

### 205. Anisotropy

- definition: Stretched highlights (brushed metal, hair).
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Highlight follows the tangent direction.

### 206. Subsurface scattering (SSS)

- definition: Light entering and exiting elsewhere (skin, wax, leaves).
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Red ears in backlight; soft shadow edges on skin.

### 207. Translucency / transmission

- definition: Light passing through thin or clear surfaces.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Backlit leaves glow.

### 208. Thin-film interference

- definition: Rainbow tints (soap, oil, coated lenses).
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Hue shifts with angle.

### 209. Fresnel

- definition: Reflections stronger at grazing angles.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Water and floors mirror-like at low angles.

### 210. Roughness / metalness workflow

- definition: Standard PBR texture set. A standard way to describe a surface with a base colour, a roughness map and a metalness map.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Metal is 0 or 1 except at transitions; albedo in valid range.

### 211. Normal mapping

- definition: Per-pixel surface direction from a texture.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Correct tangent space; no inverted green channel.

### 212. Parallax occlusion mapping (POM)

- definition: Fake depth by marching a height map.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Silhouettes stay flat; cost per pixel.

### 213. Displacement / tessellation

- definition: Real geometry moved by a height map.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Silhouettes show the detail.

### 214. Detail maps

- definition: Small tiling textures added up close.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Fade in at near distance.

### 215. Triplanar mapping

- definition: Project textures from three axes, no UVs.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: No stretching on cliffs; blend zones.

### 216. Texture bombing / anti-tiling

- definition: Randomize tiles to hide repetition.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: No visible grid from a distance.

### 217. Decals

- definition: Projected details (stains, cracks, markings).
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Sort order; no stretching on edges.

### 218. Weathering / wear masks

- definition: Dirt, rust and wear where they would form.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Driven by curvature, AO, height, exposure.

### 219. Wetness / puddles

- definition: Darker albedo, lower roughness, standing water.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Puddles in low spots only.

### 220. Snow / dust accumulation

- definition: Build-up on upward faces. Snow and dust settle on surfaces that face upward.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Driven by world normal and occlusion.

### 221. Texel density

- definition: Texture pixels per metre. How many texture pixels cover a given real-world size, kept consistent across objects.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Consistent across neighbouring assets.

### 222. Virtual texturing

- definition: Page huge textures on demand.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Page-in lag; feedback cost.

### 223. Scanned / photogrammetry materials

- definition: Captured from real surfaces.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Lighting removed from albedo.

### 224. Material layering / blending

- definition: Combine materials by masks. Mix two or more materials on one surface using masks, such as dirt in cracks.
- when to use: 3D scenes, shaders, product renders and textured visuals.
- check: Blends follow height, not linear fades.

## reflections

6 terms.

### 225. Screen-space reflections (SSR)

- definition: Reflect what is on screen. Reflections made from what is already drawn on screen, so anything off screen cannot appear in them.
- when to use: 3D scenes, shaders and glossy surfaces.
- check: Missing reflections at edges; needs fallback.

### 226. Ray-traced reflections

- definition: Trace reflected rays. Reflections found by tracing rays into the scene, including things outside the current view.
- when to use: 3D scenes, shaders and glossy surfaces.
- check: Cost per roughness; denoise stability.

### 227. Planar reflections

- definition: Render the scene mirrored for flat surfaces.
- when to use: 3D scenes, shaders and glossy surfaces.
- check: Doubles draw cost; use sparingly.

### 228. Reflection probes / box projection

- definition: Cube maps fitted to rooms. Stored images of the surroundings, corrected so reflections line up with the room.
- when to use: 3D scenes, shaders and glossy surfaces.
- check: Reflections line up with walls.

### 229. Glossy reflections

- definition: Blurred by roughness. Reflections that blur as the surface gets rougher.
- when to use: 3D scenes, shaders and glossy surfaces.
- check: Blur grows with roughness and distance.

### 230. Hybrid reflections

- definition: SSR, then ray trace, then probe fallback.
- when to use: 3D scenes, shaders and glossy surfaces.
- check: No visible seams between tiers.

## sky, air and water

13 terms.

### 231. Physically based sky / atmospheric scattering

- definition: Sky colour from Rayleigh and Mie scattering.
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: Matches time of day and sun height.

### 232. Aerial perspective

- definition: Distant objects fade toward sky colour.
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: Far hills bluer and lighter.

### 233. Volumetric fog / froxels

- definition: Fog in a frustum-aligned 3D grid.
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: Light shafts and local lights in fog.

### 234. God rays / light shafts

- definition: Visible beams through gaps. Beams of light made visible by haze or dust, often coming through gaps.
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: Come from volumetrics, not a post effect, where possible.

### 235. Volumetric clouds

- definition: Raymarched 3D clouds. Clouds drawn as a 3D volume of density, not as a flat picture.
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: Lit from the sun; shadows on ground.

### 236. Participating media

- definition: Anything light scatters through (fog, smoke, water).
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: Absorption and scattering coefficients stated.

### 237. Height fog

- definition: Fog thicker near the ground.
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: Falloff with height.

### 238. Rain / rain streaks / splashes

- definition: Particles plus wet surfaces.
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: Streaks lit by lights; splashes on ground.

### 239. FFT ocean

- definition: Wave spectrum simulated by Fourier transform.
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: Wind speed and fetch drive the spectrum; no visible tiling.

### 240. Foam / whitecaps

- definition: White water on crests and shores.
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: From wave steepness, decays over time.

### 241. Shoreline wetness

- definition: Darker, glossier sand above the waterline.
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: Band follows wave reach.

### 242. Underwater scattering / absorption

- definition: Colour shift and murk with depth.
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: Reds vanish first; visibility in metres.

### 243. Refraction

- definition: Bending of light through water and glass.
- when to use: 3D environments, backgrounds and atmospheric visuals.
- check: Distortion strength matches depth.

## camera

15 terms.

### 244. Tone mapping (ACES / AgX)

- definition: Maps HDR light to display range.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Highlights roll off without hue shifts.

### 245. Exposure / eye adaptation

- definition: Auto brightness like an eye or camera.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Speed and limits in EV; no pumping.

### 246. Colour grading / LUT

- definition: Final colour look. The final colour treatment of an image, often stored in a lookup table.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Applied after tone mapping; neutral LUT is identity.

### 247. White balance

- definition: Neutral greys under the scene's light.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Grey card reads grey.

### 248. Physical camera (aperture, shutter, ISO)

- definition: Exposure and effects from real camera settings.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: DOF and blur follow the settings.

### 249. Depth of field / bokeh

- definition: Focus falloff and blurred highlight shapes.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Foreground and background handled; no halos.

### 250. Motion blur

- definition: Blur from movement during exposure.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Per-object; shutter-based length.

### 251. Bloom / glare

- definition: Bright light spreading. Bright areas spill a soft glow into nearby pixels.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Energy-conserving and subtle.

### 252. Lens flare

- definition: Internal lens reflections from bright sources.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Only when a bright source is on screen.

### 253. Chromatic aberration

- definition: Colour fringes at edges. Red, green and blue separate slightly, usually toward the edges of the frame.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Subtle, edges only; off switch.

### 254. Vignetting

- definition: Darker corners. The corners of the image are darker than the centre, which can guide attention inward.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Subtle.

### 255. Film grain / sensor noise

- definition: Fine noise like real cameras.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Luminance-weighted, temporally varying.

### 256. Lens distortion

- definition: Barrel or pincushion. Straight lines bend outward (barrel) or inward (pincushion), like a real lens.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Matched to the reference lens.

### 257. Halation

- definition: Red glow around bright edges from film.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Only for film looks.

### 258. Image stability

- definition: No flicker, crawl or swimming.
- when to use: Camera moves in motion pieces, 3D scenes and games.
- check: Static camera capture over seconds is stable.

## anti-aliasing and temporal

12 terms.

### 259. TAA (temporal anti-aliasing)

- definition: Jitter and accumulate frames.
- when to use: Rendering and motion export, where edges, flicker and upscaling show.
- check: Stable edges without blur.

### 260. TAAU / temporal upscaling

- definition: TAA that also raises resolution.
- when to use: Rendering and motion export, where edges, flicker and upscaling show.
- check: Detail at upscaled output vs native.

### 261. MSAA / FXAA / SMAA

- definition: Multisample and post-process AA.
- when to use: Rendering and motion export, where edges, flicker and upscaling show.
- check: Cost and quality vs TAA.

### 262. Ghosting

- definition: Trails behind moving objects from stale history.
- when to use: Rendering and motion export, where edges, flicker and upscaling show.
- check: Capture a moving object on a contrasting background.

### 263. Disocclusion

- definition: Newly revealed pixels have no history.
- when to use: Rendering and motion export, where edges, flicker and upscaling show.
- check: Noisy or blurry edges behind moving objects.

### 264. Motion vectors

- definition: Per-pixel motion for temporal effects.
- when to use: Rendering and motion export, where edges, flicker and upscaling show.
- check: Correct for skinned, animated and vertex-moved geometry.

### 265. Denoising (SVGF / a-trous)

- definition: Clean noisy ray-traced results.
- when to use: Rendering and motion export, where edges, flicker and upscaling show.
- check: Detail preserved; no blotches; history stable.

### 266. Specular aliasing

- definition: Shimmering highlights on bumpy shiny surfaces.
- when to use: Rendering and motion export, where edges, flicker and upscaling show.
- check: Roughness raised from normal variance (Toksvig / LEAN).

### 267. Mip mapping

- definition: Pre-filtered smaller textures for distance.
- when to use: Rendering and motion export, where edges, flicker and upscaling show.
- check: No moiré far away.

### 268. Anisotropic filtering

- definition: Sharp textures at grazing angles.
- when to use: Rendering and motion export, where edges, flicker and upscaling show.
- check: 8-16x on ground.

### 269. Temporal stability / flicker

- definition: Frame-to-frame changes on static scenes.
- when to use: Rendering and motion export, where edges, flicker and upscaling show.
- check: Frame difference on a still camera near zero.

### 270. Blue noise / dithering

- definition: Noise with no low-frequency clumps.
- when to use: Rendering and motion export, where edges, flicker and upscaling show.
- check: Used for sampling and banding removal.

## geometry and detail

10 terms.

### 271. Virtualized geometry / meshlets

- definition: Tiny clusters streamed and culled on the GPU.
- when to use: 3D models and scenes.
- check: Triangle density near one per pixel.

### 272. Mesh shaders

- definition: GPU stage that emits meshlets directly.
- when to use: 3D models and scenes.
- check: Hardware support and fallback.

### 273. Alpha to coverage

- definition: MSAA-friendly cutout edges. A way to draw cut-out edges, like leaves or fences, so they stay smooth under MSAA.
- when to use: 3D models and scenes.
- check: Soft foliage edges without sorting.

### 274. Alpha testing vs alpha blending

- definition: Cut out vs see-through. Alpha testing cuts a pixel fully in or out; alpha blending lets it be partly see-through.
- when to use: 3D models and scenes.
- check: Cutouts for foliage, blend only for glass and particles.

### 275. Order-independent transparency

- definition: Correct layering without sorting.
- when to use: 3D models and scenes.
- check: Overlapping glass and smoke look right.

### 276. Hair and fur strands

- definition: Individual strands or cards.
- when to use: 3D models and scenes.
- check: Shading model and LOD.

### 277. Cloth simulation

- definition: Fabric moved by physics. Fabric that moves under physics, such as a flag, cape or curtain.
- when to use: 3D models and scenes.
- check: No tunnelling; stable at frame drops.

### 278. Skinning / blend shapes

- definition: Bone and morph deformation. Skinning moves a mesh with bones; blend shapes morph it between stored shapes, such as facial expressions.
- when to use: 3D models and scenes.
- check: Volume at joints; corrective shapes.

### 279. Silhouette detail

- definition: Shape against the sky or background.
- when to use: 3D models and scenes.
- check: No straight lines where real things are irregular.

### 280. Bevelled edges / edge wear

- definition: Rounded edges that catch light.
- when to use: 3D models and scenes.
- check: Highlight on every hard edge.

## nature

9 terms.

### 281. Foliage translucency

- definition: Light through leaves. Light passes through thin leaves, so they glow when lit from behind.
- when to use: 3D environments and background worlds.
- check: Backlit canopy glows yellow-green.

### 282. Wind animation (trunk, branch, leaf)

- definition: Layered sway at different frequencies.
- when to use: 3D environments and background worlds.
- check: Gusts propagate; no synchronized swaying.

### 283. Grass blades

- definition: Individual blades or clumps, not flat cards.
- when to use: 3D environments and background worlds.
- check: Density and LOD vs distance.

### 284. Procedural scattering

- definition: Rules place rocks, plants and debris.
- when to use: 3D environments and background worlds.
- check: Slope, height, moisture and spacing rules.

### 285. Biome / ecotope rules

- definition: Which plants grow where. Rules that decide which plants and ground cover appear in each kind of place.
- when to use: 3D environments and background worlds.
- check: Matches real species distributions for the place.

### 286. Tree growth models (space colonization, L-systems)

- definition: Grow branching structure procedurally.
- when to use: 3D environments and background worlds.
- check: Branch angles and taper match the species.

### 287. Leaf litter

- definition: Fallen leaves under trees. Fallen leaves scattered under trees, which make the ground look lived-in.
- when to use: 3D environments and background worlds.
- check: Density follows canopy and wind.

### 288. Terrain blending

- definition: Rocks and objects merging into ground.
- when to use: 3D environments and background worlds.
- check: No hard line where object meets terrain.

### 289. Erosion / hydrology

- definition: Terrain shaped by water flow.
- when to use: 3D environments and background worlds.
- check: Valleys drain; rivers run downhill.

## audio

9 terms.

### 290. Spatial audio / HRTF

- definition: 3D positioning, head-related transfer for headphones.
- when to use: Sound design for games, motion pieces and UI feedback.
- check: Above/below and front/back distinguishable.

### 291. Occlusion / obstruction

- definition: Muffling by walls and objects.
- when to use: Sound design for games, motion pieces and UI feedback.
- check: Low-pass through walls.

### 292. Reverb zones / convolution reverb

- definition: Room acoustics. Reverb that changes by room, using a recording of how that space echoes.
- when to use: Sound design for games, motion pieces and UI feedback.
- check: Street, tunnel and room sound different.

### 293. Doppler effect

- definition: Pitch shift from relative motion.
- when to use: Sound design for games, motion pieces and UI feedback.
- check: Passing cars.

### 294. Ambience beds

- definition: Layered background sound per area.
- when to use: Sound design for games, motion pieces and UI feedback.
- check: Never silent; smooth crossfades.

### 295. Randomized variation (pitch, volume)

- definition: Small random changes to pitch and volume each time a sound plays, so the same sound repeated back to back does not sound like a machine gun.
- when to use: Sound design for games, motion pieces and UI feedback.
- check: No identical back-to-back samples.

### 296. Audio LOD

- definition: Cheaper sound far away. A sound uses a simpler, cheaper version when it is far from the listener.
- when to use: Sound design for games, motion pieces and UI feedback.
- check: Voice count vs distance.

### 297. Adaptive / dynamic music

- definition: Music follows game state. Music that changes layers or intensity to follow what is happening.
- when to use: Sound design for games, motion pieces and UI feedback.
- check: Transitions on beat; layers by intensity.

### 298. Sound priority / voice limiting

- definition: Cap simultaneous sounds by importance.
- when to use: Sound design for games, motion pieces and UI feedback.
- check: Important sounds never culled.

## production and quality

10 terms.

### 299. Kill switches / feature flags

- definition: Turn a feature off to get the old output.
- when to use: Process and QA: comparing versions, flags, reviews and regressions.
- check: Off equals previous output.

### 300. A/B captures

- definition: Matched before and after images.
- when to use: Process and QA: comparing versions, flags, reviews and regressions.
- check: Same pose, time, settings and build flags.

### 301. Blind review

- definition: Judges pick without knowing which is new.
- when to use: Process and QA: comparing versions, flags, reviews and regressions.
- check: Randomized, labels hidden, verdict recorded.

### 302. Reference matching (photo targets)

- definition: Compare against real photos.
- when to use: Process and QA: comparing versions, flags, reviews and regressions.
- check: Side by side at the same view and light.

### 303. Look development

- definition: Tuning materials and light in a controlled scene.
- when to use: Process and QA: comparing versions, flags, reviews and regressions.
- check: Turntable under neutral and target light.

### 304. Telemetry / heatmaps

- definition: Record where players go and what they do.
- when to use: Process and QA: comparing versions, flags, reviews and regressions.
- check: Privacy reviewed; question decided before collecting.

### 305. Playtesting

- definition: Watch real players. Watch real players use the game and note where they struggle, get lost, or have fun.
- when to use: Process and QA: comparing versions, flags, reviews and regressions.
- check: Observe silently; note where they stall.

### 306. Crash reporting

- definition: Automatic crash capture with stacks.
- when to use: Process and QA: comparing versions, flags, reviews and regressions.
- check: Symbolicated; grouped; rate per session.

### 307. Bisecting regressions

- definition: Binary search over commits for the one that broke it.
- when to use: Process and QA: comparing versions, flags, reviews and regressions.
- check: Reproducible test first.

### 308. Visual regression testing

- definition: Automated image comparison in CI.
- when to use: Process and QA: comparing versions, flags, reviews and regressions.
- check: Tolerance and masked regions stated.

## atlas extra card

### 309. Sys Correctness (systems correctness)

- definition: The rules that keep a game's state legal. Duplicated, reordered or lost messages must not push a value negative, freeze a lobby, or leave an action half finished.
- when to use: Games and live apps where messages can arrive twice, late, or out of order.
- check: Inject faults such as duplicated and reordered messages. Illegal states are rejected, and every lobby still finishes.
- note: This is the atlas card for the systems-correctness section as a whole. It is not a 309th vocabulary term. The section's own terms (liveness, deadlock freedom, and the rest) are defined above.
