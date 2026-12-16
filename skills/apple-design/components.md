# apple-design references: navigation, controls, modals and sheets

Source tags as in foundations.md. Unless a line says otherwise, the rules come from the Apple HIG pages distilled by justinwetch.

## 1. navigation patterns

- Match the navigation to the hierarchy. A tab bar is for top-level sections; a sidebar is for more areas than a tab bar can hold; a split view shows a hierarchy beside its detail.
- People must always know where they are, how to get elsewhere and how to go back. Navigation state inside each section is kept when switching [justinwetch, Tab bars].
- Navigation bars: put the title where it belongs, use a Back button that retraces the hierarchy, and prefer standard symbols without text labels for Back and Close [justinwetch, Toolbars].
- wshobson: use navigation stacks for hierarchies and navigation links for detail pushes; sheets for modal tasks; tab views for top-level sections. Its SwiftUI examples cover the APIs, not measurements.
- kemiljk: keep platform back behavior (swipe back from the leading edge on iOS); don't invent a custom back control where the standard one works; keep navigation predictable across sizes [kemiljk-native].

Tab bars [justinwetch, Tab bars]:
- Use tabs for navigation, not actions on the current view; actions go in a toolbar. Keep the bar visible while moving between sections; a temporary modal may cover it.
- Use as few tabs as the hierarchy needs. Avoid overflow: on iOS and iPadOS, when width runs out the trailing item becomes **More** and hides the rest. Don't disable or hide unavailable sections; explain an empty one.
- Label tabs, preferably with one word. Prefer filled SF Symbols.
- Badges (red oval, white number or exclamation point) only for critical new or updated information.
- **iOS:** the bar floats at the bottom over Liquid Glass. With an attached accessory such as the MiniPlayer, scrolling down can minimize it; tapping a tab or scrolling to the top restores it. A dedicated Search tab may sit at the trailing end.
- **iPadOS:** the bar is near the top and can be fixed or convert to a sidebar. If tabs can be customized, aim for **five or fewer default tabs**.
- **tvOS:** height **68 pt**, top edge **46 pt** from the screen top; neither changes.
- **visionOS:** vertical, fixed to the window's leading side; expands when looked at. Supply a symbol (always visible) and a short label (shown on expansion).
- **watchOS:** not supported.

Sidebars [justinwetch, Sidebars]:
- A sidebar needs substantial space; use a tab bar when space is limited.
- Let rich content extend under a Liquid Glass sidebar (horizontal scrolling or a background extension effect). Don't stop the image at the sidebar edge.
- Let people customize contents and order when possible. Use disclosure controls for a lot of content; generally no more than **two hierarchy levels**; for deeper hierarchies put a content list between sidebar and detail.
- Familiar SF Symbols; a custom symbol over a bitmap. Icons use the accent color.
- Let people hide and show the sidebar the platform way, but don't hide it by default.

Split views [justinwetch, Split views]:
- Keep the current selection highlighted in each pane leading to the detail.
- iOS: prefer in a regular environment; in compact space panes can wrap or truncate.
- iPadOS: two or three vertical panes; design for narrow and intermediate widths.
- macOS: vertical, horizontal or combined panes with draggable dividers. Set reasonable minimum and maximum sizes so the divider stays visible. Give several ways to reveal hidden panes (toolbar button, menu command, shortcut). Prefer the **1 pt thin divider**.
- tvOS: default one-third primary, two-thirds secondary; half and half also available.

Toolbars [justinwetch, Toolbars]:
- Distinguish toolbar (acts on content) from tab bar (navigates areas).
- Keep items distinguishable and activatable; decide what goes to overflow as width narrows. On macOS and iPadOS the system adds overflow; don't add one manually.
- Reduce backgrounds and tints that interfere with system effects; use scroll edge effects when needed. Prefer monochrome labels over colorful content. Custom radii should be concentric with bar corners.
- Window title: never the app name; short, under **15 characters**. Omit it only when content supplies context.
- Prefer simple symbols except where a symbol is unclear (for example Edit). Prefer system buttons without borders.
- Use the prominent style for one key action (Done, Submit) at the trailing edge.
- Grouping: leading holds back, sidebar controls and the title; center holds common controls; trailing holds always-available items, search, More and the primary action. Trailing items stay visible at every window size. Group by function and frequency; generally **no more than three groups**. Separate text buttons from symbol buttons.
- iOS: only essential actions in the main area; large titles by default collapse to standard while scrolling and return at the top.

Lists and tables [justinwetch, Lists and tables]:
- Prefer text in lists and tables; consider a collection for widely varied sizes or many images.
- Keep item text succinct; for clipped text in narrow tables a middle ellipsis can distinguish items better.
- Column headings: nouns or short noun phrases, title-style capitalization, no ending punctuation.
- Info button only for more information about a row; disclosure indicator for drill-down. Avoid a trailing section index beside trailing controls.
- macOS: click a column heading to sort; let people resize columns; consider alternating row colors in wide multicolumn tables; use an outline view for hierarchical data.

Search [justinwetch, Search fields]:
- Placeholder states what is searchable. Search as people type when possible. Offer recent searches and suggestions.
- Put the most relevant results first. Scope bars filter by category; tokens encapsulate common terms.

Settings [justinwetch, Settings]:
- Choose defaults that serve most people; minimize settings; detect what you can instead of asking; honor systemwide settings and don't duplicate them.
- Settings open with Command-Comma on a physical keyboard; Esc in games.
- Put view options (visibility, order, filtering) on the affected screen, not in settings.
- macOS: Settings is in the App menu, not a window toolbar; typically a toolbar of panes; restore the last pane.

## 2. controls

Buttons [justinwetch, Buttons]:
- A button combines a style, content and role, and can show an activity indicator in place of its label.
- Make buttons easy for people to choose: hit region at least **44x44 pt (60x60 pt in visionOS)**, with enough space around each.
- Roles: Normal (no specific meaning), Primary (the default, most likely choice, accent color), Cancel, Destructive (can destroy data, system red). Make the most likely choice primary. Never make a destructive button primary, even when it is the most likely.
- Use a prominent style (accent-color background) for the most likely action; keep to one or two prominent buttons per view.
- Distinguish the preferred choice by style, not size. Same-size buttons read as a set.
- Avoid label colors similar to the content layer; over bright, colorful content prefer default monochromatic labels.
- Familiar icons for familiar actions (square.and.arrow.up for share). A short text label uses a few words in title case, often starting with a verb.
- Always give a custom button a press state, or it feels unresponsive.
- iOS, iPadOS: for actions that don't finish instantly, show an activity indicator in the button, optionally with a changed label ("Checkout" to "Checking out…").
- macOS: push buttons are the standard type and can be tinted and be the default button. Use flexible-height push buttons only for tall or variable content, such as two text lines. Append a trailing ellipsis when a push button opens another window, view or app. Square (gradient) buttons act on a view (add or remove rows), hold symbols only, never text, and sit near the view. Help buttons are circular, at most one per window. Image buttons: about **10 px** padding between image and edges, which define the clickable area; generally avoid the system border; label below. Square, help and image buttons go in views, not in the toolbar or status bar.
- macOS and visionOS: hovering briefly shows a tooltip.
- visionOS button sizes: mini 28, small 32, regular 44, large 52, XL 64 pt; button centers at least 60 pt apart.

Toggles [justinwetch, Toggles]:
- Use for two opposing states. Make the difference obvious by fill, background or inner detail; don't rely on color alone.
- iOS, iPadOS: use the switch only in a list row; outside a list, use a toggle-like button. Change the default green only if needed.
- macOS: switches, checkboxes and radio buttons go in the window body, not toolbars or status bars. Don't generally replace a checkbox with a switch. Checkboxes show off, on or mixed (dash). Radio buttons for mutually exclusive options, typically two to five; beyond about five, consider a pop-up button. Space horizontal radio buttons consistently.

Segmented controls [justinwetch, Segmented controls]:
- For closely related choices affecting one object, state or view. Don't mix action and selection segments.
- Limit segments: about **5 to 7** in a wide interface, about **5** on iPhone. Keep sizes consistent. Prefer text or images, not both; label with nouns or noun phrases in title case.
- iOS, iPadOS: for subviews; use a tab bar for separate sections. macOS: consider introductory text and tooltips; use a tab view for main-window switching.

Other controls [justinwetch, Controls, Sliders, Steppers, Pickers, Text fields, Pop-up buttons, Pull-down buttons]:
- Sliders: horizontal track with a thumb, filled up to the thumb; optional icons at the ends. Minimum leading and maximum trailing (horizontal); minimum bottom, maximum top (vertical). Consider a text field and stepper for wide ranges. Don't use a slider for audio volume on iOS; use the volume view. macOS: linear or circular (circular for repeating values like 0 to 360 degrees); consider tick marks and live feedback; label generally sentence case ending with a colon. Not supported on tvOS.
- Steppers: small increments; pair with a field showing the value.
- Pull-down buttons: a menu of items or actions tied to the button's purpose, to clarify its target or customize it. Don't put all of a view's actions in one. Balance length: three or more items can make opening worthwhile; for one or two, consider buttons or toggles. Destructive items appear in red and are confirmed. On iOS a More (ellipsis) pull-down saves space but can hide its contents.
- Pop-up buttons: a flat list of mutually exclusive options that affect content or the view; the button can show the current selection. Give a useful default and make options predictable before opening. Consider it when space is limited and options needn't stay visible. Pull-down buttons are for actions, multiple selection or submenus.
- Pickers: one or more scrollable lists for single or multipart values. Medium-to-long lists; for a short list consider a pull-down; for a very large set a list or table. Keep the picker in context, near the field. Date picker minute interval must divide evenly into 60 (for example 15). iOS date styles: compact, inline, wheels, automatic. Countdown timer up to 23 hours 59 minutes.
- Steppers: two segments to raise or lower a value; they don't show the value, so place one next to a field that does. Suit small changes; pair with a text field for large or widely varying values. macOS: consider Shift-click for a larger step (10 times the default is the example). Not on watchOS or tvOS.
- Text fields: hint or placeholder text shows the expected format.

Menus [justinwetch, Menus, Context menus, The menu bar]: see macos.md for menu bar, context menus and menu items.

## 3. modals, sheets, popovers, alerts

Modality [justinwetch, Modality]:
- Use modality for critical information, confirming or modifying a recent action, a narrowly scoped task, or focused immersive work.
- Keep modal tasks simple, short and streamlined. Avoid "an app within the app"; if subviews are needed, give one path and avoid buttons that look like the dismiss control.
- Always provide an obvious, conventional dismissal: iOS, iPadOS and watchOS commonly a top-toolbar button or swipe down; macOS and tvOS a button in the main content view.
- If dismissal could lose user-generated content, confirm before closing, explain the risk and offer a way out (for example Save in an action sheet).
- Title the task so people can regain their place. Let people dismiss one modal before presenting another. Never more than one alert at once.
- emil: modals should enter and leave along the same path, and dim the parent to focus.

Sheets [justinwetch, Sheets]:
- Always modal on macOS, tvOS, visionOS and watchOS; can be nonmodal on iOS and iPadOS.
- Buttons: Cancel (or Close) exits without saving; Done exits after completing or saving; Back goes to the previous step and does not dismiss. Always pair Done with Cancel or Back; avoid showing all three.
- Consider alternatives for complex or long flows: full-screen modal on iOS and iPadOS; new window or full screen on macOS.
- Show only one sheet at a time from the main interface.
- iOS, iPadOS: Cancel leading, Done trailing. Detents: large (full height), medium (about half) and custom. Include a grabber in a resizable sheet (drag to resize, tap to cycle detents). Support swipe down to dismiss; confirm on unsaved changes. On iPad prefer page or form sheet styles, centered over a dimmed background.
- macOS: a rounded card over its dimmed parent; use a reasonable default size; other app windows must still be able to come forward. Use a panel instead when people repeatedly give input and watch results (find and replace).
- visionOS: centered in the field of view, not from the bottom edge; keep context visible.
- watchOS: only for a custom title or content; keep interactions brief.
- emil: drawer and sheet motion uses a spring with damping about 0.8 and response 0.3 (see motion.md).

Popovers [justinwetch, Popovers]:
- A little information or a few related tasks. Point the arrow directly at the revealing element.
- Close, Cancel or Done only for confirmation and guidance; otherwise close on an outside click or selection.
- Always save work when a nonmodal popover closes automatically; discard only on explicit Cancel.
- One popover at a time, no cascades; nothing over a popover except an alert. Animate size changes. Avoid oversized popovers. Use an alert, not a popover, for warnings.
- iOS, iPadOS: avoid popovers in compact views; use a sheet instead.
- macOS: consider detachable popovers that become panels.

Alerts [justinwetch, Alerts]:
- Use sparingly. Avoid purely informational alerts, alerts for common undoable actions (even destructive ones), and alerts at launch.
- Title, optional informative text, up to **three buttons**.
- Titles clear and succinct, not wrapping past two lines. Sentences use sentence case and ending punctuation; fragments use title case and none.
- Button titles: one or two words, verbs tied to the alert; avoid OK unless purely informational. A cancel button is always titled "Cancel". Title case, no ending punctuation.
- The most likely choice goes trailing in a row or top of a stack; the default button always goes there. Cancel is typically leading or bottom.
- Destructive style only when the destructive action wasn't deliberately chosen. Include Cancel with a destructive action; don't make Cancel the default.
- Other ways to cancel: Esc or Command-Period on an attached keyboard (iOS, iPadOS, macOS, visionOS).
- macOS: use `exclamationmark.triangle` sparingly, only for extra attention such as unexpected data loss.
- visionOS accessory views: maximum 154 pt high, 16 pt corner radius.

Action sheets [justinwetch, Action sheets]:
- For choices tied to an intentional action; use an alert only to confirm or cancel.
- Aim for one-line titles; message only if necessary. Cancel at the bottom for actions that might destroy data.
- Destructive choices in destructive style at the top. Avoid letting an action sheet scroll.
- watchOS: no more than four buttons including Cancel.

Panels (macOS) [justinwetch, Panels]: auxiliary windows for controls or information that affect the active document; can float. Keep them simple and avoid making them the main way to do a task.
