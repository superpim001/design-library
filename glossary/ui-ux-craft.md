# UI/UX craft glossary

70 UI/UX craft terms from @JaceSpidoodle's post (Dec 5, 2026), each with a plain-English definition. Built 2026-12-25 after Jose asked for real glossaries: every listed word defined, clean and organized, readable by any bot building UI.

- source post: https://x.com/JaceSpidoodle/status/2129396769113112592 (quoting @poteto https://x.com/poteto/status/2128224903812006072)
- saved copy: /home/box/shared/articles/2026-12-25-x-JaceSpidoodle-2129396769113112592.md
- source map from the review: ../visual-refs/2026-12-25-jacespidoodle-69-ui-craft-terms-new06/index.md
- index of all glossaries: README.md
- check: `python3 glossary-lint.py check` (checks M1 to M6 cover this file)

How to read an entry: **definition** says what the word means. **when to use** says where it applies. **what it looks like** gives a concrete example. **good / bad** is the quick check. **also known as** lists other names. **review status** records how the term was handled in the new06 review.

Use: put the 2 or 3 terms that matter most into a brief or critique, each with the screen it applies to and a check. Do not paste the whole list into one prompt.

Count: the post lists 70 terms in 11 categories (11 + 9 + 6 + 8 + 9 + 5 + 8 + 2 + 7 + 2 + 3). All 70 are defined here: 55 newly kept in the review, 12 already covered elsewhere in the library, 2 already in the core glossary (kerning #25, tabular figures #26), and eventual consistency, which the review noted as a backend term and which is defined here so every word is accounted for.

## contents

1. touch feel and interaction precision (操作手感与交互精度): terms 1-11, 11 terms
2. response speed and motion (响应速度与动效): terms 12-20, 9 terms
3. state management and continuity (状态管理与体验连续性): terms 21-26, 6 terms
4. software architecture and reliability (软件架构与可靠性): terms 27-34, 8 terms
5. human-computer interaction and cognition (人机交互与认知): terms 35-43, 9 terms
6. information architecture and navigation (信息架构与导航): terms 44-48, 5 terms
7. visual perception and attention (视觉感知与注意力): terms 49-56, 8 terms
8. ergonomics (人体工学): terms 57-58, 2 terms
9. visual craft and typography (视觉工艺与字体排版): terms 59-65, 7 terms
10. accessibility and inclusive design (无障碍与包容性设计): terms 66-67, 2 terms
11. AI interaction design (AI 交互设计): terms 68-70, 3 terms

## touch feel and interaction precision

source category: 操作手感与交互精度

### 1. touch slop

- chinese: 触摸容差
- definition: How far a finger can drift after touching the screen before the app stops treating it as a tap and starts treating it as a drag or scroll.
- when to use: On any tap target on a phone or tablet, so a small wobble still counts as a tap.
- what it looks like: A button still presses when the finger moves a few pixels. If the slop is too small, normal taps get cancelled; if too big, a scroll starts late.
- good / bad: good: a tap still counts with a small wobble. bad: tiny drift cancels the tap, or a scroll starts from a tap.
- also known as: touch tolerance
- review status: newly kept in the new06 review

### 2. hysteresis

- chinese: 滞回机制
- definition: A buffer zone around a switch point, so a value has to move clearly past the edge before the state flips, and clearly back before it flips again. It stops flicker right at the boundary.
- when to use: On toggles, drag thresholds, hover menus and snap points, wherever a finger or pointer can hover near the edge.
- what it looks like: A drawer that opens once you drag past 40% and closes only below 30%, so it never jitters between the two.
- good / bad: good: a toggle or hover menu does not flicker at its threshold. bad: jitter right at the boundary.
- also known as: hysteresis threshold
- review status: already covered before new06 in skills/apple-design/motion.md

### 3. input buffering

- chinese: 输入缓冲
- definition: Holding an input that arrives while the interface is busy, such as during an animation or load, and acting on it as soon as it can.
- when to use: When taps can land during a transition, like moving quickly through screens or steps.
- what it looks like: The user taps Next while the page is still sliding in, and the next page opens right after, instead of the tap being lost.
- good / bad: good: a tap during a transition is not lost. bad: taps during animation do nothing.
- also known as: buffered input
- review status: newly kept in the new06 review

### 4. gesture disambiguation

- chinese: 手势消歧
- definition: Deciding which gesture the user means when two gestures look the same at the start, such as a tap, a long press, a swipe or a scroll.
- when to use: On anything that responds to more than one gesture, like a list row that can be tapped or swiped.
- what it looks like: A short, still touch counts as a tap; a quick sideways move becomes a swipe; only one of them fires.
- good / bad: good: one clear winner after a small threshold. bad: a swipe also fires a tap.
- also known as: gesture discrimination
- review status: newly kept in the new06 review

### 5. pointer capture

- chinese: 指针捕获
- definition: Keeping a drag tied to the element it started on, even after the finger or mouse moves outside that element.
- when to use: On sliders, scrubbers, drag handles and anything dragged.
- what it looks like: A volume slider keeps following the finger when the finger slides above or below the track.
- good / bad: good: a slider keeps moving when the finger slides off it. bad: the drag drops as soon as the pointer exits.
- also known as: setPointerCapture
- review status: newly kept in the new06 review

### 6. pointer cancellation

- chinese: 指针取消
- definition: Handling the moment the system takes a gesture away from the app, for example when a scroll begins, a call arrives or a palm touches the screen. The control should go back to rest instead of acting.
- when to use: On every pressable or draggable control on touch screens.
- what it looks like: The user presses a button, then starts scrolling; the button releases without firing, and nothing stays stuck in the pressed look.
- good / bad: good: the control returns to rest, no stuck pressed state. bad: a button stays pressed or a drag half-commits.
- also known as: pointercancel
- review status: newly kept in the new06 review

### 7. haptic feedback

- chinese: 触觉反馈
- definition: A small vibration from the device that confirms an action or a change, felt rather than seen.
- when to use: On meaningful moments such as a toggle switching, a picker landing on a value, or a success or error.
- what it looks like: A light tap when a switch flips on. Used on every tap, it turns into noise.
- good / bad: good: sparingly, on meaningful moments. bad: buzzing on every tap.
- also known as: haptics, tactile feedback
- review status: already covered before new06 in skills/apple-design

### 8. inertial scrolling

- chinese: 惯性滚动
- definition: Content keeps gliding after the finger lifts, carried by the speed of the flick, then slows down smoothly.
- when to use: On any scrollable list, page or carousel on touch.
- what it looks like: A flick sends a long list moving, and it coasts to a stop instead of halting the instant the finger lifts.
- good / bad: good: release speed carries the list. bad: the list stops dead on lift.
- also known as: momentum scrolling
- review status: newly kept in the new06 review

### 9. scroll snapping

- chinese: 滚动吸附
- definition: Scrolling settles on set positions, such as one card or page at a time, instead of stopping anywhere.
- when to use: On carousels, pagers and card rows where each item should land aligned.
- what it looks like: After a swipe, a carousel glides until one card sits centered, never halfway between two.
- good / bad: good: cards land aligned. bad: a carousel stops halfway between cards.
- also known as: scroll snap
- review status: newly kept in the new06 review

### 10. rubber-banding

- chinese: 橡皮筋效应
- definition: At the end of a scroll, the content stretches past the edge with growing resistance, then springs back, showing there is nothing more.
- when to use: At the top and bottom of scrollable content on touch.
- what it looks like: Pulling past the top moves the list a little, harder the further you pull, and it bounces back on release.
- good / bad: good: the edge feels soft and bounded. bad: a hard stop, or the whole page bounces.
- also known as: rubber banding, overscroll bounce
- review status: already covered before new06 in skills/apple-design/motion.md

### 11. hover intent

- chinese: 悬停意图
- definition: Waiting a short moment before a hover opens something, so just passing the pointer over it does nothing.
- when to use: On hover menus, previews and tooltips on desktop.
- what it looks like: A menu opens only when the pointer pauses on its item; moving across on the way somewhere else leaves it closed.
- good / bad: good: menus open only when the pointer pauses. bad: menus flash open as the pointer crosses.
- also known as: hover delay
- review status: newly kept in the new06 review

## response speed and motion

source category: 响应速度与动效

### 12. perceived latency

- chinese: 感知延迟
- definition: How slow something feels to the user, which can differ from how slow it measures. Instant feedback, progress or a preview makes the same wait feel shorter.
- when to use: On every tap that starts work, especially anything that takes longer than a blink.
- what it looks like: A button shows a pressed state at once and a spinner if the result takes time, so the wait never feels like a dead pause.
- good / bad: good: feedback on press, progress shown. bad: a dead pause after a tap.
- also known as: perceived speed, perceived performance
- review status: newly kept in the new06 review

### 13. frame pacing

- chinese: 帧间隔稳定性
- definition: Frames arriving at even intervals. When the gaps between frames are uneven, motion looks like it stutters even if the average frame rate is high.
- when to use: When checking any animation, scroll or video for smoothness.
- what it looks like: Motion that moves the same amount each frame looks smooth; a few late frames make it hitch.
- good / bad: good: even frame times. bad: smooth then a hitch.
- also known as: frame-time consistency, frame time stability
- review status: newly kept in the new06 review

### 14. spring animation

- chinese: 弹簧动画
- definition: Motion driven by spring physics (stiffness, damping, mass) instead of a fixed-length curve. It settles naturally and can carry the speed of a gesture.
- when to use: On sheets, toggles, drags and anything that should feel physical or respond to a flick.
- what it looks like: A sheet released mid-drag continues at the finger's speed and settles without a sudden stop.
- good / bad: good: natural settle, carries velocity. bad: bouncy springs on everyday controls.
- also known as: spring, spring physics
- review status: already covered before new06 in skills/apple-design/motion.md

### 15. interruptible animation

- chinese: 可中断动画
- definition: An animation that can be stopped or turned around from wherever it is when the user acts again, instead of having to finish first.
- when to use: On anything the user can open and close quickly, like menus, sheets and toggles.
- what it looks like: Closing a menu that is only half open reverses it smoothly from the halfway point.
- good / bad: good: closing a half-open menu reverses smoothly. bad: it must finish before it responds.
- also known as: interruptible, interruptible animations
- review status: already covered before new06 in inspiration/repos/emil-interrupt-ui-checklist.md and skills/apple-design/review.md

### 16. velocity continuity

- chinese: 速度连续性
- definition: Speed carries over smoothly from a gesture into the animation that follows, with no jump in speed when the finger lifts.
- when to use: On flicks, drags and throws that hand off to a settling animation.
- what it looks like: A flicked card keeps moving at the speed it was released, then slows, instead of restarting at a different speed.
- good / bad: good: release flows into the settle. bad: a jump in speed when the finger lifts.
- also known as: release velocity carry
- review status: already covered before new06 in motion-words.md and skills/apple-design/motion.md

### 17. object constancy

- chinese: 对象恒常性
- definition: The same element stays recognizably itself as it moves, resizes or changes between views, so the user can follow it.
- when to use: On transitions from a list item or thumbnail to its detail view.
- what it looks like: A thumbnail grows and moves into the full image on the next screen, instead of disappearing while a new image appears elsewhere.
- good / bad: good: a thumbnail grows into the detail view. bad: one thing vanishes and another appears elsewhere.
- also known as: shared element transition
- review status: newly kept in the new06 review

### 18. spatial continuity

- chinese: 空间连续性
- definition: Screens and panels keep a stable sense of where things are in space, so moving between them feels like moving through one place.
- when to use: On navigation, sheets, side panels and step flows.
- what it looks like: A panel that lives on the right slides in from the right and leaves the same way; a next step slides in from the right.
- good / bad: good: a panel slides in from the edge it lives on. bad: content appears from unrelated directions.
- also known as: spatial consistency
- review status: newly kept in the new06 review

### 19. optimistic update

- chinese: 乐观更新
- definition: Showing the result of an action right away, before the server confirms it, and quietly undoing it if it fails.
- when to use: On small, frequent actions that almost always succeed, like likes, saves, checkmarks and reorders.
- what it looks like: A heart fills the instant it is tapped. If saving fails, it empties again with a short note.
- good / bad: good: instant like or save with a quiet rollback. bad: a spinner for every small action.
- also known as: optimistic UI
- review status: newly kept in the new06 review

### 20. progressive rendering

- chinese: 渐进式渲染
- definition: Showing content in stages as it arrives, instead of a blank screen until everything is ready.
- when to use: On pages or screens that load images, feeds or data over the network.
- what it looks like: The layout and text appear first, then images fill in, without the page jumping around.
- good / bad: good: layout and text first, images fill in. bad: blank page, then everything at once with jumps.
- also known as: progressive loading
- review status: newly kept in the new06 review

## state management and continuity

source category: 状态管理与体验连续性

### 21. scroll anchoring

- chinese: 滚动锚定
- definition: Keeping the content the user is reading in place when something loads or changes above it.
- when to use: On feeds, chats and pages where images, banners or new items can appear above the current view.
- what it looks like: An image above finishes loading and pushes content down, but the line being read stays where it was on screen.
- good / bad: good: the line you read stays put. bad: the page jumps down when an image loads above.
- also known as: scroll anchor
- review status: newly kept in the new06 review

### 22. scroll restoration

- chinese: 滚动位置恢复
- definition: Returning the user to the same scroll position when they go back to a page or screen.
- when to use: On list-to-detail navigation, where users go back often.
- what it looks like: Opening an item from far down a list, then going back, lands on the same spot in the list, not the top.
- good / bad: good: back returns to where you were. bad: back jumps to the top.
- also known as: scroll position restoration
- review status: already covered before new06 in skills/apple-design/motion.md and web-app.md

### 23. state persistence

- chinese: 状态持久化
- definition: Saving interface state, such as drafts, filters, toggles and selections, so it survives leaving, closing or reloading.
- when to use: On forms, filters, settings and anything a user builds up over time.
- what it looks like: A half-written note or a chosen set of filters is still there after the app is closed and reopened.
- good / bad: good: a half-typed note is still there. bad: filters reset on every visit.
- also known as: persisted state
- review status: newly kept in the new06 review

### 24. state restoration

- chinese: 状态恢复
- definition: Bringing saved state back and putting the user where they were when the app or page returns.
- when to use: On app relaunch, reload, or returning after the system closed the app.
- what it looks like: Reopening the app shows the same screen, tab and scroll position as before.
- good / bad: good: reopen where you left off. bad: restart from scratch after a reload.
- also known as: restored state
- review status: newly kept in the new06 review

### 25. focus management

- chinese: 焦点管理
- definition: Moving keyboard and screen-reader focus to the right place when views open, close or change.
- when to use: On dialogs, menus, drawers, page changes and form errors.
- what it looks like: A dialog takes focus when it opens, keeps Tab inside it, and returns focus to the button that opened it when it closes.
- good / bad: good: a dialog takes focus and returns it on close. bad: focus lost or stuck behind a modal.
- also known as: focus handling, focus trap
- review status: newly kept in the new06 review

### 26. task resumption lag

- chinese: 任务恢复延迟
- definition: The time and effort it takes to pick a task back up after an interruption.
- when to use: When users switch away and come back, such as multi-step tasks, reading or editing.
- what it looks like: The app shows where the user was and what was next, so they continue at once instead of searching for their place.
- good / bad: good: the app shows where you were. bad: you must find your place again.
- also known as: resumption lag
- review status: newly kept in the new06 review

## software architecture and reliability

source category: 软件架构与可靠性

### 27. graceful degradation

- chinese: 优雅降级
- definition: Still working, in a simpler way, when a feature, device capability or connection fails.
- when to use: When a design depends on something that may be missing, like video, animation, a sensor or the network.
- what it looks like: If a video background cannot play, a still image shows and the page still works.
- good / bad: good: a fallback that still does the job. bad: a blank or broken screen.
- also known as: fallback behavior
- review status: newly kept in the new06 review

### 28. progressive enhancement

- chinese: 渐进增强
- definition: Starting from a basic version that works everywhere, then adding richer features where the device or browser supports them.
- when to use: When building for many devices, browsers or connection speeds.
- what it looks like: A form works as plain fields first; nicer pickers and live checks are added where supported.
- good / bad: good: core task works on any device. bad: nothing works without the newest feature.
- also known as: —
- review status: newly kept in the new06 review

### 29. local-first

- chinese: 本地优先
- definition: Data is saved on the user's device first and synced to other places later, so actions are instant and work without a connection.
- when to use: On notes, editors and tools where waiting on the network would slow the user down.
- what it looks like: Typing is saved at once on the device; syncing happens in the background.
- good / bad: good: instant, works offline. bad: every action waits on the network.
- also known as: local first
- review status: newly kept in the new06 review

### 30. offline-first

- chinese: 离线优先
- definition: Designed to keep working without a connection, then sync changes when a connection returns.
- when to use: On apps used on the go, in transit or in places with weak signal.
- what it looks like: The user can keep reading and editing offline, sees a clear offline note, and changes sync later.
- good / bad: good: clear offline state and later sync. bad: errors when the network drops.
- also known as: offline first
- review status: newly kept in the new06 review

### 31. idempotency

- chinese: 幂等性
- definition: Doing the same action more than once has the same result as doing it once.
- when to use: On payments, submits, sends and any button that can be tapped twice or retried.
- what it looks like: A double tap on Pay charges once; a retried request does not create a second order.
- good / bad: good: a double tap on pay charges once. bad: duplicate orders or entries.
- also known as: idempotent
- review status: newly kept in the new06 review

### 32. race condition

- chinese: 竞态条件
- definition: When the result depends on which of two overlapping actions finishes first, so a slower, older result can arrive last.
- when to use: On search-as-you-type, fast tab switching and anything that sends requests that can overlap.
- what it looks like: The user types "ca" then "cat"; if the "ca" results arrive late, they must not replace the "cat" results.
- good / bad: good: old responses are ignored when a newer one exists. bad: stale results overwrite fresh ones.
- also known as: race
- review status: newly kept in the new06 review

### 33. eventual consistency

- chinese: 最终一致性
- definition: When data is kept in more than one copy, the copies can disagree for a short time after a change, but they end up matching once updates finish spreading. This is a backend and distributed-systems term. For design, the part the user sees is stale or delayed sync, which local-first and offline-first cover.
- when to use: When a change made on one device or screen shows up later on another, and the interface should say so honestly.
- what it looks like: An edit made on a phone appears on a laptop a few seconds later; a "syncing" or "updated just now" note keeps it clear.
- good / bad: good: the interface shows when data is still syncing. bad: two screens show different values with no hint why.
- also known as: —
- review status: defined here so every word is accounted for; the new06 review noted it as a backend term

### 34. finite-state machine

- chinese: 有限状态机
- definition: A fixed set of states and the allowed moves between them, so a control or screen cannot land in an impossible mix of states.
- when to use: When designing a control or flow with several states, such as idle, loading, success and error.
- what it looks like: A submit button is in exactly one state at a time, and loading cannot also show success.
- good / bad: good: idle, loading, success, error are explicit. bad: flags that combine into broken states.
- also known as: state machine, FSM
- review status: newly kept in the new06 review

## human-computer interaction and cognition

source category: 人机交互与认知

### 35. direct manipulation

- chinese: 直接操纵
- definition: Acting on objects directly, by dragging, pinching or moving them, instead of through commands or typed numbers.
- when to use: On canvases, editors, maps, sliders and reorderable lists.
- what it looks like: Moving a photo by dragging it, with the photo following the finger one to one.
- good / bad: good: the object follows the finger 1:1. bad: typing numbers to move something.
- also known as: —
- review status: already covered before new06 in skills/apple-design/motion.md and skills/code-motion-film/reference.md

### 36. natural mapping

- chinese: 自然映射
- definition: Laying out controls so their position matches what they control, so the user can guess which control does what.
- when to use: On groups of controls for physical or spatial things, like burners, lights, speakers or windows.
- what it looks like: Four stove knobs arranged like the four burners. A single row of identical knobs gives no clue.
- good / bad: good: stove knobs match burner positions. bad: a row of identical knobs with no spatial link.
- also known as: spatial mapping
- review status: newly kept in the new06 review

### 37. affordance

- chinese: 可供性
- definition: A cue that shows how something can be used, like a raised button that looks pressable or a handle that looks draggable.
- when to use: On every control, so people can tell what is tappable, draggable or editable.
- what it looks like: A button with a filled shape and clear label reads as pressable; plain text that is secretly a link does not.
- good / bad: good: controls look actionable. bad: flat text that is secretly a button.
- also known as: affordances
- review status: already covered before new06 in skills/apple-design/foundations.md and skills/ui-critique/SKILL.md

### 38. gulf of execution

- chinese: 执行鸿沟
- definition: The gap between what the user wants to do and how the interface lets them do it. A wide gap means the user cannot tell how to act.
- when to use: When reviewing a first-time flow or a screen where users hesitate.
- what it looks like: A clear, labeled next step keeps the gap small; a blank screen with hidden gestures makes it wide.
- good / bad: good: the next step is obvious. bad: the user cannot tell how to start.
- also known as: —
- review status: newly kept in the new06 review

### 39. gulf of evaluation

- chinese: 评估鸿沟
- definition: The gap between what the system did and the user's ability to tell what happened. A wide gap means the user cannot tell whether an action worked.
- when to use: After any action, especially saves, sends and background work.
- what it looks like: A saved note shows "Saved" and the change is visible; silence leaves the user unsure.
- good / bad: good: clear feedback and state. bad: no sign whether an action worked.
- also known as: —
- review status: newly kept in the new06 review

### 40. mode error

- chinese: 模式错误
- definition: Doing the right action for the wrong mode, because the user did not notice which mode is active, like typing with caps lock on.
- when to use: On tools with modes, such as draw vs select, edit vs view, or insert vs overwrite.
- what it looks like: A drawing tool clearly shows the active mode, or avoids modes, so a tap does not do the wrong thing.
- good / bad: good: modes are visible or avoided. bad: hidden modes that change what a control does.
- also known as: —
- review status: newly kept in the new06 review

### 41. cognitive offloading

- chinese: 认知卸载
- definition: Letting the interface remember, calculate or track things so the user does not have to hold them in mind.
- when to use: On forms, multi-step tasks, codes, recent items and defaults.
- what it looks like: Recent files, autofilled details and saved drafts spare the user from remembering them.
- good / bad: good: recent items, defaults, saved drafts. bad: making users remember codes or steps.
- also known as: —
- review status: newly kept in the new06 review

### 42. cognitive viscosity

- chinese: 认知黏滞性
- definition: How much effort it takes to make a change. High viscosity means a small change needs many repeated steps. The term comes from the Cognitive Dimensions framework.
- when to use: When reviewing editing tools, settings and repeated updates.
- what it looks like: Renaming a tag once updates it everywhere; having to edit it in twenty places is high viscosity.
- good / bad: good: one edit updates everywhere. bad: the same change must be repeated in many places.
- also known as: viscosity
- review status: newly kept in the new06 review

### 43. premature commitment

- chinese: 过早承诺
- definition: Forcing the user to make a choice before they have the information or context to make it well.
- when to use: On setup wizards, onboarding, templates and export or save dialogs.
- what it looks like: Letting the user try the app before picking a plan or layout, and change the choice later.
- good / bad: good: choices can be deferred or changed. bad: a setup wizard demands decisions up front.
- also known as: —
- review status: newly kept in the new06 review

## information architecture and navigation

source category: 信息架构与导航

### 44. information scent

- chinese: 信息气味
- definition: How well a label, link or preview hints at what is behind it, so users can tell whether it leads where they want.
- when to use: On menus, tabs, links, cards and search results.
- what it looks like: "Order history" tells the user what they will find; "More" does not.
- good / bad: good: labels predict the destination. bad: vague labels like 'more' or 'stuff'.
- also known as: —
- review status: newly kept in the new06 review

### 45. information foraging

- chinese: 信息觅食
- definition: The idea that people hunt for information the way animals hunt for food, following information scent from link to link and giving up when the trail goes cold.
- when to use: When reviewing navigation paths, menus and search for dead ends.
- what it looks like: Each step offers a clear next link toward the goal, instead of a page with no hint where to go.
- good / bad: good: each step gives a clear trail. bad: dead ends with no hint where to go next.
- also known as: —
- review status: newly kept in the new06 review

### 46. progressive disclosure

- chinese: 渐进式披露
- definition: Showing the basics first and revealing advanced or rare options only when the user asks for them.
- when to use: On settings, forms and detail screens with many options.
- what it looks like: A simple first screen with "Advanced" one tap away, instead of every option at once.
- good / bad: good: simple first screen, details one tap away. bad: every option shown at once.
- also known as: —
- review status: already covered before new06 in skills/apple-design/foundations.md and review.md

### 47. faceted navigation

- chinese: 分面导航
- definition: Filtering a list by several attributes at once, such as price, brand, size and color.
- when to use: On shops, libraries, catalogs and large searchable lists.
- what it looks like: Filters combine cleanly, show how many results each choice leaves, and warn before leading to zero results.
- good / bad: good: filters show counts and combine cleanly. bad: filters that lead to zero results with no warning.
- also known as: faceted search, faceted filters
- review status: newly kept in the new06 review

### 48. semantic distance

- chinese: 语义距离
- definition: How far the words or icons in the interface are from the meaning the user has in mind. Short distance means the user understands at once.
- when to use: When naming labels, buttons, errors and icons.
- what it looks like: "Delete photo" matches what the user wants; an internal code name or an unclear icon does not.
- good / bad: good: names match user language. bad: internal jargon in labels.
- also known as: —
- review status: newly kept in the new06 review

## visual perception and attention

source category: 视觉感知与注意力

### 49. change blindness

- chinese: 变化盲视
- definition: Failing to notice a change when it happens during a flicker, a cut, a page change or while looking elsewhere.
- when to use: When something important updates, like a price, count, status or error.
- what it looks like: A changed value is animated or briefly highlighted so the user sees it; a silent update is missed.
- good / bad: good: changes are animated or highlighted. bad: a value updates silently and is missed.
- also known as: —
- review status: newly kept in the new06 review

### 50. inattentional blindness

- chinese: 无意视盲
- definition: Missing something that is plainly visible because attention is busy with another task.
- when to use: When placing alerts, notices and confirmations.
- what it looks like: An important notice sits where the user is already looking, not in a corner nobody watches.
- good / bad: good: important alerts sit where attention already is. bad: a key notice in a corner nobody watches.
- also known as: —
- review status: newly kept in the new06 review

### 51. attentional capture

- chinese: 注意力捕获
- definition: Something grabbing attention automatically, without the user choosing to look, such as sudden motion, flashing or a strong contrast.
- when to use: When adding animation, badges or banners, and when checking that decoration does not steal focus.
- what it looks like: Only real alerts move or flash; decorative motion stays still while the user works.
- good / bad: good: only real alerts capture attention. bad: decorative motion pulls the eye from the task.
- also known as: attention capture
- review status: newly kept in the new06 review

### 52. salience

- chinese: 凸显效应
- definition: How much an element stands out from its surroundings because of contrast, color, size or motion.
- when to use: When deciding what should be seen first on a screen.
- what it looks like: One primary button stands out; if everything is loud, nothing stands out.
- good / bad: good: one salient primary action. bad: everything loud, so nothing stands out.
- also known as: pop-out
- review status: newly kept in the new06 review

### 53. figure-ground

- chinese: 图底关系
- definition: Which shape reads as the object in front and which reads as the background behind it.
- when to use: On cards, sheets, overlays and layered layouts.
- what it looks like: Cards clearly lift off the page with a surface change or shadow; blended surfaces make layers unclear.
- good / bad: good: cards clearly lift off the page. bad: surfaces blend so layers are unclear.
- also known as: figure-ground relationship, figure/ground
- review status: newly kept in the new06 review

### 54. visual weight

- chinese: 视觉重量
- definition: How heavy an element feels to the eye because of its size, darkness, color, density or detail.
- when to use: When balancing a layout or showing importance.
- what it looks like: Heavier elements match what matters most, and the layout does not lean to one side.
- good / bad: good: weight matches importance and the layout balances. bad: a heavy block pulls the layout to one side.
- also known as: —
- review status: newly kept in the new06 review

### 55. visual rhythm

- chinese: 视觉节奏
- definition: The repeating pattern of spacing, size and contrast down a page, like a beat the eye follows.
- when to use: On lists, feeds, landing pages and any long layout.
- what it looks like: Steady spacing with planned changes at section breaks; random gaps and sizes break the rhythm.
- good / bad: good: steady spacing with planned changes. bad: random gaps and sizes.
- also known as: rhythm
- review status: newly kept in the new06 review

### 56. perceptual uniformity

- chinese: 感知均匀性
- definition: Steps in color, brightness or spacing that look evenly spaced to the eye, even when the number steps are not equal.
- when to use: When building gray ramps, color palettes, scales and spacing steps.
- what it looks like: A gray ramp where each step looks like the same jump; equal numeric steps often look bunched at one end.
- good / bad: good: gray ramps and palettes step evenly. bad: equal numeric steps that look bunched.
- also known as: perceptually uniform
- review status: newly kept in the new06 review

## ergonomics

source category: 人体工学

### 57. Fitts's law

- chinese: 菲茨定律
- definition: The time to reach a target depends on its size and distance: bigger and closer targets are faster to hit.
- when to use: When sizing and placing buttons, especially common actions and thumb reach on phones.
- what it looks like: Large buttons near the thumb for common actions; tiny buttons far away are slow and easy to miss.
- good / bad: good: large, near targets for common actions. bad: tiny buttons far from the pointer or thumb.
- also known as: Fitts' law, Fitts law
- review status: newly kept in the new06 review

### 58. steering law

- chinese: 导引定律
- definition: The time to move through a narrow path grows as the path gets longer and narrower, like steering a pointer through a tunnel.
- when to use: On cascading menus, sliders and drag paths.
- what it looks like: A submenu stays open while the pointer travels a safe path toward it, instead of closing when the pointer strays.
- good / bad: good: menus keep a safe path to submenus. bad: a thin diagonal path that closes the submenu.
- also known as: —
- review status: newly kept in the new06 review

## visual craft and typography

source category: 视觉工艺与字体排版

### 59. optical alignment

- chinese: 光学对齐
- definition: Lining things up by how they look, not by their bounding boxes, such as letting a round or pointed shape hang slightly past a straight edge.
- when to use: On text edges, icons next to text, quotes and bullets.
- what it looks like: A line starting with "O" or a quotation mark sits slightly left of the margin so the edge looks even.
- good / bad: good: edges look even. bad: math-aligned shapes that look off.
- also known as: optical margin alignment
- review status: newly kept in the new06 review

### 60. optical centering

- chinese: 光学居中
- definition: Placing something where it looks centered, which can differ from where it is mathematically centered.
- when to use: On icons inside buttons, play triangles, and shapes with uneven visual weight.
- what it looks like: A play triangle is nudged slightly right so it looks centered in its circle.
- good / bad: good: icons look centered in buttons. bad: a play icon that looks left-heavy.
- also known as: optical centre, optical center
- review status: newly kept in the new06 review

### 61. optical sizing

- chinese: 光学尺寸
- definition: Adjusting letter shapes for the size they are shown at: sturdier, more open shapes at small sizes, finer details at large sizes.
- when to use: When choosing fonts for small captions and large headlines, especially variable fonts with an optical size axis.
- what it looks like: Small text stays readable and large titles stay refined, instead of one shape scaled to every size.
- good / bad: good: small text stays readable, big text stays refined. bad: one cut scaled to every size.
- also known as: optical size
- review status: already covered before new06 in skills/apple-design/foundations.md

### 62. overshoot

- chinese: 字形超调
- definition: Round or pointed letters extend slightly past the baseline and the cap height so they look the same size as flat letters.
- when to use: When judging type, logos and icon shapes with curves or points.
- what it looks like: O, C and A look level with H, even though they reach a little beyond its lines.
- good / bad: good: O and A look level with H. bad: round letters look smaller.
- also known as: type overshoot, glyph overshoot
- review status: newly kept in the new06 review

### 63. baseline alignment

- chinese: 基线对齐
- definition: Lining text of different sizes or fonts up on the same baseline, the line the letters sit on.
- when to use: On labels next to numbers, mixed-size headings and rows with icons and text.
- what it looks like: A big price and its small currency label sit on one line.
- good / bad: good: labels and numbers sit on one line. bad: mixed sizes floating at different heights.
- also known as: baseline
- review status: newly kept in the new06 review

### 64. tabular figures

- chinese: 等宽数字
- definition: Digits that all have the same width, so a changing number does not move its neighbors.
- when to use: For countdowns, timers, prices, tables and any number that updates.
- what it looks like: Countdown digits stay in place as they change, instead of jumping sideways.
- good / bad: good: timers and counters stay still. bad: numbers jitter as they change.
- also known as: tabular numbers, monospaced figures
- review status: already in the core glossary as #26

### 65. kerning

- chinese: 字偶间距
- definition: Adjusting the space between single pairs of letters so the gaps look even.
- when to use: In large titles, logos and wordmarks, where a loose or tight pair stands out.
- what it looks like: Pairs like AV or To are tightened so the word does not look broken.
- good / bad: good: even gaps in headings. bad: awkward gaps like AV or To.
- also known as: letter spacing (pairs)
- review status: already in the core glossary as #25

## accessibility and inclusive design

source category: 无障碍与包容性设计

### 66. Dynamic Type

- chinese: 动态字号
- definition: The system text-size setting on Apple devices. Layouts must grow and reflow when the user picks larger text.
- when to use: On every screen with text in an iOS or macOS app.
- what it looks like: With large text turned on, labels wrap and rows grow, and nothing is cut off.
- good / bad: good: larger text reflows without clipping. bad: fixed heights that cut off big text.
- also known as: dynamic type size, larger text
- review status: already covered before new06 in skills/apple-design

### 67. situational impairment

- chinese: 情境性能力受限
- definition: A temporary limit caused by the situation, such as bright sun, one hand busy, noise, cold fingers or walking.
- when to use: When checking a design for real-world use, not only ideal conditions.
- what it looks like: Text stays readable in sunlight, and key actions can be reached with one thumb.
- good / bad: good: readable in sun, usable one-handed. bad: designs that only work in ideal conditions.
- also known as: situational disability
- review status: newly kept in the new06 review

## AI interaction design

source category: AI 交互设计

### 68. mixed-initiative interaction

- chinese: 混合主动性交互
- definition: User and AI both take turns leading: each one acts or asks when it is best placed to, and control can pass back and forth.
- when to use: On assistants, agents and copilots where either side may start the next step.
- what it looks like: The AI suggests options and the user picks or redirects; the AI does not run ahead without a way to steer.
- good / bad: good: AI suggests, user decides. bad: AI acts without a way to steer.
- also known as: mixed-initiative
- review status: newly kept in the new06 review

### 69. adjustable autonomy

- chinese: 可调节自主性
- definition: Letting the user set how much the AI does on its own, from only suggesting to acting without asking.
- when to use: On agent settings and any AI feature that can take actions.
- what it looks like: Clear levels such as suggest, ask before acting, and act, which the user can change.
- good / bad: good: clear levels from suggest to act. bad: all-or-nothing automation.
- also known as: —
- review status: newly kept in the new06 review

### 70. trust calibration

- chinese: 信任校准
- definition: Helping the user trust the AI as much as it deserves, not more and not less.
- when to use: On AI answers, suggestions and automated actions.
- what it looks like: The interface shows confidence, sources and limits, so a confident tone is not used on an unsure answer.
- good / bad: good: show confidence, sources and limits. bad: confident tone on unsure answers.
- also known as: calibrated trust
- review status: newly kept in the new06 review

## quoted @poteto terms (context, not part of the 70)

- also in the list above: perceived latency, optimistic update (optimistic UI), graceful degradation, progressive disclosure, information scent.
- game feel, not defined here: coyote time, hitstop, impact frame.
- formal methods and distributed systems, not defined here: liveness, deadlock freedom, linearizability, vacuously true.
