# apple-design references: Apple-style web apps

Tags as in foundations.md. Web specifics come mainly from joe-bell (apple-web-app, reviewed 2026-09-04 against iOS 26.x and macOS 26 / Safari 26). Web apps get Apple's principles and foundations, but not Apple's platform conventions unless the site is meant to behave like an installed app [dickwu].

## 1. scope

- joe-bell covers how a site looks and behaves on iPhone and iPad (Safari or Home Screen) and on Mac (Safari Add to Dock). Service workers, offline caching and push are out of its scope.
- Separate documented behaviour, device observations, community workarounds and optional preferences. Apply a version-specific workaround only when its symptom matches [joe-bell].
- A Mac-only task starts with the Mac rules; don't add iOS startup images or iOS safe-area work for it [joe-bell].
- Installed apps that hide browser controls need usable navigation back or out [joe-bell].
- Preserve pinch zoom and text selection; scope touch suppression to controls or media with an intentional replacement interaction [joe-bell].

## 2. head tags and icons (iOS, iPadOS)

Example head for an iOS edge-to-edge app [joe-bell]:
```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="apple-mobile-web-app-capable" content="yes" />
<meta name="mobile-web-app-capable" content="yes" />
<meta name="apple-mobile-web-app-title" content="Your App" />
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
<meta name="theme-color" content="#f5f5f4" />
<link rel="apple-touch-icon" href="/apple-icon.png" />
<link rel="manifest" href="/manifest.webmanifest" />
```
- Startup images require the `apple-` prefixed capable tag; the unprefixed `mobile-web-app-capable` doesn't enable them. Check the rendered HTML.
- Home-screen label comes from manifest `short_name` (then `name`) since iOS 11.3; `apple-mobile-web-app-title` still wins on older versions.
- iOS ignores much of the manifest: `background_color`, `orientation`, `maskable` icons, and (as of 26.1) `theme_color` for Home Screen apps.
- iOS only accepts PNG icons; SVG and WebP manifest icons are skipped.
- The three `apple-mobile-web-app-*` metas are iOS-only, harmless on macOS.
- iOS 26 opens any site added to the Home Screen as a web app (per-site "Open as Web App" toggle), so a site that never opted in can be in standalone mode.
- `apple-touch-icon`: one **180×180 opaque square PNG**. iOS applies its own mask and shadow; don't pre-round it and don't ship transparency (it composites on black).
- Manifest icons: PNG, at least **192 and 512**, `purpose: "any"`; a separate maskable icon is for Android.
- Render sizes from one vector mark onto an opaque background. Keep icon and splash artwork consistent; match the splash to the first-rendered body background.
- Icons are fetched without cookies; if they redirect to sign-in, iOS falls back to a screenshot. iOS caches icons per Home Screen entry; remove and re-add to see new art.

## 3. viewport, safe areas and touch (iOS)

- Edge-to-edge layout needs `viewport-fit=cover`; without it every inset is 0px.
- Mirror `env(safe-area-inset-*)` into CSS variables once, in `:root`. Express bar heights as `base + inset`, never the inset alone. Header example: `--header-height: calc(3.5rem + var(--safe-area-inset-top))`; sticky header `height: calc(3.5rem + env(safe-area-inset-top)); padding-top: env(safe-area-inset-top)`.
- **Never assume the top inset is above zero.** It is 0px on the SE, often 0px in landscape, and was 0px in standalone on iOS 26.1. A zero inset is valid; keep controls usable and never hide the app waiting for a positive inset.
- Don't branch on `inset > 0` to detect a modern iPhone. Check the design at inset 0px too.
- Don't ship `user-scalable=no` or `maximum-scale=1`; they break pinch zoom. Use `touch-action: manipulation` on tappable elements instead.
- `interactive-widget` is unimplemented in WebKit; keyboard handling uses `visualViewport`.
- iPadOS 26 windowed mode: system window controls sit over the top-left corner and `env()` doesn't report them. Keep primary controls out of that corner, or pad it (community workaround about 64px). The conformance checklist says fixed 64px padding is not required.
- Cold-launch reports favour `100vh` where `100dvh` initially reports a wrong height; treat as a workaround for a reproduced symptom only.
- Standalone scroll root (optional, for background bounce): one scrolling element with `overflow-y: scroll; overscroll-behavior-y: contain; isolation: isolate`. `overscroll-behavior` must be parsed before the first `touchstart`.
- The home indicator auto-hides on iOS 26, but `env(safe-area-inset-bottom)` still reports its space; keep padding bottom bars. Example: `padding-bottom: calc(env(safe-area-inset-bottom) + 0.5rem)`.
- A translucent bar needs a translucent surface and a blur behind it. A progressive blur reads more native than one flat blur; in standalone make it taller because it also covers the status bar.
- Optional styling: suppress the grey tap flash (`-webkit-tap-highlight-color: transparent`) only where another visible state exists; `user-select: none` on chrome only, never body text; `-webkit-touch-callout: none` only on media with its own long-press gesture; `scroll-padding-top` keeps anchors from landing under a sticky header; wrap hover styles in `@media (hover: hover)`.
- On macOS, `viewport-fit=cover` and every safe-area inset are inert: a desktop window has no notch or home indicator, so all four insets are 0px [joe-bell].

## 4. status bar and theme colour (iOS)

`apple-mobile-web-app-status-bar-style` applies only in standalone mode with `apple-mobile-web-app-capable` = yes [joe-bell]:

| value | bar | page draws under it | top inset |
|---|---|---|---|
| default (or absent) | opaque, system/white | no | 0px |
| black | opaque black | no | 0px |
| black-translucent | transparent; clock over the page | yes | real inset |

`black-translucent` is the only fullscreen option; every top-anchored element then needs `padding-top: env(safe-area-inset-top)`.

Safari 26 colour sampling [joe-bell]: Safari 26 doesn't honour `theme-color` for the status bar or bottom address bar; it colours each from the page.
1. Hit-test the horizontal centre of the edge, **4px** inside it. Only fixed and sticky elements and their contents count.
2. Walk up to the first qualifying fixed or sticky ancestor; a narrow fixed element at the centre point hides one below it. Elements with opacity below 0.1 or `visibility: hidden` are skipped.
3. A qualifying element spans at least **90%** of the viewport width, measured after 4px is trimmed from each side.
4. Its background is used when its border box is more than **10px** in both dimensions; a smaller one is sampled from a 2px strip 4 to 6px inside the edge, so an edge bar needs about **6px** depth.
5. A colour with alpha below 0.75 is blended over the page background colour.
6. With nothing qualifying, Safari paints no tint.
- Drive real colours from `prefers-color-scheme`.
- Don't apply iOS sampling thresholds to Mac.

## 5. macOS web apps (Safari Add to Dock)

[joe-bell, macos-add-to-dock]:
- Safari 17 / macOS Sonoma added File → Add to Dock (also in Share). Any site qualifies; a manifest is optional but honoured. The app lives in `~/Applications` with its own Dock icon, menu bar and window.
- No `beforeinstallprompt` on macOS; an install hint should describe File → Add to Dock. Since Safari 18, the browser's own "Open in web app" banner can surface an installed app.
- Manifest: `name` is the app name in Dock, menu bar and Launchpad; `short_name` is parsed but unverified for the label. `display` standalone and fullscreen hide the toolbar; minimal-ui, browser or no manifest show one. `scope` decides in-app vs external navigation (defaults to the origin). `id` distinguishes apps on one origin. `shortcuts` become File-menu and Dock-menu commands (Safari 17.4+). `orientation` doesn't apply.
- Icons: macOS reads manifest `icons`, not `apple-touch-icon` or `favicon.ico` (verified macOS 26.6.2). Ship opaque full-square PNGs at **512 and 1024**; SVG is optional. `purpose: "maskable"` is honoured and macOS applies its squircle mask. With no usable icon, Safari makes a monogram from the first letter. On macOS 26.6.2 the icon is a flat rounded square with the system shadow, with no Liquid Glass treatment.
- Title bar: on macOS 26.6.2 a Dock app's title bar is a snapshot captured at Add to Dock, reading `<body>`'s background; changing it needs removing and re-adding the app. Safari 26 on macOS 26 samples page colour for Safari's own chrome: body background, or a fixed/sticky element at the top edge, reported as at least 90% width on macOS and around 6px tall. Safari 26 on macOS 15 doesn't tint. Users can turn tinting off. Give `<body>` a real background, and any sticky header a real background of its own.
- Cookies are copied once at Add to Dock; localStorage, IndexedDB and cache are not.
- Navigation: in-scope links stay in the app; out-of-scope links open in the default browser; OAuth stays in the app.
- Window: standalone or fullscreen has no toolbar; otherwise Back, Forward and Share, no reload button. Minimum window size **336×186 CSS px**. Size and position were not restored after relaunch on macOS 26.6.2.
- Notifications show the app icon; sound is off by default on macOS, so set `silent` explicitly.
- Not supported as of Sonoma: File System Access, Web Share Target, Window Controls Overlay (re-check before relying on it).
- Detection: `window.matchMedia("(display-mode: standalone)")`. `navigator.standalone` is undefined on macOS.
- Nothing to do on macOS: iOS safe-area work, the `apple-mobile-web-app-*` metas, startup images, touch CSS, Add to Home Screen copy.

## 6. overlays and keyboard (iOS)

joe-bell's overlays-and-keyboard reference covers page dimensions as custom properties, visual viewport height, an absolute page-sized backdrop, a dialog that is sticky and centred on the visual viewport, scroll locking, touchmove prevention, focusing without scroll jumps, fullscreen takeovers, container queries for dialog breakpoints, and `isolation: isolate`. Its headings were read; the recipes inside were not read line by line for this draft.

## 7. conformance checklist

[joe-bell, conformance-checklist]: mark each check Pass, Fail, Not applicable or Unverified, with evidence. Separate static and device outcomes. Record platform, OS build, Safari version and date for device observations. Don't infer an iPhone result from Mac or desktop emulation.
- Installation metadata; asset delivery (anonymous requests return the expected content); icon configuration (iOS opaque 180px PNG touch icon; Mac 512/1024px opaque PNGs); splash configuration and appearance (iOS).
- Safe-area layout; scrolling and bars; status-bar appearance; overlay and keyboard; zoom and selection; iPad window controls.
- Navigation when browser controls are hidden; install hint; state continuity; Mac Dock behaviour.
- Optional polish (progressive blur, tap highlight suppression with visible feedback, extra icon formats, smooth anchor scrolling) is recorded separately from failures.
- A missing optional manifest or startup-image set is not automatically a defect.

## 8. building an Apple-style web screen

[dickwu, web-build]:
- iOS-like for narrow layouts, macOS-like for wide ones; say which was chosen.
- Plan tokens; keep semantic names like `--label` and `--bg-grouped`.
- Two layers: content uses standard backgrounds and materials; navigation and controls float above, and only they may use Liquid Glass.
- System patterns first: bottom tab bar on narrow layouts; sidebar left and toolbar top on wide layouts; grouped lists for settings; one or two prominent buttons per view; segmented control for two to five equal options.
- Adapt by layout width, not device. The example switches at **900 px**, a skill suggestion; Apple adapts by size class.
- Keep motion short: sheets and transitions 0.3 to 0.4 s (skill suggestion). Reduced motion must still work.
- Verify: every text pair reaches 4.5:1 in both schemes (stricter than Apple's 3:1 floor for large and bold); blend semi-transparent colours first; hit area at least 44×44 px on iOS-like layouts; no outside fonts, icons or images unless asked; check both schemes and both widths.
- Contrast maths: linearize each channel `c = v/255`, `c ≤ 0.03928 ? c/12.92 : ((c+0.055)/1.055)^2.4`; `L = 0.2126R + 0.7152G + 0.0722B`; ratio `(L1+0.05)/(L2+0.05)`.
- Does not look like Apple: heavy shadows, rainbow or neon gradients, thick coloured borders; glass blur behind body text; gray on gray failing 4.5:1; tabs that disappear or are disabled instead of explained; informational alerts; thin weights for small text; more than two prominent buttons; long animations that delay the next action.
- Limits: no Apple logo, product image or trademark; no SF font files (use the system font stack); no SF Symbols on the web (use a free icon set with matching stroke weight and name it).

## 9. install hint on iOS

[joe-bell, install-ux]:
- iOS has no install prompt, and beforeinstallprompt doesn't exist there. The Safari flow: open the site in Safari, tap Share, scroll to Add to Home Screen, confirm. Chrome and Firefox on iOS can add to the Home Screen since iOS 16.4 but use different menus. In-app browsers (Facebook, Instagram, Google) can't install.
- Any hint is a pointer to the Share sheet, not an install button.
- On iOS 26 any site added this way opens as a web app by default, with a per-site "Open as Web App" toggle the user can turn off. The layout has to survive both.
- Show the hint only when all hold: Safari on iOS (iPadOS reports a desktop user agent, so fall back to touch points); not already standalone; the user has shown engagement (a second visit or a meaningful interaction); not dismissed before, stored permanently.
- One visit means one new top-level document load, including a reload; in-app route changes don't count. Record the visit before the first eligibility check.
- Copy: say what they get, then how. Show the Share glyph instead of describing it. Example: "Add this to your Home Screen for a full-screen, app-like version. Tap Share, then Add to Home Screen." Avoid the word "install". Give an obvious dismiss control and honour it permanently.
- Storage: a standalone app has its own cookie and storage jar, but Safari copies the site's cookies into it once at install (verified on iOS 26.6), so a user signed in in Safari starts signed in. localStorage and IndexedDB are not copied.
- iOS can evict standalone state; restore recoverable UI state (scroll position, draft input, filters) on launch and save irreplaceable state to the server.
- Standalone removes Safari's Back button. Provide an in-app Back or close control wherever people can leave the entry screen; the edge swipe only works once in-app history exists.
- An out-of-scope link opens in an in-app browser with its own Done control; don't add a second close control there.
- External links never open the installed app on iOS (since iOS 12.2). The manifest scope only decides whether navigation inside the app stays in it.
- Mac: see section 5.

## 10. startup (splash) images on iOS

[joe-bell, splash-screens]:
- iOS and iPadOS only. macOS Dock web apps have no launch image.
- Needs apple-mobile-web-app-capable = yes; the links must be in the HTML of the page that was added; images must load without cookies.
- Each link is rel="apple-touch-startup-image", href "/splash/{width}/{height}/{dpr}?v1", with a media query on device-width, device-height, -webkit-device-pixel-ratio and orientation. Width and height in the media query are CSS points; landscape entries swap them.
- Pixel size = CSS points × device pixel ratio. A wrong size is rejected or stretched.
- WebKit bug 259328 reports an installation keeps its original light or dark startup image after the system appearance changes.
- Provide an image matching the device and orientation; with no matching image, web.dev describes a white launch screen. Verify the launch on the supported iOS build.
- Match the app's first rendered background. Centre the mark well inside the safe area, since the status bar, notch and home indicator overlay the splash. Decorative framing generally works only in portrait. Don't put text that needs translating or frequent updates in the splash; it is cached hard.
- Generate the images, the link list and the device table from one device table. One appearance needs 22 × 2 = 44 images; separate light and dark sets need 88.
- Light and dark sets add a prefers-color-scheme clause and use distinct image URLs.
- Deduplicate by width × height @ dpr: device aliases share triples (iPhone 13, 13 Pro, 14, 15 and 16 are all 390×844@3), so iterating model names can emit about 100 links for 44 unique images.
- Keep old device rows; removing one breaks the splash for that device silently.
- Existing light/dark sets can stay. For a new app with no startup artwork, one neutral set is the suggested start unless matching the installation appearance is a product requirement (a design recommendation, not a verified cache fix).
- Version image URLs when artwork changes; remove and re-add is the retained refresh procedure.
- Open questions joe-bell lists as unverified: whether inserting only the saved theme's links changes selection; whether a reload, manifest change or versioned URL refreshes an installed image; whether an OS update re-evaluates an existing entry.
- Checks: count the emitted links (unique triples × 2 orientations × appearances); request an image with no cookies and expect 200 and image/png; cold-launch and watch the handover.
- Android doesn't use these images.

Pixel sizes for all 22 unique triples (points from joe-bell ios-devices.md, last checked 2026-09-04; pixels computed as points × DPR):

| points (portrait) | DPR | portrait px | landscape px |
|---|---|---|---|
| 320 × 568 | 2 | 640 × 1136 | 1136 × 640 |
| 375 × 667 | 2 | 750 × 1334 | 1334 × 750 |
| 414 × 736 | 3 | 1242 × 2208 | 2208 × 1242 |
| 375 × 812 | 3 | 1125 × 2436 | 2436 × 1125 |
| 414 × 896 | 2 | 828 × 1792 | 1792 × 828 |
| 414 × 896 | 3 | 1242 × 2688 | 2688 × 1242 |
| 390 × 844 | 3 | 1170 × 2532 | 2532 × 1170 |
| 428 × 926 | 3 | 1284 × 2778 | 2778 × 1284 |
| 393 × 852 | 3 | 1179 × 2556 | 2556 × 1179 |
| 430 × 932 | 3 | 1290 × 2796 | 2796 × 1290 |
| 402 × 874 | 3 | 1206 × 2622 | 2622 × 1206 |
| 440 × 956 | 3 | 1320 × 2868 | 2868 × 1320 |
| 420 × 912 | 3 | 1260 × 2736 | 2736 × 1260 |
| 768 × 1024 | 2 | 1536 × 2048 | 2048 × 1536 |
| 810 × 1080 | 2 | 1620 × 2160 | 2160 × 1620 |
| 820 × 1180 | 2 | 1640 × 2360 | 2360 × 1640 |
| 744 × 1133 | 2 | 1488 × 2266 | 2266 × 1488 |
| 834 × 1112 | 2 | 1668 × 2224 | 2224 × 1668 |
| 834 × 1194 | 2 | 1668 × 2388 | 2388 × 1668 |
| 834 × 1210 | 2 | 1668 × 2420 | 2420 × 1668 |
| 1024 × 1366 | 2 | 2048 × 2732 | 2732 × 2048 |
| 1032 × 1376 | 2 | 2064 × 2752 | 2752 × 2064 |

414 × 896 appears at both DPR 2 and DPR 3; DPR is part of the key.

## 11. iOS 26.x notes for web apps

[joe-bell, ios-26-notes]: feature-detect, don't version-sniff; several of these broke, were fixed and broke again within point releases.
- Historical baselines for old iOS: 11.3 brought manifest support and env(safe-area-inset-*); Safari 15 respected theme-color.
- iOS 26.0: position: fixed clipped to the inner viewport (fix: absolute backdrop sized from the scrolling element, sticky centred dialog). Not reproduced on Simulator 26.5 or 27.0. Fully opaque fixed overlays don't fill the viewport; opacity 0.99 restores it. 100dvh left a bottom gap. theme-color ignored. Home indicator auto-hides but the bottom inset still reports its space. Any Home Screen site opens as a web app. overscroll-behavior must be parsed before the first touchstart.
- iOS 26.1: standalone status-bar regression with black-translucent: opaque bar and top inset 0px (WebKit 301994). 100dvh gap fixed. Landscape top inset can be 20pt where earlier releases gave 0.
- iOS 26.2: status-bar regression fixed. Don't hardcode a 26.1 workaround.
- Later (last reviewed 2026-09-04): WebKit 301994 reported again on 26.5.2 (a 62px gap) and the iOS 27 public beta. Primary rule: the layout must be correct when the top inset is 0px. On iOS 26.6.x black-translucent rendered transparent.
- Keyboard handling stays a visualViewport job (WebKit 259770 open).
- In a Safari tab the compact address bar floats just above the keyboard and can cover a dialog or sheet footer (Simulator only; not yet investigated).
- Status bar can lag scroll-driven edge colours by a frame or two after a fast fling; no fix found (iPhone 17, iOS 27.0.1). Delays of 150, 250 or 400ms looked no better.
- A tall normal-flow gradient looked seamless in the 26.5 Simulator but worse on an iPhone 17 with iOS 27.0.1; check on a device.
- iPadOS 26 Windowed Apps is on by default: Home Screen web apps open as resizable windows; window controls overlay the top-left; env() doesn't report them; a black gap can appear at the top; Window Controls Overlay is unsupported. Community workaround: detect not-full-screen by comparing the window with the screen size captured at load, then pad the top-left (one report uses about 64px, that author's choice).
- Cold launch can report wrong initial 100dvh heights and a header jump; 100vh is a workaround for that symptom only.
- Problem table repeats the fixes above: hidden overlays use display: none, not opacity: 0; a 1px line at the bottom edge: colour body only, not html too; rubber-banding behind fixed bars: overscroll-behavior-y: contain.
