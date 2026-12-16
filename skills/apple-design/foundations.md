# apple-design references: foundations

Specs and measurements from Apple's Human Interface Guidelines as distilled by justinwetch (references/hig/, release 2026-09-27, Apple snapshot 2026-09-12), plus the additions and disagreements from the other six sources. Tags: **[justinwetch]** justinwetch/apple-hig (Apple HIG text), **[dickwu]** dickwu/apple-design, **[emil]** emilkowalski/apple-design, **[kemiljk-native]** kemiljk/apple-native-ui, **[wshobson]** wshobson/mobile-ios-design, **[joe-bell]** joe-bell/apple-web-app, **[kemiljk-aff]** kemiljk/interface-affordances. URLs are in sources.md.

## 1. design principles

Apple's eight principles, reintroduced in June 2026 [dickwu, from Apple design-principles.md; emil lists the same eight]:

| principle | Apple's line | question to ask |
|---|---|---|
| purpose | make something meaningful | what is this screen for, and does the design serve it? |
| agency | let people do things their own way | can people explore, skip and recover from mistakes? |
| responsibility | act in people's best interest | are permissions, data use and intent transparent? |
| familiarity | build on what people know | do patterns match the platform and stay consistent? |
| flexibility | adapt to diverse contexts and needs | does it work across sizes, inputs, text sizes and abilities? |
| simplicity | be clear and direct | has every element earned its place? |
| craft | care about every detail | spacing, alignment, wording, animation: is it finished? |
| delight | make it human | is there a feeling here, and is it right? don't mistake delight for decoration |

- emil adds: agency needs forgiveness (easy undo; confirmations only for truly destructive, irreversible actions, used sparingly); familiarity includes "close is always top-left on macOS"; simplicity is not minimalism, and sometimes adding context simplifies; craft means every spacing, timing and alignment value is a deliberate choice; delight is the result of getting the other seven right.
- Older trio, still used by wshobson and kemiljk: **clarity** (legible text at every size, precise icons, subtle adornments), **deference** (UI helps people understand content without competing with it), **depth** (layers and motion convey hierarchy and navigation). kemiljk orders them clarity, then deference, then depth.
- Platform character [wshobson]: iOS is touch-first on compact displays; iPadOS has a larger canvas, multitasking and pointer; visionOS is spatial, with eye and hand input.
- Breaking a convention is allowed only with a concrete user reason and execution good enough to still feel native. Different for its own sake is not a reason [kemiljk-native].
- emil frames design as serving four human needs: safety/predictability, understanding, achievement, joy.

## 2. layout, spacing, safe areas

Layout rules [justinwetch, Layout]:
- Put important content toward the top and leading side in reading order. Align related items; indentation shows subordination. Group with negative space, containers or separators.
- Use progressive disclosure (disclosure triangles, menus, nested views) to cut initial choices.
- Where supported, Liquid Glass separates controls from content. Prefer scroll edge effects to solid or semi-opaque backgrounds under controls. Extend full-screen backgrounds under sidebars, toolbars and tab bars to the window or screen edges.
- If edge-filling art would hide content behind a sidebar or inspector, a background extension can mirror, flip and blur the image under the adjacent components.
- Adapt to window size, size classes, orientation, Dynamic Island, external displays, Display Zoom, resizable iPad and Mac windows, text size and locale. Respect system safe areas, margins and guides.
- Accommodate Dynamic Type: horizontal rows may stack, containers may grow and allow more lines.
- Preview the largest and smallest layouts, several devices, size classes and localizations.
- Background art that gets cropped or letterboxed is scaled to fill without changing its aspect ratio.
- **Choose layout from size classes, not device type or orientation.** Horizontal compact/regular means narrow/wide; vertical compact/regular means short/tall. Keep the same functions as classes change; larger spaces may show more, or turn a tab bar into a sidebar.
- A safe area excludes hardware or views that cover edges (toolbars, tab bars, status bars, Dynamic Island). Keep controls and content out of it.
- Layout guides give standard margins and readable text widths.

Platform layout numbers [justinwetch]:
- **macOS:** avoid controls or critical information at the window bottom (the window can be moved below the screen edge) and content behind the top-edge camera housing.
- **tvOS:** inset primary content **60 pt top and bottom, 80 pt sides**. Grid spacing: 40 pt horizontal and at least 100 pt vertical between unfocused items; unfocused content width runs from 860 pt (2 columns) to 160 pt (9 columns).
- **visionOS:** support resizing; center content horizontally at very large sizes; button centers at least **60 pt apart**; ornaments are for app controls.
- **watchOS:** usually no more than three glyph buttons or two text buttons in a row; full-width text buttons preferred.

Other layout sources:
- Spacing: Apple gives no spacing scale. dickwu's 4, 8, 12, 16, 20, 24, 32 px scale, 10/14/22 px radii and 16 to 20 px container margins are **skill suggestions**, not Apple values [dickwu tokens]. wshobson's SwiftUI code uses margins of 16 (standard), 8 (compact) and 24 (large), with content insets 16 all round, list-row insets 12 top and bottom and 16 leading and trailing, stack spacing 12, and grid spacing 16 or 12 [wshobson; code examples, not Apple text]. Apple's own spacing guidance is the tap-padding rule below: about 12 pt around bezeled elements, about 24 pt around unbezeled ones [justinwetch, Accessibility].
- Branch on size class or available width, never on device idiom; an iPad window can be phone-width [kemiljk-native].
- Design inside the safe area and layout margins; extend past them only for media and games [kemiljk-native].
- Respect safeAreaInset and avoid hardcoded padding at screen edges; use LazyVStack/LazyHStack for long lists [wshobson].
- Safe areas on the web: see web-app.md.

## 3. tap, click and hit targets

| platform | default | minimum | source |
|---|---|---|---|
| iOS, iPadOS | 44×44 pt | 28×28 pt | [justinwetch, Accessibility › Mobility] |
| macOS | 28×28 pt | 20×20 pt | [justinwetch, Accessibility › Mobility] |
| tvOS | 66×66 pt | 56×56 pt | [justinwetch, Accessibility › Mobility] |
| visionOS | 60×60 pt | 28×28 pt | [justinwetch, Accessibility › Mobility] |
| watchOS | 44×44 pt | 28×28 pt | [justinwetch, Accessibility › Mobility] |

- Buttons page: as a general rule the hit region is at least **44x44 pt (60x60 pt in visionOS)**, with enough space around a button to set it apart [justinwetch, Buttons].
- Spacing between controls: about **12 pt** around bezeled elements and about **24 pt** around the visible edges of unbezeled ones reduces accidental taps [justinwetch, Accessibility; the same 12/24 pt for pointer hit padding, Pointing devices].
- dickwu's Liquid Glass checklist: glass never shrinks hit regions below the platform minimum, 44×44 pt default and 28×28 pt minimum on mobile, 28×28 pt default and 20×20 pt minimum on desktop [dickwu].
- kemiljk affordances: at least **44×44 pt** on Apple touch platforms, **48×48 dp** on Android, **24×24 CSS px** minimum on the web (WCAG 2.5.8), with **44 px** preferred for touch [kemiljk-aff]. "Tiny click areas with large visual icons" is on its reject list.
- dickwu web build: every interactive element at least **44×44 px on iOS-like layouts** [dickwu].
- macOS image buttons: about **10 px** of padding between image and button edges, which define the clickable area [justinwetch, Buttons › macOS].
- visionOS button sizes: mini 28 pt, small 32 pt, regular 44 pt, large 52 pt, XL 64 pt; add 4 pt padding around buttons 60 pt or larger so hover effects don't overlap [justinwetch, Buttons › visionOS].

**Disagreement to show:** for macOS/desktop the Apple default is 28×28 pt and the minimum 20×20 pt [justinwetch]. For web, kemiljk gives 24×24 CSS px as the WCAG minimum and 44 px preferred for touch [kemiljk-aff]. Phone-oriented checks use 44×44. Apply the row for the platform in front of you, and say which one you used.

## 4. typography

Legibility [justinwetch, Typography › Ensuring legibility; same table in Accessibility]:

| platform | default | minimum |
|---|---|---|
| iOS, iPadOS | 17 pt | 11 pt |
| macOS | 13 pt | 10 pt |
| tvOS | 29 pt | 23 pt |
| visionOS | 17 pt | 12 pt |
| watchOS | 16 pt | 12 pt |

- Avoid light weights. With system fonts prefer Regular, Medium, Semibold or Bold; avoid Ultralight, Thin and Light, especially at small sizes. Thicker weights read better at small sizes.
- Hierarchy comes from weight, size and color together; keep the relative hierarchy when people change text size. Minimize the number of typefaces.
- System fonts: San Francisco (SF Pro, SF Compact, SF Arabic, SF Armenian, SF Georgian, SF Hebrew, SF Mono) and New York (serif). They are variable fonts with dynamic optical sizes. SF Symbols match adjacent text weight and align automatically.
- A text style sets weight, point size and leading and scales with the text-size setting. Prefer built-in text styles. Loose leading helps wide columns; avoid tight leading for three or more lines.
- Don't embed system fonts. On the web use the system font stack [justinwetch; dickwu repeats it].
- Custom fonts must stay legible and implement Dynamic Type and Bold Text themselves.
- Dynamic Type works in iOS, iPadOS, tvOS, visionOS and watchOS. **macOS does not support Dynamic Type.** Grow meaningful icons with text size; keep truncation to a minimum; stack inline items at large sizes; keep primary elements near the top.
- If needed, adjust tracking in mockups; running apps adjust system-font tracking automatically [justinwetch].

iOS, iPadOS Dynamic Type, default size L (size/leading in pt) [justinwetch]:

| style | weight | L (default) | emphasized | AX5 (largest) |
|---|---|---|---|---|
| Large Title | Regular | 34/41 | Bold | 60/70 |
| Title 1 | Regular | 28/34 | Bold | 58/68 |
| Title 2 | Regular | 22/28 | Bold | 56/66 |
| Title 3 | Regular | 20/25 | Semibold | 55/65 |
| Headline | Semibold | 17/22 | Semibold | 53/62 |
| Body | Regular | 17/22 | Semibold | 53/62 |
| Callout | Regular | 16/21 | Semibold | 51/60 |
| Subhead | Regular | 15/20 | Semibold | 49/58 |
| Footnote | Regular | 13/18 | Semibold | 44/52 |
| Caption 1 | Regular | 12/16 | Semibold | 43/51 |
| Caption 2 | Regular | 11/13 | Semibold | 40/48 |

Smallest standard size xS: Large Title 31/38, Body 14/19, Caption 2 11/13. dickwu's tokens table matches these values and converts 1 pt = 1 CSS px at the default size [dickwu].

macOS built-in text styles (pt) [justinwetch]:

| style | weight | size | line height | emphasized |
|---|---|---|---|---|
| Large Title | Regular | 26 | 32 | Bold |
| Title 1 | Regular | 22 | 26 | Bold |
| Title 2 | Regular | 17 | 22 | Bold |
| Title 3 | Regular | 15 | 20 | Semibold |
| Headline | Bold | 13 | 16 | Heavy |
| Body | Regular | 13 | 16 | Semibold |
| Callout | Regular | 12 | 15 | Semibold |
| Subheadline | Regular | 11 | 14 | Semibold |
| Footnote | Regular | 10 | 13 | Semibold |
| Caption 1 | Regular | 10 | 13 | Medium |
| Caption 2 | Medium | 10 | 13 | Semibold |

tvOS: Title 1 76/96 down to Caption 2 23/30. watchOS Body is 16/18.5 at the L default, Footnote 2 is 10/12.5 at xS. Full tables are in the justinwetch typography page.

Tracking, SF Pro (1/1000 em, pt) [justinwetch, Typography › Tracking values], for mockups: 6 pt +41 (+0.24); 8 pt +26 (+0.21); 10 pt +12 (+0.12); 11 pt +6 (+0.06); 12 pt 0; 13 pt -6 (-0.08); 14 pt -11 (-0.15); 15 pt -16 (-0.23); 16 pt -20 (-0.31); 17 pt -26 (-0.43); 20 pt -23 (-0.45); 22 pt -12 (-0.26); 24 pt +3 (+0.07); 28 pt +14 (+0.38); 34 pt +12 (+0.40); 48 pt +8 (+0.35); 80 pt 0. SF Pro Rounded stays positive up to about 76 pt.

Type on the web and in motion work [emil, Typography]:
- Tracking is size-specific, never one fixed value: large display text wants negative tracking, small text slightly positive. Tighten headings (emil's example: **-0.02em** on display text) and leave body near **0**.
- Leading tracks size inversely: tight on large headings (example line-height **1.05**), looser on body (example **1.5**).
- Build hierarchy from weight, size and leading as a set. Emphasize with weight.
- Respect the user's text-size setting; use rem/em spacing so larger text doesn't break layout.
- Default to the platform system font; it already has optical sizing and tracking tables.
- Note: the SF Pro table above shows tracking turning slightly positive again between about 24 and 76 pt, so "tighten large text" is emil's rule of thumb, not a fixed Apple value.

Other type sources:
- wshobson lists the iOS sizes (Large Title 34 bold, Title 28 semibold, Title 2 22, Title 3 20, Headline 17 semibold, Body 17, Callout 16, Subheadline 15, Footnote 13, Caption 12, Caption 2 11) and scales custom fonts with `.custom(name, size: 17, relativeTo: .body)`.
- kemiljk: think in text styles, not point sizes; a fixed `.font(.system(size:))` is a review defect; body text ranges from roughly **14 pt to 53 pt** across settings; scale non-text metrics (borders, radii, control and icon sizes) with the text; flip horizontal stacks to vertical at accessibility sizes; cap sizes rarely and generously [kemiljk-native].
- Text wraps, it doesn't clip. Never truncate text that names or confirms an action. Give long text a readable width on wide windows. Confine a brand font to titles and scale it against a text style [kemiljk-native].

## 5. color

[justinwetch, Color]:
- Don't use one color to mean different things, especially for status or interactivity.
- All colors must work in light, dark and increased-contrast contexts. Prefer system colors. Custom colors need light and dark variants, each with a more differentiated increased-contrast option. Even single-appearance apps supply both for Liquid Glass adaptivity.
- Test in bright and dim light and on different devices.
- Don't rely on color alone; add text or glyph shapes. Watch for color-blind confusion and cultural meaning (rising stocks are green in English, red in Chinese).
- Don't hard-code system color values; they change between releases. Don't redefine semantic meanings (separator color is not text color).
- Liquid Glass has no inherent color and takes on the color behind it. Smaller bars adapt between light and dark; sidebars are more opaque. Apply color sparingly to the material and its symbols or text. For a primary action, color the background, not the symbol or label. Avoid similar colors in control labels over colorful content.
- Images: sRGB is accurate on most displays; use Display P3 for wide color.

System colors, RGB [justinwetch, Color › Specifications]:

| name | light | dark | increased contrast light | increased contrast dark |
|---|---|---|---|---|
| Red | 255,56,60 | 255,66,69 | 233,21,45 | 255,97,101 |
| Orange | 255,141,40 | 255,146,48 | 197,83,0 | 255,160,86 |
| Yellow | 255,204,0 | 255,214,0 | 161,106,0 | 254,223,67 |
| Green | 52,199,89 | 48,209,88 | 0,137,50 | 74,217,104 |
| Mint | 0,200,179 | 0,218,195 | 0,133,117 | 84,223,203 |
| Teal | 0,195,208 | 0,210,224 | 0,129,152 | 59,221,236 |
| Cyan | 0,192,232 | 60,211,254 | 0,126,174 | 109,217,255 |
| Blue | 0,136,255 | 0,145,255 | 30,110,244 | 92,184,255 |
| Indigo | 97,85,245 | 109,124,255 | 86,74,222 | 167,170,255 |
| Purple | 203,48,224 | 219,52,242 | 176,47,194 | 234,141,255 |
| Pink | 255,45,85 | 255,55,95 | 231,18,77 | 255,138,196 |
| Brown | 172,127,94 | 183,138,102 | 149,109,81 | 219,166,121 |

iOS, iPadOS grays:

| gray | light | dark | IC light | IC dark |
|---|---|---|---|---|
| systemGray | 142,142,147 | 142,142,147 | 108,108,112 | 174,174,178 |
| systemGray2 | 174,174,178 | 99,99,102 | 142,142,147 | 124,124,128 |
| systemGray3 | 199,199,204 | 72,72,74 | 174,174,178 | 84,84,86 |
| systemGray4 | 209,209,214 | 58,58,60 | 188,188,192 | 68,68,70 |
| systemGray5 | 229,229,234 | 44,44,46 | 216,216,220 | 54,54,56 |
| systemGray6 | 242,242,247 | 28,28,30 | 235,235,240 | 36,36,38 |

Semantic colors: iOS uses `label`, `secondaryLabel`, `tertiaryLabel`, `quaternaryLabel`, `placeholderText`, `separator`, `opaqueSeparator`, `link`, and grouped vs plain background sets (primary, secondary, tertiary). macOS uses purpose-named colors such as `labelColor`, `secondaryLabelColor`, `controlAccentColor`, `keyboardFocusIndicatorColor`, `windowBackgroundColor`, `separatorColor`, `selectedContentBackgroundColor` [justinwetch].

Other color sources:
- Use fewer colors than feels natural. Settle the background first, then four text roles (heading, subheading, body, secondary). Put the brand color in the accent and reuse it for the primary button. Name colors by role, with light, dark and high-contrast variants. Expect the system to lighten dark backgrounds on elevated surfaces [kemiljk-native].
- wshobson: always use semantic colors (`.primary`, `.secondary`, `.background`) for automatic light/dark; avoid hardcoded colors.
- dickwu notes Apple publishes system color hex values as images, so its stylesheet values are its own: `--accent` #007aff light / #0a84ff dark, with `--accent-fill` #0071ec so white text reaches 4.5:1, because #007aff with white is only **4.02:1** [dickwu tokens].

## 6. contrast

| rule | value | source |
|---|---|---|
| text up to 17 pt, any weight | 4.5:1 | [justinwetch, Accessibility › Vision] (WCAG AA, used by Accessibility Inspector) |
| 18 pt or larger, or bold | 3:1 | [justinwetch, Accessibility › Vision] |
| Dark Mode, all text | at least 4.5:1; for custom colors strive for 7:1, especially small text | [justinwetch, Dark Mode] |
| all text, both schemes | 4.5:1 (stricter than Apple's floor for large and bold text) | [dickwu, skill suggestion] |
| body text | WCAG AA 4.5:1; aim for 7:1, more so for captions and footnotes | [kemiljk-native] |
| text enlargement | at least 200% (140% in watchOS) | [justinwetch, Accessibility] |

If the default scheme misses the minimums, provide a higher-contrast scheme when Increase Contrast is on, and check both light and dark [justinwetch].

## 7. materials and Liquid Glass

Apple's materials [justinwetch, Materials]:
- Two kinds: Liquid Glass, a dynamic functional layer for controls and navigation floating above content; and standard materials, which differentiate content-layer elements.
- Don't use Liquid Glass in the content layer. Exception: a transient interactive control there, like a slider or toggle, can take on glass while activated.
- Use it sparingly on custom controls; system components get it automatically.
- **Regular** blurs and adjusts background luminosity; scroll edge effects add blur and reduce opacity. Use it when the background could hurt legibility or the component holds a lot of text (alerts, sidebars, popovers). It looks darker over dark backgrounds and lighter over light ones.
- **Clear**: only over visually rich backgrounds. Over bright content, consider a dark dimming layer at **35% opacity**; not needed over dark content or when standard playback controls bring their own dimming.
- Standard materials: choose by meaning, not apparent color. Use system vibrant colors on materials. Thicker materials give better contrast; thinner ones keep context.
- iOS, iPadOS: ultra-thin, thin, regular (default), thick. Vibrancy levels for labels (default, secondary, tertiary, quaternary), fills and one separator level. Avoid quaternary labels on thin and ultra-thin materials.
- macOS: purpose-named materials; blending behind the window or within the window.
- visionOS: windows use adaptive glass; no distinct Dark Mode.

dickwu's curated Liquid Glass guide adds [dickwu]:
- Use a scroll edge effect instead of a solid background under bars; extend rich content under the sidebar.
- Review checklist: (1) glass only on floating controls and navigation, never on backgrounds, cards, list rows or content containers; (2) restraint, only the few most important custom elements, no glass stacked on glass; (3) regular for text-heavy surfaces, clear only over media, with the 35% dimming layer considered over bright media; (4) one, at most two, tinted primary actions per view, monochrome labels over colorful content; (5) accessibility states: opaque fallback for Reduce Transparency, stronger fills and borders for Increase Contrast, no morphing or refraction under Reduce Motion; (6) content fades where it meets a bar; (7) targets as in section 3.
- Cross-platform approximations, labeled by dickwu as starting points, not Apple specs: regular blur about 20 to 40 px, clear about 8 to 16 px; regular fill about 60 to 80% opacity, clear about 20 to 40%; saturation boost about 1.2 to 1.5×.
- `UIDesignRequiresCompatibility` runs the old design, is temporary, and is ignored when building for iOS, iPadOS, Mac Catalyst or macOS 27 or later.

emil's materials rules for the web [emil]:
- Build nav, toolbars and sheets as translucent layers (`backdrop-filter` plus a semi-transparent background) with content scrolling under them. emil's example toolbar: `rgba(255, 255, 255, 0.6)`, `blur(20px) saturate(180%)`, and a 1 px bright top edge.
- Material weight encodes hierarchy: heavier materials separate structural regions like sidebars; lighter ones draw attention to controls. Never stack a light translucent surface on another.
- Bigger surfaces read as thicker: stronger blur and a deeper shadow. Heavier shadow over busy content.
- Dim to focus (modal, with a scrim); separate to keep flow (non-blocking panel, no scrim). Stacked sheets dim and push back each parent.
- Over translucent surfaces avoid flat gray text: use higher contrast, slightly heavier weight and a small letter-spacing bump.
- Use scroll edge effects, not 1 px dividers, and only where floating UI overlaps content.
- Materialize, don't just fade: animate blur radius and scale together.
- `prefers-reduced-transparency`: raise opacity and drop the blur. `prefers-contrast: more`: near-solid backgrounds with a defined border.

wshobson shows `.ultraThinMaterial` and `.regularMaterial` in a rounded rectangle of corner radius 12, card shadow black at 0.1 opacity, radius 8, y 4, and an elevated pair of shadows radius 2 y 1 plus radius 8 y 4 [wshobson].

## 8. dark mode

[justinwetch, Dark Mode]:
- Applies to iOS, iPadOS, macOS and tvOS. Not supported in visionOS or watchOS.
- Avoid an app-specific appearance setting; support both appearances and Auto, which can switch while the app runs.
- Test both modes with Increase Contrast and Reduce Transparency, separately and together. In Dark Mode, Increase Contrast can reduce contrast between dark text and dark backgrounds.
- A dark-only interface is rare, for immersive media viewing.
- Dark Mode uses dimmer backgrounds and brighter foregrounds; it is not an inversion.
- Use semantic colors; custom colors get bright and dim variants. Contrast at least 4.5:1; strive for 7:1 for custom colors, especially small text.
- Slightly darken a content image with a white background so it doesn't glow.
- Icons: SF Symbols with dynamic colors or vibrancy; separate light/dark variants only if needed.
- iOS, iPadOS: base (dimmer, recedes) and elevated (brighter, advances) background sets; the system raises the background when a sheet or popover appears. Custom backgrounds can break this.
- macOS: with the graphite accent, window backgrounds pick up the desktop picture. Custom bezeled components may use transparency only in a neutral state.
- Design dark appearance from the start; supply dark variants of bright illustrations [kemiljk-native].
- No app-level light/dark switch for end users; follow the system [dickwu].

## 9. icons and SF Symbols

Interface icons [justinwetch, Icons]:
- Simple, recognizable, familiar metaphors. Keep icons consistent in size, detail, stroke weight and perspective; adjust for optical weight. Match icon weight to adjacent text.
- Optically align asymmetric icons and bake the offset into the asset padding.
- Selected-state art only when needed; standard components update selection automatically, and a selected toolbar icon takes the accent color.
- Inclusive imagery. Text only when essential, with a flipped RTL version for abstract text.
- Custom icons as PDF or SVG; PNG needs multiple resolutions.
- Give custom icons accessibility labels. Avoid replicas of Apple hardware.

Standard symbols for common actions [justinwetch, Icons]: cut `scissors`, copy `document.on.document`, paste `document.on.clipboard`, done/save `checkmark`, cancel/close `xmark`, delete `trash`, undo `arrow.uturn.backward`, redo `arrow.uturn.forward`, compose `square.and.pencil`, add `plus`, more `ellipsis`, search `magnifyingglass`, filter `line.3.horizontal.decrease`, share/export `square.and.arrow.up`, print `printer`, account `person.crop.circle`, bold `bold`, italic `italic`, underline `underline`.

SF Symbols [justinwetch, SF Symbols]:
- Rendering modes: monochrome; hierarchical (about 100% / 50% / 25% opacity by layer); palette (two or more colors); multicolor. Check the automatic mode in every context.
- Gradients from SF Symbols 7, best at larger sizes.
- Variable color shows a changing value from 0% to 100%; use it for change, not depth.
- Nine weights, ultralight through black, matching SF weights. Scales small, medium (default), large, relative to cap height.
- Variants: outline (toolbars, lists, beside text), fill (iOS tab bars, swipe actions, accent selection), enclosed (small-size legibility), slash (unavailable).
- Animations: appear/disappear, bounce, scale, pulse, variable color, replace (down-up, up-up, off-up), Magic Replace, wiggle, breathe, rotate, draw on/off (SF Symbols 7+). Use them judiciously.
- Custom symbols match system symbols in detail, optical weight, alignment and perspective, and carry VoiceOver labels.
- SF Symbols terms bar their use in app icons, logos or trademarks. dickwu adds: SF Symbols are not licensed for the web; use a free icon set whose stroke weight matches the text, and name it.
- kemiljk: size symbols with a font or image scale, not a frame; choose the rendering mode on purpose; directional symbols follow layout direction; some symbols may only depict the Apple feature they represent.

## 10. app icons

[justinwetch, App icons]:

| platform | layout shape | system mask | layout size | style |
|---|---|---|---|---|
| iOS, iPadOS, macOS | square | rounded rectangle | 1024×1024 px | layered |
| tvOS | landscape rectangle | rounded rectangle | 800×480 px | layered (parallax) |
| visionOS | square | circular | 1024×1024 px | layered (3D) |
| watchOS | square | circular | 1088×1088 px | layered |

- Appearances on iOS, iPadOS, macOS: default, dark, clear light, clear dark, tinted light, tinted dark. Supply variants as desired; the system generates missing ones. Keep core features consistent across variants.
- Color spaces: sRGB, Gray Gamma 2.2, Display P3 (wide gamut on iOS, iPadOS, macOS, tvOS, watchOS).
- Layers: background plus one or more foreground layers (tvOS two to five; visionOS background plus one or two). Prefer clear foreground edges and vector layers; imported backgrounds must be full-bleed and opaque. Supply **unmasked** layers and let the system mask.
- Design: one core concept, minimal shapes, solid or gradient background. Filled overlapping shapes over outline-only. Text only when essential. Prefer illustration to photos; avoid thin lines, sharp corners, UI replicas and screenshots. No Apple hardware.
- Let the system provide blurs, highlights, shadows and glows; custom static effects can interfere.
- tvOS needs a safe zone because focus scales and moves the icon. watchOS: avoid a black background.
- Web app icons differ: see web-app.md.

## 11. images

[justinwetch, Images]: provide @1x/@2x/@3x as needed: iPadOS and watchOS @2x; iOS @2x and @3x; visionOS @2x or higher; macOS and tvOS @1x and @2x. Design at the lowest resolution and scale up. Formats: de-interlaced PNG for bitmaps, JPEG or HEIC for photos, PDF or SVG for flat art. Include a color profile. Decoded image memory is about width × height × 4 bytes (a 1718 × 2048 image is about 13 MB), so downsample to display size [kemiljk-native].

## 12. branding

[justinwetch, Branding]: use the brand voice; apply accent color judiciously and keep it off most controls, saving it for primary actions and status such as unread badges or the selected tab icon; brand color can live in the content layer under Liquid Glass. A custom font is fine if legible and Dynamic Type aware. Keep platform sizing, placement and behavior when customizing components. Defer branding to content. Don't repeat the logo through the app. Don't use the launch screen for branding. Apple trademarks must not appear in an app name or images.
