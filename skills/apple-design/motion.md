# apple-design references: motion, gestures, haptics

Tags as in foundations.md.

## 1. motion principles from Apple

[justinwetch, Motion]:
- Add motion purposefully. Gratuitous or excessive animation distracts and can cause physical discomfort.
- Make motion optional: never the only way to communicate important information. Supplement it with haptics and audio.
- In non-game apps, make feedback realistic and consistent with gestures and expectations. Keep feedback animations brief and precise.
- In apps, generally avoid animating frequently repeated custom interactions.
- As much as possible, let people cancel an animation rather than wait for it to finish.
- Consider animated SF Symbols where useful.
- Games: consistent **30 to 60 fps** typically gives smooth motion; let people customize visual quality for performance or battery.
- visionOS: avoid motion at the edges of the field of view; if peripheral motion is needed, match its brightness to the surroundings. For large virtual objects that block most passthrough, raise translucency or lower contrast. Consider fading an object out before relocating it and back in after, when the travel communicates nothing.
- watchOS: layout and appearance animations include built-in easing that can't be turned off or customized.

## 2. fluid motion on the web (emilkowalski)

emil translates Apple's WWDC talks, chiefly *Designing Fluid Interfaces* (WWDC 2018), to CSS, Pointer Events and spring libraries. Through-line: motion starts from the current on-screen value, inherits the user's velocity, projects momentum forward, and can be grabbed and reversed at any instant [emil].

**Response** [emil]
- Respond on pointer-down, not on release. Waiting for click or touch-up feels dead.
- Audit debounces, artificial timers, transition waits and the ~300 ms tap delay. Anything on the input path that isn't essential is a regression.
- Feedback is continuous during the interaction: a drag, slider or drawer updates 1:1 with the pointer the whole way, never only at the end.
- Pressed button example: `transform: scale(0.97)` with `transition: transform 100ms ease-out`.

**Direct manipulation** [emil]
- Touch and content move together. Keep the element glued to the finger and respect the grab offset; snapping to the element's center on grab breaks the illusion.
- Use Pointer Events with `setPointerCapture` so tracking continues outside the element.
- Keep a short history of recent pointer positions and times, to know velocity at release.

**Interruptibility** [emil]: "the single most important principle".
- Every animation can be interrupted and redirected at any moment. A closing modal grabbed again follows the finger instead of finishing first.
- Never lock out input during a transition.
- Always animate from the presentation (current) value, never the target value. On interrupt, read the live on-screen transform and start there, or the element jumps.
- Avoid CSS transitions and keyframes for gesture-driven motion; they can't be grabbed and reversed smoothly. Springs animate from the current value.
- When a gesture reverses, blend velocity instead of hard-cutting it; a hard cut is a "brick wall".
- Decompose 2D motion into independent X and Y springs.

**Springs** [emil]
- Apple describes springs with two parameters: **damping ratio** (overshoot; 1.0 is critically damped with no bounce; lower is bouncier) and **response** (how quickly the value reaches the target, in seconds; not a duration, since settle time emerges from the parameters).
- Defaults: start most UI at damping **1.0**. Add bounce, damping about **0.8**, only when the gesture itself carried momentum (flick, throw, drag release).
- Values Apple ships:

| interaction | damping | response |
|---|---|---|
| move / reposition (for example PiP) | 1.0 | 0.4 |
| rotation | 0.8 | 0.4 |
| drawer / sheet | 0.8 | 0.3 |

- Quick reference: default UI spring damping 1.0, response 0.3 to 0.4; momentum spring damping about 0.8, response 0.3 to 0.4.
- Web mapping: Motion's `bounce` + `duration` API maps closely to damping + response. Safe house style: `bounce: 0` by default; reserve bounce for momentum-driven interactions (emil's example uses `bounce: 0.2, duration: 0.4`). Motion's `damping` is a physics coefficient, not Apple's damping ratio.

**Velocity handoff** [emil]: when a gesture ends, the animation continues at the finger's exact velocity. If the spring API wants relative velocity, divide gesture velocity by the remaining distance: `gestureVelocity / (target − current)`. Example: at y=50 going to y=150 with the finger at 50 px/s gives 0.5. Motion takes absolute px/s.

**Momentum projection** [emil], Apple's sample-code form:
`project(v, d) = (v / 1000) * d / (1 − d)`, with `d ≈ 0.998` for normal scroll feel and `0.99` for a snappier feel. Projected endpoint = current position + project(release velocity); snap to the target nearest the projected point, then hand off velocity. The textbook `v²/(2·decel)` is not what Apple ships.

**Spatial consistency** [emil]: enter and exit along the same path (a panel that slides in from the right dismisses to the right). Anchor menus, popovers and sheets to their trigger with `transform-origin`.

**Hint in the direction of the gesture** [emil]: intermediate frames telegraph where things are going; Control Center modules grow up and out toward the finger.

**Rubber-banding** [emil]: at an edge, resist progressively instead of stopping hard. `rubberband(overshoot, dimension, constant = 0.55) = (overshoot × dimension × constant) / (dimension + constant × |overshoot|)`.

**Frame-level smoothness** [emil]: for very fast motion a subtle motion blur or stretch encodes speed. Animate `transform` and `opacity`; add `will-change` only after measuring a problem.

**Multimodal feedback** [emil], from *Designing Audio-Haptic Experiences*:
1. Causality: trigger on the causal event and match the action's physicality.
2. Harmony: visual, sound and haptic fire on the same frame.
3. Utility: reserve haptics and sound for meaningful moments (success, error, commit, snap).

**Process** [emil]: prototype interactively; design interaction and visuals together; review motion in slow motion or frame by frame.

## 3. durations from other sources

| value | what | source |
|---|---|---|
| 0.3 to 0.4 s, cubic-bezier(0.32, 0.72, 0, 1) | suggested UI transition timing | [dickwu, skill suggestion, not Apple text] |
| spring response 0.3, dampingFraction 0.7 | SwiftUI example | [wshobson, code example] |
| press scale 0.95 over 0.1 s, easeInOut | button style example | [wshobson, code example] |
| press scale 0.97 over 100 ms, ease-out | pressed button | [emil] |
| skeleton loading: easeInOut 0.8, repeatForever | loading placeholder | [wshobson, code example] |
| phase animation: scale 1.05, duration 0.5 | emphasis pulse | [wshobson, code example] |

**Disagreement:** emil's press feedback is scale 0.97 in 100 ms ease-out; wshobson's example is scale 0.95 in 0.1 s easeInOut. Neither is Apple text. Our own app-motion house rule sets the pressed scale for Jose's apps; see the overlaps section in SKILL.md.

## 4. reduced motion

- emil: reduced motion means a gentler, non-vestibular equivalent, not no feedback. Replace slides, springs and parallax with short opacity cross-fades or static transitions; drop elastic overshoot; keep opacity and color changes that aid comprehension. emil's example: `transition: opacity 200ms ease; transform: none`.
- emil: avoid full-viewport moving backgrounds, slow looping oscillations (near **0.2 Hz**, one cycle per 5 s) and abrupt brightness jumps. Make large moving objects semi-transparent while they travel; fade big surfaces out during a large reposition and back in once settled.
- emil: `prefers-reduced-transparency` raises background opacity and drops blur; `prefers-contrast: more` uses near-solid backgrounds with a defined border.
- justinwetch accessibility: respect Reduce Motion, and provide alternatives to motion-only information.

## 5. gestures

Standard gestures and common actions [justinwetch, Gestures]:

| gesture | supported in | common action |
|---|---|---|
| Tap | all platforms | activate a control; select an item |
| Swipe | all platforms | reveal actions and controls; dismiss views; scroll |
| Drag | all platforms | move a UI element |
| Touch (or pinch) and hold | all except macOS | reveal additional controls |
| Double tap | all platforms | zoom in; zoom out if already zoomed; primary action on Apple Watch Series 9 and Ultra 2 |
| Zoom | all except watchOS | zoom a view; magnify content |
| Rotate | all except watchOS | rotate a selected item |

- Give people more than one way to interact (voice, keyboard, Switch Control).
- Respond to gestures as expected. Don't use familiar gestures for app-unique actions, or unique gestures for standard actions.
- Respond as fast as possible, with immediate feedback that predicts the result.
- Indicate when a gesture isn't available, and why.
- Custom gestures only when necessary; discoverable, easy, distinct, and never the only way to do an important action. Supplement standard gestures, don't replace them (swipe back still keeps the Back button).
- Don't conflict with system gestures.
- iOS, iPadOS: three-finger swipe left undo, right redo; three-finger pinch in copy, out paste; four-finger swipe switches apps (iPadOS only); shake undo/redo.
- macOS: mostly keyboard and mouse; standard gestures work on Magic Trackpad, Magic Mouse and touch-surface controllers.
- visionOS: indirect (look, then tap) and direct (touch) gestures; prefer indirect for UI; avoid gestures needing a specific hand or body position; palm gestures are reserved for system overlays.
- watchOS 11+: double tap scrolls and performs a view's primary action; avoid setting a primary action in views with lists or scroll views.

Gesture feel [emil]:
- Tap: highlight on touch-down, commit on touch-up. About **10 px** of hysteresis or hit padding around the target; allow cancel by dragging away and back.
- Drag or swipe: require about **10 px** of movement before committing to a direction, then track 1:1.
- Detect all plausible gestures in parallel from the first move, then cancel the losers once intent is clear. Avoid recognizers that report only a final state.
- Minimize disambiguation delays; double-tap detection delays single taps, so pay that cost only where double-tap exists.

wshobson: drag, magnification and rotation gestures compose with `.simultaneously` or `.sequenced`; provide visible feedback while a gesture is in progress.

## 6. haptics

[justinwetch, Playing haptics]:
- Use system patterns only for their documented meanings; otherwise use a generic or custom pattern.
- Keep a causal, consistent mapping from action to haptic. Match intensity and sharpness to the animation, and sync sound when useful.
- Avoid frequent or gratuitous haptics. Prefer short events for discrete actions; long-running haptics suit gameplay but dilute meaning in apps.
- Let people mute haptics, and keep the experience usable without them. Don't disrupt camera, gyroscope or microphone use.
- Custom patterns: a **transient** is a brief tap; a **continuous** event is a sustained vibration. Both have sharpness and intensity.
- iOS patterns: Notification Success / Warning / Error (task completed / warning / error); Impact Light / Medium / Heavy and Rigid / Soft (collisions); Selection (values changing). Success and Warning use 2 pulses; Error uses 4; each Impact and Selection uses 1.
- macOS Magic Trackpad: Alignment (dragged item reaches alignment, scrubber ends), Level change (discrete pressure levels), Generic.
- watchOS: Notification, Up / Down, Success / Failure / Retry, Start / Stop, Click. Digital Crown detents on Series 4 and later.
- visionOS has no haptics; standard controls give audible feedback [justinwetch, Buttons].
- Web: the Vibration API can lag the visual if not fired on the same frame [emil].

## 7. feedback, loading, launching, onboarding

Feedback [justinwetch, Feedback]:
- Match delivery to significance: status is usually passive and shown in context; a possible data-loss warning should interrupt.
- Make feedback accessible through several channels: color, text, sound and haptics.
- Put status near the item it describes.
- Use alerts for critical, ideally actionable information; overuse makes them lose impact. Warn before unexpected, irreversible data loss, not when loss is expected.
- Confirm significant completed tasks when useful; reserve confirmation for important actions. If a command can't be carried out, say so and explain why.
- watchOS: avoid indeterminate progress indicators.
- emil lists four feedback kinds: status, completion, warning, error; validate inline, not on submit.

Loading [justinwetch, Loading]:
- Show something quickly (placeholders), or people may think the app is broken.
- Keep the app usable while loading in the background.
- For unavoidable long waits, show hints or tips and estimate remaining time accurately.
- For waits beyond a moment or two, use progress indicators: determinate when duration is known, indeterminate otherwise.

Progress indicators [justinwetch, Progress indicators]:
- Prefer determinate when possible, and report progress accurately; even out the pace (90% in 5 s then 10% in 5 min can seem stalled).
- Keep indicators moving; if stalled, explain the problem and what to do.
- When possible, switch a bar from indeterminate to determinate. Don't switch from circular to bar style.
- Add an accurate, succinct description if helpful; avoid vague words like "loading".
- Consistent location. Let people halt processing when feasible (Cancel, or Pause if interrupting loses work); confirm if canceling loses progress.
- macOS: prefer a spinner for background work or tight space; avoid labeling a spinner.

Launching [justinwetch, Launching]:
- Launch instantly; people may not wait more than a couple of seconds.
- iOS, iPadOS and tvOS show a launch screen; macOS, visionOS and watchOS don't require one. Make it nearly identical to the first screen, match orientation and appearance, avoid text, and don't advertise or show logos unless needed.
- Restore prior state on restart, including scroll position and window state.
- kemiljk-native: "Apple's target is about 400 ms" from tap to first interactive frame; optimize cold launch. Hitch budget about 16.7 ms at 60 Hz and 8.3 ms at 120 Hz [kemiljk-native, ios-experience-quality].

Onboarding [justinwetch, Onboarding]:
- Teach interactively. Consider context-specific tips instead of one large flow.
- Keep prerequisite onboarding brief; make a separate tutorial optional, and don't show it again on later launches if skipped.
- Teach the app, not the system. Postpone nonessential setup and give reasonable defaults.
- Ask for permissions in context, or in onboarding only if required before the app works, with the reason.
- Let people experience the app before asking for ratings or purchases. Don't let large downloads block first interaction.
- kemiljk-native onboarding budget: three value points and one button for most apps; a fourth dilutes the rest [kemiljk-native].
- kemiljk-native loading: measurable work, or anything over about ten seconds, gets determinate progress; after about five seconds, show a message that the app is still working [kemiljk-native].
