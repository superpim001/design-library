---
name: apple-design
description: >-
  Use this when designing, mocking or reviewing anything meant to look and feel
  Apple-native: iOS, iPadOS and macOS screens, visionOS or watchOS where the
  sources cover them, and Apple-style web apps. Holds Apple's specs and
  measurements, fluid-motion rules, macOS and web-app specifics, affordances,
  and a severity-graded review checklist, each rule credited to its source.
---
# apple design


One place for Apple's design guidance as seven public skills wrote it down, with the numbers kept exact. Written in our own words; every rule names its source. Credits and links are in [references/sources.md](references/sources.md).

Source tags: **[justinwetch]** Apple HIG specs and measurements · **[dickwu]** HIG review with severity · **[emil]** fluid motion for the web · **[kemiljk-native]** native Apple UI contracts · **[wshobson]** iOS HIG and SwiftUI patterns · **[joe-bell]** web apps on Apple devices · **[kemiljk-aff]** interface affordances.

## where the detail lives

| file | covers |
|---|---|
| [references/foundations.md](references/foundations.md) | principles, layout, safe areas, targets, type and Dynamic Type, color, contrast, materials and Liquid Glass, dark mode, icons and SF Symbols, app icons, images, branding |
| [references/components.md](references/components.md) | navigation, tab bars, sidebars, split views, toolbars, lists, search, settings, controls, modals, sheets, popovers, alerts, action sheets |
| [references/motion.md](references/motion.md) | Apple motion rules, springs, interruptibility, momentum, gestures, haptics, reduced motion, feedback, loading, launch, onboarding |
| [references/system-and-platforms.md](references/system-and-platforms.md) | iPhone Duo, tvOS, visionOS, watchOS, widgets, Live Activities, notifications, privacy, payments, drag and drop, frameworks, design heritage, code audit |
| [references/macos.md](references/macos.md) | macOS design, windows, sidebar, toolbar, menu bar, menus, pointer, keyboard, focus, accessibility, affordances, writing |
| [references/web-app.md](references/web-app.md) | head tags, icons, standalone mode, safe-area CSS, status bar and theme colour, Mac Add to Dock, install hint, startup images, iOS 26 notes, web conformance checklist |
| [references/review.md](references/review.md) | review setup, severity scale, five lenses, topic checklist, report format |
| [references/sources.md](references/sources.md) | authors, URLs, what was read in full |

## how to use it

1. Name the platform and the artifact. Pick the target-size rows for that platform; don't carry phone numbers onto a desktop screen or the reverse.
2. Designing or mocking: read foundations, then the file for the platform (macos, web-app) and the topic files for what is on screen.
3. Reviewing: follow references/review.md. Go through the five lenses in order, tag every finding, and write numbers, not adjectives.
4. Cite the source tag. If a number is a skill suggestion rather than Apple text, say so.

## the numbers to know first

Full tables are in the reference files.

**Targets** [justinwetch, Accessibility › Mobility]:

| platform | default | minimum |
|---|---|---|
| iOS, iPadOS | 44×44 pt | 28×28 pt |
| macOS | 28×28 pt | 20×20 pt |
| visionOS | 60×60 pt | 28×28 pt |
| watchOS | 44×44 pt | 28×28 pt |
| tvOS | 66×66 pt | 56×56 pt |

Buttons: hit region at least 44x44 pt (60x60 pt in visionOS) [justinwetch, Buttons]. Spacing about 12 pt around bezeled elements, about 24 pt around unbezeled ones [justinwetch]. Web: 24×24 CSS px minimum (WCAG 2.5.8), 44 px preferred for touch [kemiljk-aff]. iOS-like web layouts: at least 44×44 px [dickwu].

**Type** [justinwetch]: default / minimum is 17 / 11 pt on iOS and iPadOS, 13 / 10 pt on macOS, 17 / 12 pt on visionOS, 16 / 12 pt on watchOS, 29 / 23 pt on tvOS. iOS Body is 17/22 pt at the default size; macOS Body is 13/16 pt. macOS has no Dynamic Type. Text enlargement ideally at least 200% (140% watchOS).

**Contrast** [justinwetch]: 4.5:1 for text up to 17 pt; 3:1 at 18 pt or larger, or bold. Dark Mode: at least 4.5:1, strive for 7:1 for custom colors, especially small text. dickwu's skill rule is 4.5:1 for all text; kemiljk says AA 4.5:1 for body and aim for 7:1.

**Springs** [emil]: damping 1.0 by default; about 0.8 only after a momentum gesture. Move/reposition 1.0 / 0.4; rotation 0.8 / 0.4; drawer/sheet 0.8 / 0.3 (damping / response).

**System surfaces** [justinwetch; dickwu]: widget margins 16 pt (11 pt for tight groups), widget text generally 11 pt or larger. Live Activities ideally no longer than eight hours, animations at most 2 seconds, Lock Screen margin 14 pt; limited-width compact content fits a 28 pt circle. Home Screen quick actions up to four; App Shortcuts up to 10 per app. Detail in references/system-and-platforms.md.

**Liquid Glass** [justinwetch]: functional layer only, never the content layer. Clear variant over bright content: consider a dark dimming layer at 35% opacity.

## where sources disagree

Show both, with credits, and say which you applied.

- **Desktop target size.** Apple: macOS default 28×28 pt, minimum 20×20 pt [justinwetch]. Web: 24×24 CSS px WCAG minimum, 44 px preferred for touch [kemiljk-aff]. Mobile and iOS-like web: 44×44 [justinwetch, dickwu].
- **Contrast.** Apple's floor is 3:1 for large or bold text [justinwetch]; dickwu's skill uses 4.5:1 for all text [dickwu]; kemiljk aims for 7:1 [kemiljk-native].
- **Spacing scale.** Apple gives none; 4, 8, 12, 16, 20, 24, 32 px is dickwu's suggestion [dickwu]. wshobson's code uses margins 16, 8 and 24 [wshobson].
- **Press feedback.** scale(0.97) in 100 ms ease-out [emil]; scale 0.95 in 0.1 s easeInOut [wshobson].
- **Motion timing.** 0.3 to 0.4 s with cubic-bezier(0.32, 0.72, 0, 1) [dickwu, suggestion]; spring response 0.3 to 0.4 [emil]; spring response 0.3, dampingFraction 0.7 [wshobson].
- **Launch.** Launch instantly, people may not wait more than a couple of seconds [justinwetch]; "Apple's target is about 400 ms" [kemiljk-native].
- **iPhone Duo bar side.** The HIG puts vertical bars on the outer display's trailing edge; tech talk T466 says the right side; bars stay on the same side in right-to-left [justinwetch, duo-checklist tensions]. Show both when it matters.

## review, short form

Full process, lenses and checklist: references/review.md [dickwu].
- Severity: Critical (accessibility failures, unusable on some sizes, confusing convention breaks), High (real friction, poor contrast, looks foreign, templated), Medium (suboptimal patterns, small inconsistencies), Low (polish).
- Lenses in order: accessibility, platform conventions, visual design and craft, interaction, content and writing.
- Rating: Critical issues / Needs work / Good / Excellent.
- Report: Summary, Critical, Improvements, Craft notes, What works, Platform notes.

## overlaps with ui-critique and app-motion

- **ui-critique** sets how a critique of Jose's apps runs: capture read-only, run the check scripts, look with its checklist, write P0 to P3 findings with proof, keep a leave-alone list. For Jose's apps, ui-critique owns the process, the severity labels (P0 to P3) and the output format. apple-design supplies the Apple numbers and platform rules behind a finding, and its Critical/High/Medium/Low tag can be added beside the P-level. Where a threshold differs (for example ui-critique's 44x44 px tap check versus Apple's macOS 28×28 pt default), report both numbers and name the platform row used; don't silently swap one for the other. For a non-Jose Apple-style design, apple-design's review format is fine.
- **app-motion** sets the motion house rules for Jose's apps (frequency tiers, easing, the 300 ms limit, pressed scale, reduced-motion cross-fade, tenth-speed replay). It wins for motion on Jose's apps. apple-design adds Apple's spring parameters, velocity handoff, momentum projection, rubber-banding and gesture details, which app-motion doesn't cover; use them to specify or explain motion, not to override a house rule.
- Neither skill is copied here; read them for their own rules.

## Piano Coach

- Piano Coach is **desktop only for now** (Jose, 2026-12-16, via MOMO). Any Piano Coach use of this skill draws on the **macOS and web** parts only: macOS targets (28×28 pt default, 20×20 pt minimum), macOS type (13 pt default, 10 pt minimum), pointer, keyboard, focus, menus, window chrome, and the web-app rules. Never judge it at phone widths.
- The locked Piano Coach look stays as it is: the cascade, the glowing strike line, and the 850 ms early/late/good pop. List these as "locked, kept", never as findings, even where an Apple rule (motion brief and rare on frequent interactions; glass or glow as affordance) would otherwise flag them. The 850 ms pop is a named exception to the 300 ms rule (Jose approved, "Yes, all three", relayed by MOMO 2026-12-16).
- Proof from one desktop pass is in proof/apple-review-desktop.md.

## skipped from the sources

- Install commands (`npx skills add ...`) on the ui-skills pages.
- justinwetch's /duo command copy and Python routing helper.
- joe-bell maintenance steps that call `npx prettier` and `npx skill-check`.
- dickwu's repository contrast scripts (the contrast maths is kept in web-app.md so it can be done by hand).
- Nothing here fetches at runtime or needs an account.
- dickwu's hig-lookup points to a script that re-pulls Apple's pages; not run.
