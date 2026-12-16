# apple-design references: review

Adapted from dickwu/apple-design (review process, five lenses, severity, report format, craft lens), with checklist items drawn from the other sources. Tags as in foundations.md.

## 1. before judging

Pin down [dickwu]:
- Platform and framework: mobile or desktop; web, SwiftUI, AppKit, Electron and so on.
- App category and audience.
- The artifact: screenshots, mockups, code or a description. Say what can and cannot be verified from it.
- The design's thesis: in one sentence, the single job of the screen and its most characteristic thing. If there is no answer, note it under craft notes. If the artifact can't show it, say so as a limit, not a finding.
- The goal: full audit, a specific worry, or a direction.

Scope [dickwu]: a web app gets the principles and foundations (accessibility, color, typography, layout, writing) but not Apple's platform conventions, unless it is meant to behave as an installed Apple-style app. Screenshots support layout, hierarchy and copy review; contrast and sizes need real values. Estimates are marked as estimates. A limit is not a finding.

## 2. severity

Every finding gets a tag [dickwu]:
- **Critical**: accessibility failures; unusable on some devices or sizes; conventions broken in ways that confuse.
- **High**: real friction; poor contrast or readability; looks foreign on its platform; templated with no point of view.
- **Medium**: suboptimal patterns; missed system components; small inconsistencies.
- **Low**: polish and edge cases.

Summary rating [dickwu]: **Critical issues** if any Critical finding exists; **Needs work** with several High findings; **Good** when nothing is Critical and at most a couple of High findings remain; **Excellent** when nothing is above Medium and the craft lens found a point of view.

## 3. five lenses, in order

**Lens 1: accessibility (failures are Critical)** [dickwu, from accessibility, typography, color]
- Text scales with the system setting; layouts survive the largest sizes with hierarchy intact.
- Type: mobile default 17 pt, minimum 11 pt; desktop default 13 pt, minimum 10 pt. Avoid light and thin weights for small text.
- Contrast: up to 17 pt needs 4.5:1; 18 pt or larger, or bold, needs 3:1. Compute from real values and show the numbers.
- Controls: mobile default 44×44 pt, minimum 28×28 pt; desktop default 28×28 pt, minimum 20×20 pt. Spacing between controls matters as much as size.
- Nothing conveyed by color alone. Every icon-only control has a screen-reader label. Keyboard-only use works on desktop.
- Motion is optional and never the only carrier of meaning. Reduced motion, reduced transparency and increased contrast each have an answer.
- Add from kemiljk: nothing gesture-only; no trapped modals; settings apply live [kemiljk-native].
- Add from kemiljk-aff: focus styles are part of the affordance; disabled states look and behave disabled.

**Lens 2: platform conventions (usually High)** [dickwu]
- Mobile: top-level navigation is a tab bar (or one that converts to a sidebar on tablet); tabs navigate, don't act; overflow into More avoided; tabs never hidden or disabled; single-word labels; filled symbols. Actions live in toolbars; Done/Submit get the prominent style. Search that matters gets a primary position. Sheets: one at a time, grabber when resizable, swipe to dismiss, a way out besides Done. Content respects safe areas and one-handed reach; swipe back and swipe actions work.
- Desktop: every command reachable from the menu bar, including every toolbar item; standard shortcuts respected, custom ones few. Windows resize fluidly, use system window controls and appearances, never keep critical information in a bottom bar. Sidebars show at most two levels, can be hidden, no critical actions at the bottom. Settings under the app menu. Everything interactive has pointer feedback, a hover state and a comfortable hit region.
- Both: light and dark appearance with no app-specific appearance switch; semantic colors; Liquid Glass or blur only on the floating functional layer.
- kemiljk adds for Mac: treat a Mac version as a distinct workflow; a resizable iPad layout is not by itself a complete Mac app [kemiljk-native].

**Lens 3: visual design and craft (High or Medium)** [dickwu]
- One color means one thing; colors work in light, dark and increased contrast; nothing hard-coded to a system color value.
- Few typefaces, a clear scale, weight and size carry hierarchy, still readable at the largest sizes.
- Alignment, grouping, indentation for hierarchy; progressive disclosure over density; layout follows available space.
- Icons share one visual language and match adjacent text weight; custom icons are vector and labeled.
- Motion is purposeful, brief, cancellable, and rare on frequent interactions.
- Craft lens: does it have a point of view (name the one thing it would be remembered by; a deliberately quiet utility can be right)? Is it a template (dickwu names three generated looks: warm cream with high-contrast serif and terracotta accent; near-black with one acid-green or vermilion accent; a broadsheet of hairline rules, zero radius and dense columns; also a big-number hero with gradient accent, and 01/02/03 markers on content that isn't a sequence)? Does typography carry personality? Does structure encode information? Is boldness spent in one place? Remove one accessory: what can go without loss?

**Lens 4: interaction (usually Medium)** [dickwu]
- Something appears immediately while loading; people can keep working; progress is determinate when possible.
- Feedback lives in the interface, not alerts. Alerts are rare, direct, never at launch, never for common undoable actions, never default to OK unless purely informational.
- Destructive, irreversible actions get a warning and Cancel. Undo covers the rest.
- Modals have an obvious way out and a single short task.
- Data entry pulls from the system, offers choices over typing, validates dynamically, never prepopulates a password.
- emil adds: feedback on pointer-down; interruptible transitions; enter and exit along the same path.

**Lens 5: content and writing (usually Medium)** [dickwu]
- Every label says what happens ("Save changes", not "Submit"). An action keeps its name through the flow.
- Capitalization follows the platform (Apple uses title case for buttons, menu items and titles) and is consistent. Mixed conventions on one screen are a finding.
- Errors say what went wrong and how to fix it, without apologizing. Empty screens invite the next action.
- Names come from what people control and recognize. No jargon, no filler, one job per element.

## 4. checklist by topic

Mark each Pass, Fail, N/A or Unverified, with evidence. Numbers point to the reference file.

Foundations
- [ ] Layout uses safe areas and adapts by available space (foundations §2)
- [ ] Targets meet the platform row in foundations §3, with spacing about 12 pt / 24 pt
- [ ] Type at or above the platform minimum; semantic styles; no thin weights at small sizes (foundations §4)
- [ ] Semantic colors; one meaning per color; works in light, dark, increased contrast (foundations §5, §8)
- [ ] Contrast meets the table in foundations §6
- [ ] Glass or blur only on floating controls and navigation; accessibility fallbacks (foundations §7)
- [ ] Icons consistent, labeled, matching text weight (foundations §9)
- [ ] App icon: layered, unmasked, simple, no unneeded text (foundations §10)

Navigation and components
- [ ] Navigation model fits the content; current location visible; back is easy (components §1)
- [ ] Bars each do one job; toolbar groups and title limits (components §1)
- [ ] Controls: press states, roles, one or two prominent buttons (components §2)
- [ ] Modals, sheets, popovers, alerts follow their rules, with an obvious exit (components §3)

Motion, gestures, haptics
- [ ] Motion purposeful, brief, cancellable; springs interruptible and start from the current value (motion §1, §2)
- [ ] Reduced motion gets a gentler equivalent (motion §4)
- [ ] Standard gestures behave as expected; custom gestures are never the only path (motion §5)
- [ ] Haptics used for their meanings, sparingly (motion §6)
- [ ] Loading, empty and error states are truthful and offer a next step (motion §7)

macOS and desktop
- [ ] System window chrome and state appearances; no critical items in a bottom bar (macos §2)
- [ ] Sidebar, toolbar, split view rules; every toolbar item also in a menu (macos §3)
- [ ] Menu bar order; commands reachable; standard shortcuts (macos §4, §5)
- [ ] Pointer hover and focus visible; keyboard-only path works (macos §5)
- [ ] Affordance map: selection, copy/paste, drag, undo, restoration (macos §1)

Web
- [ ] Applicable head tags, icons and standalone behaviour for the target (web-app §2, §5)
- [ ] Safe-area CSS robust at inset 0; zoom and selection preserved (web-app §3)
- [ ] Apple-style look checks: no glass behind body text, no informational alerts (web-app §8)

Affordances
- [ ] kemiljk-aff checklist: can a new user tell what is interactive; perceptible state change; essential actions visible without hover; icons named; disabled and loading states honest; discoverable with reduced motion or touch (macos §7)

## 5. report format

[dickwu], include only sections with content; Summary always appears:
```text
## Design review: <name>

### Summary
Two or three sentences. Rating: Excellent / Good / Needs work / Critical issues.
Name the design's thesis and what it will be remembered by, or that it lacks one.

### Critical
Must fix. What (with numbers) / Why (page and heading) / Fix (concrete change).

### Improvements
Should fix. Same format, each tagged High, Medium or Low.

### Craft notes
Point of view, typography, signature element, restraint.

### What works
Patterns to keep, specific enough to survive the next iteration.

### Platform notes
Mobile vs desktop, web, framework specifics.
```
For Jose's apps, also map findings to the change / leave-alone format used by ui-critique (see SKILL.md, overlaps).

## 6. working rules

[dickwu]:
- Numbers, not adjectives. If you can't measure, say what you would need.
- Cite it or label it as judgment. Never invent a guideline.
- Speak the framework.
- Name the trade-off when a guideline collides with a business need, then recommend.
- Review the flow, not just the screen.
- Don't over-critique. A strong design gets a short review.
- Don't flatten the personality: if the fixes would leave a template, you went too far.
- Quote Apple briefly (under 15 words per quote).
- Name the source class of a number: Apple text, computed, skill suggestion, or not verifiable.

## 7. improvement mode

[dickwu]: review first, then ground the design in the product's subject; plan a compact token system (four to six named colors with roles and contrast figures, type scale at or above platform minimums, layout sentence and wireframe, one signature element, one orchestrated motion moment or none); critique the plan for being a default; propose concrete fixes with exact values; sequence accessibility, then conventions, then craft, then polish; critique again and look for one thing to remove. Any change to Jose's apps still goes through the build gate: plan first, Jose's yes before building.

## 8. evidence

[kemiljk-native, apple-native-ui review output]: anchor findings to a source path or an observed screen; state whether evidence is source-only or rendered; name the platform and input method; an iOS finding is not automatically a macOS finding; a simulator screenshot is not proof for every target. [joe-bell]: don't infer an iPhone result from desktop emulation.
