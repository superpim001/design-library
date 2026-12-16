# apple-design references: system experiences, platforms and frameworks

Pages of justinwetch/apple-hig (Apple HIG snapshot 2026-09-12) read in full after the first draft, plus the later reads of dickwu, joe-bell and kemiljk. Tags as in foundations.md. Most of this file is for iPhone, iPad, TV, Watch, Vision Pro and system surfaces. For Piano Coach (desktop only) the useful parts are the macOS rows, the heritage and writing notes, and the code-audit checks.

## 1. platforms

**Designing for iOS** [justinwetch]: held in one or both hands, portrait or landscape, viewed from no more than a foot or two. Limit onscreen controls and keep secondary actions discoverable with minimal interaction. Middle or lower controls are easier to reach; support swipe-back and swipe actions on list rows. Adapt to orientation, Dark Mode and Dynamic Type. Use system capabilities such as payments, biometrics and location instead of asking people to type data.

**Designing for iPadOS** [justinwetch]: large display, viewed within about 3 feet; touch, keyboard, trackpad, Apple Pencil and voice, often combined. Elevate important content; minimize modal views and full-screen transitions. Adapt to orientation, multitasking, Dark Mode and Dynamic Type, including the move to macOS.

**Designing for tvOS** [justinwetch]: people sit often 8 feet or more from the TV. Support the focus system (items highlight and expand as focus moves), the Siri Remote, edge-to-edge artwork and subtle animation. Make sign-in easy and infrequent; switch profiles automatically.

**Designing for visionOS** [justinwetch]: apps launch in the Shared Space; people look and tap (indirect) or touch directly. Use the minimum immersion each moment needs. Keep content in the field of view and avoid jarring motion. Safety: not for use near hazards or while driving; ages 13 and up.

**Designing for watchOS** [justinwetch]: many glances a day, each often under a minute. Quick, single-screen interactions; minimize navigation depth; use the Digital Crown for scrolling. Complications and notifications often get more use than the app.

**iPhone Duo** [justinwetch, Designing for iPhone Duo, new page dated 2026-09-09]:
- Size classes: outer display compact width, inner display regular width. Design for size classes, not poses.
- Avoid fixed widths and display-specific dependencies; use margins and safe-area insets.
- Keep functionality, state and hierarchy across displays and poses. More space may reveal another level (Mail shows list or message closed, both open).
- Games may lock orientation but must fill the screen, keep text and control sizes consistent, and prefer changing aspect ratio to letterboxing.
- Reserved regions: outer camera (always in a corner; expands into the Dynamic Island for Live Activities), inner camera (moves UI aside when active), folding region (when partially open). Alerts, context menus, sheets and standard split views adapt to the fold. For custom components use reserved-region APIs; prefer even grid column counts; move only what is necessary.
- Arrangement views: split (side by side when wider than tall) or overlay (primary over secondary; separate sides while folded). Side-by-side or stacked maps to split; layered maps to overlay. Navigation goes around arrangements, not inside.
- Vertical controls: on the outer display's trailing edge, top to bottom: Dynamic Island, status bar, toolbar, tab bar. Inner landscape keeps side controls; inner portrait keeps horizontal bars. Stay on the same side in right-to-left languages. In general, don't override default bar placement.
- Order in a vertical bar: primary navigation (Back/Close) first, then prominent actions (Done). Overflow goes bottom to top. Set visibility priority by group, then item, so frequent and badged actions overflow last.
- Group items with ToolbarItemGroup / UIBarButtonItemGroup; no fixed spacing. Give every non-text item a title and a symbol. Minimize text buttons; they stay horizontal.
- Navigation-focused views keep the tab bar and overflow toolbar items; task-focused views minimize the tab bar. Use the system overflow menu; reserve the ellipsis for overflow.
- Full display width suits visual, immersive, non-scrolling screens. Calculator reflows from four columns of five to five columns of four on the outer display.

**Duo checklist extras** [justinwetch, references/duo-checklist.md, paraphrasing the HIG and Apple tech talks T461 to T466]:
- The edge-to-edge layout with vertical bars needs a build with Xcode 27.1 / iOS 27.1 SDK.
- Outer portrait: compact width, regular height. Outer landscape: compact, compact. Inner: regular, regular.
- Use scene bounds instead of UIScreen.main. UIRequiresFullScreen is honored but the app still resizes.
- Vertical bars need system-managed bars; custom toolbars are not considered.
- Items too wide for the side (text buttons, segmented controls) stay in the horizontal bar. Replace inline counts with a badge. Items that switch between symbol and text stay horizontal.
- Vertical bars get a background under Reduce Transparency; custom content must stay legible.
- Outer display: safe areas are asymmetric; handle each side independently. Inset is the usual choice; mixed means full-width background over inset scrolling content.
- Inner display: don't ship a stretched iPhone app. Options: split view, width reflow, tab bar as sidebar (dense apps). Keep the same hierarchy inside and out. Inner sheets are centered with horizontal bars; a sheet placed on the right gets a vertical bar.
- Scrolling content need not avoid the fold. Displacement moves only high-priority custom controls, with small adjustments; continuous scrolling content doesn't displace.
- Split View: each app's controls go on its outer edge. A pinned Picture in Picture window sits at the top and the app resizes vertically.
- A table-pose layout is optional and must never tie functionality to a pose.
- New windows open only on the inner display. Hinge data is for interactions and effects, never layout.
- Camera: two front cameras; the virtual front camera is capped at 1080p60.
- Tensions the checklist lists: which side the bars sit on; orientation locking; per-pose layout; how far fold avoidance reaches.

**Duo mode workflow** [justinwetch, references/duo.md]: five stages, resume, assess, match, decide, build, verify, native only (no HTML or image mockups). It forbids web mockups, which conflicts with this skill's habit of showing visual options; treat it as Justin's own workflow for native app code, not a rule for Jose's design options.

**Spatial layout (visionOS)** [justinwetch]: don't head-lock content; keep depth out of text. Regular button centers at least 60 pt apart, with 16 pt or more between buttons.

**Ornaments (visionOS)** [justinwetch]: keep an ornament no wider than the window; system toolbars and tab bars are ornaments.

**Eyes (visionOS)** [justinwetch]: content read over time sits at least 1 m away; margin at least 16 pt around interactive items, or centers at least 60 pt apart.

**Digital Crown** [justinwetch]: visionOS apps don't receive direct Crown data; watchOS uses detents; apps don't respond to Crown presses.

**Immersive experiences (visionOS)** [justinwetch]: prefer launching in the Shared Space or mixed immersion. Progressive and full immersion add a boundary about 1.5 m from the starting head position. Progressive immersion defaults to a 120° to 360° range adjusted by the Digital Crown. Don't encourage movement in progressive or full immersion. Make immersion changes smooth, entered and exited by a clear action; an exit control says whether it returns or quits.

## 2. system experiences

**Widgets** [justinwetch; dickwu hig/widgets.md, Apple change 2026-10-13]:
- Standard margins 16 pt; 11 pt for tighter groupings. Text generally 11 pt or larger; don't rasterize text.
- Prefer dynamic information; a widget that repeats the app icon adds little. Offer multiple sizes only when each adds value; don't stretch a small layout to fill a large one.
- Animations up to 2 seconds. Updates draw on a system budget; show when data was last updated if people check more often than it updates.
- Interact with buttons and toggles; inline accessory widgets have one tap target. Deep-link to the related content.
- visionOS widgets stay legible at 75 to 125 percent scale.
- Apple HomeView (added 2026-10-13): widgets are the small system family; the Modular face holds up to four widgets, one Modular face per household; each enrolled member has a personalized Home Screen.
- iOS dimensions (pt), small / medium / large / circular / rectangular / inline: 430×932 and 428×926: 170×170 / 364×170 / 364×382 / 76×76 / 172×76 / 257×26. 393×852 and 390×844: 158×158 / 338×158 / 338×354 / 72×72 / 160×72 / 234×26. 320×568: 141×141 / 292×141 / 292×311, no accessories.
- watchOS Smart Stack widget (pt): 40mm 152×69.5, 41mm 165×72.5, 44mm 173×76.5, 45mm 184×80.5, 49mm 191×81.5.

**Live Activities** [justinwetch; dickwu hig/live-activities.md, Apple change 2026-10-13]:
- For tasks with a clear start and end, ideally no longer than eight hours. No ads. Avoid sensitive information on the Lock Screen.
- Animations at most 2 seconds; none on Always-On displays with reduced luminance.
- Lock Screen standard margin 14 pt. Dynamic Island corner radius 44 pt.
- After it ends, the Lock Screen keeps it up to four hours; a custom dismissal of 15 to 30 minutes suits most cases. It leaves the Dynamic Island and CarPlay at once.
- Limited width (added 2026-10-13): in the Dynamic Island in landscape, fit compact and minimal content in a 28 pt circle; use an abbreviation or graphic, or a leading view only.
- Locations: iPhone and iPad Lock Screen, Home Screen, Dynamic Island, StandBy; Mac menu bar; Apple Watch Smart Stack; CarPlay Dashboard. Interactive elements are deactivated in CarPlay.
- Medium weight or heavier text. Logo marks without a container; never the whole app icon.
- Dimensions (pt): compact leading or trailing 62.33×36.67 (430×932) or 52.33×36.67 (393×852); minimal 36.67 to 45 wide by 36.67; expanded and Lock Screen height 84 to 160; limited width 28×28. iPad Lock Screen 500 wide (1366×1024) or 425 wide. CarPlay 240×78, 240×100, 170×78.

**Notifications** [justinwetch]: up to four action buttons. Badge only for an unread count. Interruption levels: Passive, Active, Time Sensitive, Critical. Time Sensitive only for things happening now or within an hour. No marketing without explicit permission.

**Always On** [justinwetch]: hide sensitive data such as balances or health data. Keep the layout consistent; show interactive components as unavailable rather than removing them. Ease motion to rest instead of stopping it.

**Home Screen quick actions** [justinwetch]: up to four. Short title stating the result; no app name. SF Symbol preferred; no emoji. [kemiljk-native]: four slots shared by static and dynamic actions; a static action can fire while signed out, so check state.

**App Shortcuts** [justinwetch]: up to 10 per app. Available right after install. Title case for App Shortcuts, with "Shortcuts" plural. Order by importance. macOS supports App Intents actions but not App Shortcuts. [kemiljk-native]: a good intent is self-contained, works without opening the app, and does one thing.

**Snippets** [justinwetch]: custom view maximum height 400 pt. Confirmation: Cancel plus a primary action; result: Done. Label the primary action descriptively ("Order", not "OK"); default is Continue.

**Action button** [justinwetch]: labels verb first, present tense, title case, 3 words max ("Start Race"). On Apple Watch, later presses add to the primary action rather than stopping it.

**Controls** [justinwetch]: quick access from Control Center, the Lock Screen and the Action button.

**Complications** [justinwetch]: support all families when possible; a different deep link per complication. Line widths generally 2 pt or greater. Rectangular large images get a 4 pt corner radius. Keep sensitive data off Always On faces.

**Top Shelf (tvOS)** [justinwetch]: feature new content; no ads or prices. Static fallback 2320×720 pt (4640×1440 px @2x). Scrolling inset banner: three to eight images.

**Lockups (tvOS)** [justinwetch]: leave room for the focused lockup to expand; consistent sizes in a row.

**Live-viewing apps** [justinwetch]: live content in the first tab when possible; consistent action order such as Watch, Start Over, Record, Favorite.

**Activity views** [justinwetch]: open with the Share button. Custom icon centered in about 70×70 px. Custom titles are a verb or short verb phrase.

**Collaboration and sharing** [justinwetch]: show the Collaboration button as soon as sharing starts. Short permission summaries such as "Only invited people can edit".

**Offering help** [justinwetch]: tips are one or two sentences, for features done in a few steps (more than three actions is too complex); with several tips, a cadence such as once every 24 hours. macOS and visionOS tooltips: describe only the control, start with a verb, at most 60 to 75 characters, sentence case, no final period.

**Ratings and reviews** [justinwetch]: ask only after demonstrated engagement, never on first launch or in onboarding; at least 1 to 2 weeks between requests. The system prompt shows at most 3 times per app in 365 days.

**Multitasking** [justinwetch]: save and restore context. Pause audio that needs attention on switch-away. iPadOS windowed apps adapt to every window size.

## 3. privacy, accounts and payments

**Privacy** [justinwetch]: purpose strings are sentence case, brief, specific, and end with a period. A pre-alert has one button, Continue or Next, never Allow. Passkeys preferred.

**Managing accounts** [justinwetch]: ask for an account only if core features need it; delay sign-in as long as possible. Name the method ("Sign In with Face ID"). If an app lets people create an account, it must let them delete it in the app or through a direct link.

**Sign in with Apple** [justinwetch]: titles Sign in with Apple, Sign up with Apple, Continue with Apple. Minimum 140×30 pt, margin at least 1/10 of button height. Custom title size is 43% of button height (44 pt button: 19 pt title; 56 pt: 24 pt). Respect a private relay address.

**Entering data** [justinwetch]: don't ask for data the system already has; never prepopulate a password; offer choices over typing.

**Apple Pay** [justinwetch]: use Apple's button API only; no custom designs. Minimum size 100×30 pt (plain Apple Pay) or 140×30 pt (typed buttons), margins 1/10 of height. Place it right of Add to Cart side by side, above it when stacked. The mark may change only in height, clear space 1/10 of its height. "Apple Pay" is two words, never translated. Error messages are noun phrases, sentence case, no ending punctuation, 128 characters or fewer. Donations: predefined amounts such as $25, $50, $100 plus Other Amount. Website icon 60×60 pt.

**In-App Purchase** [justinwetch; dickwu hig/apple-in-app-purchase.md, Apple change 2026-09-17]: show the total billing price for every item. Use the system confirmation sheet unchanged. Family Sharing reaches up to five more family members. Subscription sign-up screens link Terms of Service and Privacy Policy and show name, duration, localized total, and restore. Keep cancellation easy to find. Custom offer codes are alphanumeric ASCII only.

**Tap to Pay on iPhone** [justinwetch]: label "Tap to Pay on iPhone", or "Tap to Pay" when space is tight; never the Apple logo.

**Wallet** [justinwetch]: get permission before deleting passes; change messages only for time-critical updates. Order images 300×300 px, nontransparent.

**ID Verifier** [justinwetch]: ask only for the data needed; for a minimum age, request an age threshold.

## 4. input, media and frameworks

**Drag and drop** [justinwetch]: same container moves, a different container or another app copies. The drag image appears after about three points of movement. Holding Option at the drop copies a same-container drag. Offer an alternative to every drag.

**Undo and redo** [justinwetch]: describe the result; undo back to a logical boundary. macOS: Edit menu, Command-Z and Shift-Command-Z.

**Apple Pencil and Scribble** [justinwetch]: mark immediately on contact; hover previews but never starts an action. [kemiljk-native]: respond the instant the Pencil touches; in compact width the docked tool picker lacks undo and redo, so supply them in a bar.

**VoiceOver** [justinwetch]: label key elements and meaningful images; hide decorative images; use headings; group and order elements; announce layout changes.

**Inclusion** [justinwetch]: address people as "you" and "your"; keep "we" and "our" for the software or company; gender-neutral language.

**Right to left** [justinwetch]: never reverse the digits inside a number; flip progress and back/next controls; never flip logos or checkmarks; increase RTL text by about 2 points beside uppercase Latin.

**Charts** [justinwetch]: data is the most prominent element; don't rely on color alone; never require interaction to reveal critical information. Axis labels: avoid ambiguous formats ("June 6", not "6/6").

**Playing video** [justinwetch]: always supply the original aspect ratio. Space toggles play/pause. If loading takes more than two seconds, a black screen with a centered spinner. watchOS clips preferably 30 seconds or less.

**Playing audio** [justinwetch]: the system volume governs output; disconnecting headphones pauses playback. watchOS: 64 kbps HE-AAC recommended.

**AirPlay** [justinwetch]: one word, uppercase A and P. Don't put the AirPlay icon or name in custom buttons.

**Game controls** [justinwetch]: touch controls at least 44×44 pt for frequent actions, 28×28 pt for less important ones. Offer alternatives to physical controllers.

**Designing for games** [justinwetch]: keep the initial download to 30 minutes or less. Uses the same text and button size table as foundations.md.

**Game Center** [justinwetch]: challenges take 1 to 5 minutes. Party codes are typically eight characters.

**CarPlay** [justinwetch]: common display sizes 800×480, 960×540, 1280×720, 1920×720 px. App icon 120×120 px @2x, 180×180 px @3x; no black icon background. Report errors on the CarPlay screen, not the iPhone.

**Mac Catalyst** [justinwetch]: the iPad idiom scales views and text to 77% (17 pt becomes 13 pt); the Mac idiom renders at 100%. Consider a sidebar instead of a tab bar.

**App Clips** [justinwetch]: no splash screens; no ads; card image 1800×1200 px; title max 30 characters, subtitle max 56. Notifications up to 8 hours after launch. Code minimums: printed 3/4 in (1.9 cm), digital 256×256 px.

**Augmented reality** [justinwetch]: update scenes 60 times per second. Detection works best with 100 or fewer reference images. Clear space around the AR glyph or badge is 10% of its height.

**Maps** [justinwetch]: pad the Apple logo and legal link 7 pt at the sides and 10 pt above and below; they aren't shown on maps under 200×100 px. Marker strings two to three characters. watchOS maps allow up to five annotations. [kemiljk-native]: never cover the attribution or legal link.

**Generative AI and machine learning** [justinwetch]: tell people where AI is used; never present AI output as human-authored. Put Edit, Undo, Retry near generated content. Show loading for slow generation. Ask permission before using personal data. Machine learning: feedback is voluntary; describe each option's consequence ("Suggest less pop music").

**HealthKit, Activity rings** [justinwetch]: rings only for Move, Exercise and Stand, one person, black background, never recolored. Ring label colors RGB: Move 250, 17, 79; Exercise 166, 255, 0; Stand 0, 255, 246. Call the app "Apple Health", not "HealthKit", in user-facing copy.

**File management** [justinwetch]: autosave while editing and on close or switch. New documents start "Untitled". With autosave off, a dot on the close button marks unsaved changes.

**Smaller components** [justinwetch]: tab views avoid more than six tabs; page controls get hard to count past about 10 dots; outline view column headings are nouns in title case; status bars prefer the blurred scroll-edge effect; full screen on Mac is Control-Command-F.

## 5. system integration notes (kemiljk)

[kemiljk-native, ios-system-integration, widgets heading to end]:
- Widgets: handle signed out, then empty, then layout by family. Reload only the kind that changed. Interactivity is limited to buttons and toggles backed by App Intents. Share data through an App Group.
- App Intents: build core actions once and reuse them from the app, widgets and Siri. Register dependencies in every target that runs the intent.
- Spotlight: always set a display name; supply thumbnails including a dark variant; update the index on edit and delete on removal.
- Share extensions: one per app; replace the catch-all activation rule before shipping; complete or cancel on every path.
- Deep links: universal links for anything shared outside the app; treat every incoming URL as hostile; never expose a destructive action through a URL.
- Handoff: keep the payload small and version it.
- CloudKit: sync is scheduled by the system, so don't promise it is instant; queue deletions explicitly; deploy the schema to production before release; sync is not a backup, so still offer export.
- Printing: declare the Print command so Command-P works. AirDrop comes with the share sheet; don't exclude it.
- Media: the system photo picker needs no library permission. A Live Photo shown as a still is a defect.
- On-device intelligence: prefer on-device processing; translate machine identifiers into readable text.

## 6. design heritage (dickwu)

[dickwu, heritage.md]: summarized from Apple's archived guidelines, 1980 to 2014. Current HIG pages win over any historical rule.
- Principles that run through the editions: metaphors and mental models; direct manipulation; see-and-point (explicit and implied actions); consistency; WYSIWYG and discoverability; user control; feedback; forgiveness; perceived stability; aesthetic integrity; modelessness; knowing your audience; deference, clarity and depth (2013 to 2014).
- Consistency check, four questions: with the platform; within itself; with earlier versions; with people's expectations.
- Rules of thumb: frequent alerts mean a design problem; dim unavailable commands, don't hide them; if in doubt, don't act for the user; design for the 80 percent; start instantly and restore state; always be prepared to stop; balance input against payoff; give a logical path; a metaphor suggests, it doesn't limit; keyboard shortcuts need a visible equivalent.
- Superseded: physical textures and bevels; important controls at the top on iOS; mouse as primary input; alerts as the standard warning; hiding the file system; launch images that mimic the first screen; one look per era.
- Retro designs: borrow the era's identity, keep current behavior, and keep the modern floor (text scaling, 4.5:1 contrast, 44 pt touch targets on mobile, dark mode, reduced motion, screen reader labels).

## 7. code audit (dickwu)

[dickwu, code-audit.md]: for reviewing source code rather than screens.
- Web pages an app opens (sign-in, checkout) count as part of the app for App Review.
- A search match is a lead, not a finding; open the file and confirm. Add path:line to each finding; mark unrun inferences unverified.
- Apple Pay: recreated buttons or marks, icon-library glyphs, altered marks, hidden or greyed buttons, and misspelled or translated names are Critical because they block release. Use Apple's button APIs and artwork.
- Liquid Glass in code: glass on list rows, cards or backgrounds is glass in the content layer; nested glass without a container; opaque backgrounds under bars; hand-built bars; UIDesignRequiresCompatibility YES flagged High on 27-or-later SDKs; custom glass without a Reduce Transparency branch.
- iPhone Duo in code: fixed widths, UIScreen.main, layout by device idiom, custom bars that won't move to the side, fixed spacers between toolbar items, symbol-only toolbar items, app-owned ellipsis menus, odd column counts near the fold.

## 8. Portuguese copy (dickwu)

[dickwu, pt-br-copy.md]: read in full. Most of it repeats general writing rules already here: start labels with a verb, name the destination instead of "click here", one term per action across the product, error messages say what happened and what to do without blame, a placeholder is not a label, keep sentences short. Those are already covered by Writing [justinwetch] in macos.md. The Portuguese-specific parts (sentence case for Portuguese labels, a table of suggested Portuguese labels) were not added, since Jose's work is in English.
