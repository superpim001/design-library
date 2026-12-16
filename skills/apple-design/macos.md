# apple-design references: macOS, accessibility, affordances

Tags as in foundations.md.

## 1. designing for macOS

[justinwetch, Designing for macOS]:
- Large, high-resolution displays; extra displays, including an iPad, can extend the workspace. People sit at a desk, typically about 1 to 3 feet from the screen.
- Support combinations of keyboards, pointing devices, game controls and Siri. Tasks may last minutes or hours; people keep several apps open and expect smooth active/inactive transitions.
- Integrate with the menu bar, file management, full-screen mode and Dock menus.
- Use large displays to show more content with fewer nested levels and less modality, keeping density comfortable.
- Let people resize, hide, show and move windows; support full-screen mode.
- Put all app commands in the menu bar. Support high-precision input and keyboard shortcuts, including keyboard-only workflows.
- Support personalization: customizable toolbars, window layouts, interface colors and fonts.

kemiljk macOS native workflows [kemiljk-native, macos-native-workflows]:
- A native-looking screen is not enough: the app must keep Mac interaction contracts, work with the rest of the system, and respect long-lived work.
- Classify the app shape first: document-based, library or shoebox, utility or menu bar app, professional workspace, viewer or browser, or hybrid. Inventory the core objects and which actions each supports (create, open, save, select, multi-select, rename, drag, copy, paste, import, export, print, undo).
- Don't choose custom UI just for looks if it loses focus rings, active/inactive window state, keyboard navigation, selection, accessibility, text behaviour, drag and drop, or undo.
- Affordance map: for each surface, record substrate, selection and focus, commands and keyboard, copy/paste and drag/drop, undo, state to restore, accessibility. Example list behaviours: Shift range, Command toggle, arrows, Return, Delete, Command-A.
- Command model before chrome: important actions go in the menu bar or a context menu even if a toolbar shows them; keep standard menu locations, names and shortcuts; toolbar-only actions get keyboard or menu equivalents when they matter; Return, Escape, Delete, Tab/Shift-Tab, arrows, type-to-select and search behave by context; register undo with action names; verify the main task without a pointing device. "Menus are the app's command inventory."
- Windows: independent documents usually get independent windows; a document-scoped modal goes in a sheet attached to that document; persistent secondary controls go in an inspector or panel; light contextual choices fit a popover. Keep standard title-bar, traffic-light, full-screen, tabbing and active/inactive behaviour. Restore intentional arrangement (frames, sidebar and inspector state, splits, columns, toolbars, sort) but not surprising transient state.
- Selection: keep keyboard focus distinct from selection; respect active versus inactive windows. Keep native text controls. Command-C should put useful public representations on the pasteboard. Design drag and drop in every meaningful direction, with cancel, invalid-drop recovery and undo.
- Depth without hiding the common path: useful defaults, then configurable splits, columns, toolbars, inspectors, context menus, tooltips, Option-key alternatives, and reset-to-default.
- Review: don't infer a Mac defect from an iOS simulator or preview; name the input method. Probes include keyboard-only workflow, selection types, copy/paste, drag directions, undo, relaunch restoration, resizing, dark appearance, increased contrast, Reduce Motion, reduced transparency.

## 2. window chrome

[justinwetch, Windows]:
- A primary window holds main navigation, content and actions; an auxiliary window serves one task, allows no navigation elsewhere, and typically has a close button.
- Windows adapt fluidly to different sizes. Choose the right moment to open a new window; avoid it as default behavior unless it fits the app.
- Offer a context-menu or File-menu command to open content in a new window.
- Avoid custom window frames or controls; don't replicate the system appearance. Say "window" in user-facing text.
- Windows aren't supported on iOS, tvOS or watchOS.
- macOS: dragging the frame moves the window; dragging edges resizes it. The frame sits above the body and can hold window controls and a toolbar; rarely a bottom bar sits below.
- Window states: **main** (frontmost, one per app), **key/active** (accepts input), **inactive** (not in front; no vibrancy, looks subdued; gray close, minimize and zoom buttons; the key window uses color).
- Custom windows must use the system appearances for each state.
- Avoid critical information or actions in a bottom bar, which people often move offscreen. If needed, show only a little status; otherwise use an inspector, typically on the trailing side of a split view.
- Avoid controls or critical information at the window bottom, and content behind the top-edge camera housing [justinwetch, Layout].
- iPadOS windowed mode: window controls must not overlap toolbar items; move leading toolbar buttons inward.

## 3. sidebar, toolbar, split view on macOS

- Sidebar: row height, text and glyph size follow a small/medium/large sidebar size; people can change sidebar icon size in General settings. Consider auto-hiding when the container resizes. Keep critical items away from the bottom. Generally no more than two hierarchy levels. Don't hide the sidebar by default; macOS offers a show/hide button or View-menu commands [justinwetch, Sidebars].
- Toolbar: sits in the top frame, below or integrated with the title bar; titles can be inline and items have no bezel. **Every toolbar item must also be a menu-bar command**, because people can customize or hide the toolbar [justinwetch, Toolbars]. Title under 15 characters, never the app name. Generally no more than three groups.
- Split view: prefer the 1 pt thin divider; set min/max sizes so the divider stays visible; give several ways to reveal hidden panes [justinwetch, Split views].
- Toggles, checkboxes and radio buttons go in the window body, not the toolbar or status bar [justinwetch, Toggles].
- Settings: in the App menu (Command-Comma), typically a toolbar of panes; dim minimize and maximize; title the window for its pane [justinwetch, Settings].

## 4. menu bar and menus

Menu bar [justinwetch, The menu bar]:
- Order, when present: app name (short), File, Edit, Format, View, app-specific menus, Window, Help. macOS adds the Apple menu at the leading side and menu bar extras at the trailing side.
- Support the standard menus and their order. Disable, don't hide, unavailable items. Use system icons for actions like Copy, Share and Delete.
- Support standard shortcuts for standard items; custom ones only when necessary. Prefer short, one-word menu titles; title case for multiword titles.
- App menu: About first, alone in its group; prefer a name of **16 characters or fewer**; no version number. Then Settings, optional app-level items, Services, Hide, Hide Others, Show All, Quit.
- File menu: New, Open, Open Recent, Close, Save, Duplicate, Rename, Move To, Export As, Revert To, Page Setup, Print. Add an ellipsis when people choose in a separate interface.
- View menu: provide one even if it only holds Enter/Exit Full Screen. Show/hide titles reflect state (Show Toolbar while hidden).
- App-specific menus go between View and Window, even for commands available elsewhere, because the menu bar enables shortcuts and Full Keyboard Access. Order from most to least general.
- Window menu: provide one even with a single window, with Minimize and Zoom. Zoom toggles a content-fit size and the user size; don't use it for full screen. List open windows alphabetically.
- Help menu at the trailing end.
- Dynamic menu items (changed by a modifier key): never the only way to do a task; mainly in menu bar menus; require a single modifier.
- Menu bar extras: symbol in black and clear so the system can tint it; menu bar height **24 pt**. Show a menu, not a popover, unless too complex. Let people decide whether to show it. Don't rely on extras being present.

Menus [justinwetch, Menus]:
- Labels: clear and succinct, generally a verb or verb phrase; title case; remove articles (a, an, the). Show unavailable items dimmed. Append an ellipsis when more input is needed.
- Icons sparingly; treat items in the same group uniformly (icons for all or none).
- Important or frequent items first; group related items with separators; keep related commands in one group. Split long menus or use a submenu.
- Submenus sparingly; generally one level; if a submenu has more than about five items, consider a new menu. Prefer a submenu to indenting items.
- Toggled items: changeable label (Show Map / Hide Map), include a verb if unclear, or a checkmark.

Context menus [justinwetch, Context menus]:
- Hidden by default; on macOS revealed by Control-click or trackpad secondary click.
- Likely current-context commands, not rare ones; short and consistent. Every command is also available in the main interface (toolbar or menu bar).
- Hide unavailable items instead of dimming them, except macOS may show unavailable Cut/Copy/Paste.
- Put frequent items nearest the invocation point. Keyboard shortcuts belong in main menus.
- Separators sparingly, generally no more than about three groups. Menus rarely need a title.

## 5. pointer and keyboard

Pointer [justinwetch, Pointing devices]:
- Respond to mouse and trackpad gestures consistently. Don't redefine systemwide trackpad gestures (Dock, Mission Control).
- Let the pointer reveal controls that fade out. Keep modifier-key results consistent.
- macOS expected behaviors: primary click selects or activates; secondary click reveals contextual menus; scrolling; smart zoom; swipe between pages or full-screen apps.
- Standard pointers signal state: arrow (standard), closed hand (repositioning content), contextual menu (generally only while Control is pressed), crosshair (precise selection), I-beam (text), open hand (drag to reposition), pointing hand (link), operation not allowed, resize pointers, disappearing item, drag copy (Option), drag link (Option-Command).
- iPadOS: add padding around interactive elements, about 12 pt around bezeled ones and about 24 pt around unbezeled ones; contiguous hit regions for custom bar buttons.

Keyboard [justinwetch, Keyboards]:
- Support Full Keyboard Access (iOS, iPadOS, macOS, visionOS).
- Respect standard shortcuts; don't repurpose them for custom actions unless the standard action doesn't apply.
- Common standards: Command-Space Spotlight; Esc cancels; Command-Comma settings; Command-Period cancels an operation; Command-A select all; Command-C copy; Command-W close; Command-Q quit; Command-S save; Command-Z undo; Command-F find; Command-N new; Command-? help. (Standard table in the Keyboards page.)

Focus [justinwetch, Focus and selection]:
- Rely on system focus effects.
- Don't change focus without interaction, except moving to a neighbor when the focused item disappears during keyboard input.
- In iPadOS and macOS, full keyboard access reaches controls, so focus is mainly needed for content like list items, text fields and search fields, not buttons, sliders or toggles.
- Ring text and search fields; highlight list and collection items. Focused list: white text on an accent highlight; unfocused selection: standard text on gray.
- Tab follows reading order.

## 6. accessibility

[justinwetch, Accessibility]: an accessible interface is intuitive, perceivable and adaptable.
- Vision: text enlargement ideally at least 200% (140% watchOS). Contrast 4.5:1 for text up to 17 pt, 3:1 for 18 pt or larger or bold. Provide a higher-contrast scheme under Increase Contrast; check both appearances. Prefer system colors. Convey state with shapes or icons as well as color. Describe the interface for VoiceOver.
- Hearing: don't put crucial information in audio alone; offer captions, subtitles, audio descriptions and transcripts. Pair audio cues with haptics; add visual indicators alongside audio guidance.
- Mobility: control sizes in foundations.md section 3; spacing about 12 pt / 24 pt. Simplest gesture for frequent actions. Offer another interaction for core functionality (a button as well as swipe to dismiss). Label elements for Voice Control. Test VoiceOver, AssistiveTouch, Full Keyboard Access, Pointer Control and Switch Control.
- Keyboard: keyboard-only navigation with Full Keyboard Access; don't override system shortcuts; support Switch Control.
- Cognitive: familiar gestures; minimize time-boxed UI and prefer explicit dismissal. Discoverable controls to start and stop media; consider a global autoplay opt-out. Respond to Dim Flashing Lights. Be cautious with fast or blinking effects. With Reduce Motion on: reduce automatic and repetitive animation, including zooming, scaling and peripheral motion; tighten springs, track gestures directly, avoid z-axis depth animation, replace axis transitions with fades, avoid animating into or out of blurs. Assistive Access (iOS, iPadOS): focus on core functionality, one interaction per screen, ask twice before hard-to-recover actions.
- visionOS comfort: keep UI in the field of view, prefer horizontal layouts, avoid head-anchored content, minimize large repetitive gestures.

kemiljk accessibility [kemiljk-native, ios-accessibility] (written for iOS and iPadOS; the label, focus and preference rules carry to Mac and web):
- Accessibility decides whether a feature works; standard controls carry labels, traits, actions and dismissal for free, so review custom views first.
- Label (what is this), value (its state), hint (what happens). Icon-only controls always need a label. Hide decorative images.
- Traits drive navigation: tappable text or images need the button trait; section titles need the header trait.
- Flatten a multi-part row into one element with a composed label, and re-expose hidden controls as custom actions.
- Nothing gesture-only: every swipe, pinch, drag, tap-outside or shake needs a reachable equivalent (visible close control, escape handling, visible undo).
- Never trap the user: every custom modal needs a visible dismiss control and escape handling.
- Announce changes (screen changed, layout changed, announcement, page scrolled) and move focus sparingly.
- If assistive-tech users need five actions where others need one, treat it as a defect.
- Confirm destructive actions and don't place a destructive control next to a safe one. Supply spoken synonyms for Voice Control.
- Dynamic Type, three rules: all text responds, the layout adapts, informative text never truncates. A fixed point-size font is a review defect. Scale non-text metrics (borders, radii, control and icon sizes) with text. Flip horizontal stacks to vertical at accessibility sizes. Put screens that could overflow in a scroll view. Body text ranges from roughly 14 pt to 53 pt; test smallest and largest.
- Preferences need an initial read and live reaction: Reduce Motion (skip the animation and be in the end state), Reduce Transparency (opaque or thicker surface, re-check contrast), Increase Contrast, Differentiate Without Color, Bold Text, Button Shapes (custom button-like views get a visible shape), Smart Invert.
- Color: semantic system colors; WCAG AA 4.5:1 for body text; aim for 7:1 on custom pairs, more so for captions and footnotes; pair color meaning with a symbol or word.
- Custom-drawn views (charts, canvases) need an accessibility representation.

## 7. affordances

[kemiljk-aff, interface-affordances]: "Affordances make possible actions perceptible. If people cannot tell what they can do, the interaction is incomplete even when the code works."
Defaults:
- Visual cues must match real behaviour.
- Critical actions cannot depend on hover alone.
- Hit targets and spacing match the input method: at least 44×44 pt on Apple touch platforms, 48×48 dp on Android, and 24×24 CSS px minimum on the web (WCAG 2.5.8), with 44 px preferred for touch.
- State changes explain themselves: pressed, selected, expanded, disabled, loading.
- Decorative motion must not impersonate an affordance.
Prefer / reject:
- Prefer persistent cues for primary actions; reject hover-only discovery of essential controls.
- Prefer clear pressed, selected and expanded states; reject identical resting and active styles.
- Prefer cursor, keyboard and touch appropriate targets; reject tiny click areas with large visual icons.
- Prefer disabled styles that also disable behaviour; reject greyed-out controls that still fire handlers.
- Prefer labels that name the action; reject icon-only controls with no accessible name.
Checks by input mode:
- Pointer: hover can enrich, not gate, essential actions.
- Touch: visible tap targets; no hover-dependent UI.
- Keyboard: focus styles are part of the affordance.
- Assistive tech: names, roles and states expose the same possibilities the visuals claim.
Review checklist: can a new user tell what is interactive? Does every interactive element have a perceptible state change? Are essential actions visible without hover? Do icons have names? Do disabled and loading states look and behave disabled or loading? Could reduced-motion or touch users still discover the action?

## 8. writing

[justinwetch, Writing]: clear, plain language; action-oriented, active voice; button labels are verbs; avoid "Click here". One capitalization style per element type. Use possessive pronouns sparingly and avoid "we". Describe gestures correctly for the device ("click" on Mac). Empty states give a clear next step. Errors sit near the problem, avoid blame, and say how to fix it. Placeholders show format by example.
