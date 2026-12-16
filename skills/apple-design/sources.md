# apple-design references: sources, credits and read coverage

All ui-skills pages were re-fetched on 2026-12-16 (HTTP 200) and matched the earlier copies in /workspace/notes/athena/proposals/2026-12-16-ui-skills/. Copies are in ../sources/. The npx skills add install lines on the ui-skills pages were skipped.

| tag | author / skill | ui-skills page | repository |
|---|---|---|---|
| [justinwetch] | Justin Wetsch, apple-hig: specs and measurements distilled from Apple's HIG | https://www.ui-skills.com/skills/justinwetch/apple-hig | github.com/justinwetch/HIGAgentSkills |
| [dickwu] | dickwu, apple-design: HIG review with severity | https://www.ui-skills.com/skills/dickwu/apple-design | github.com/dickwu/apple-design-skill |
| [emil] | Emil Kowalski, apple-design: fluid motion for the web | https://www.ui-skills.com/skills/emilkowalski/apple-design | github.com/emilkowalski/skills |
| [kemiljk-native] | kemiljk, dxe-apple-native-ui | https://www.ui-skills.com/skills/kemiljk/apple-native-ui (also .../dxe-apple-native-ui) | github.com/kemiljk/skills |
| [wshobson] | wshobson, mobile-ios-design | https://www.ui-skills.com/skills/wshobson/mobile-ios-design | github.com/wshobson/agents |
| [joe-bell] | Joe Bell, apple-web-app | https://www.ui-skills.com/skills/joe-bell/apple-web-app | github.com/joe-bell/skills |
| [kemiljk-aff] | kemiljk, dxe-interface-affordances | https://www.ui-skills.com/skills/kemiljk/interface-affordances | github.com/kemiljk/skills |

Apple's Human Interface Guidelines are the underlying source of the justinwetch and dickwu pages: https://developer.apple.com/design/human-interface-guidelines

## read coverage, per source

Every downloaded page opened without a login, a 404 or a cut-off. Nothing is listed as unreadable.

**[justinwetch]**
- Read in full: the ui-skills page, SKILL.md, README.md, and all 157 pages of references/hig/ (release 2026-09-27, Apple snapshot 2026-09-12).
- The 54 read before this pass: layout, accessibility, typography, color, materials, dark-mode, icons, sf-symbols, app-icons, motion, gestures, playing-haptics, tab-bars, sidebars, toolbars, split-views, windows, designing-for-macos, design-principles, the-menu-bar, menus, context-menus, pointing-devices, keyboards, focus-and-selection, modality, sheets, popovers, alerts, action-sheets, buttons, controls, toggles, segmented-controls, sliders, steppers, pickers, text-fields, search-fields, searching, lists-and-tables, feedback, loading, onboarding, settings, writing, panels, pop-up-buttons, pull-down-buttons, scroll-views, progress-indicators, branding, images, launching.
- The 103 read in this pass: action-button, activity-rings, activity-views, airplay, always-on, app-clips, app-shortcuts, apple-pay, apple-pencil-and-scribble, augmented-reality, boxes, camera-control, carekit, carplay, charting-data, charts, collaboration-and-sharing, collections, color-wells, column-views, combo-boxes, complications, designing-for-games, designing-for-ios, designing-for-ipados, designing-for-iphone-duo, designing-for-tvos, designing-for-visionos, designing-for-watchos, digit-entry-views, digital-crown, disclosure-controls, dock-menus, drag-and-drop, edit-menus, entering-data, eyes, file-management, game-center, game-controls, gauges, generative-ai, going-full-screen, gyro-and-accelerometer, healthkit, home-screen-quick-actions, homekit, icloud, id-verifier, image-views, image-wells, imessage-apps-and-stickers, immersive-experiences, in-app-purchase, inclusion, labels, live-activities, live-photos, live-viewing-apps, lockups, mac-catalyst, machine-learning, managing-accounts, maps, multitasking, nearby-interactions, nfc, notifications, offering-help, ornaments, outline-views, page-controls, path-controls, photo-editing, playing-audio, playing-video, printing, privacy, rating-indicators, ratings-and-reviews, remotes, researchkit, right-to-left, shareplay, shazamkit, sign-in-with-apple, siri, snippets, spatial-layout, status-bars, tab-views, tap-to-pay-on-iphone, text-views, token-fields, top-shelf, undo-and-redo, virtual-keyboards, voiceover, wallet, watch-faces, web-views, widgets, workouts.
- Also read in full in this pass: routing-index.md, process.md, references/duo.md, references/duo-checklist.md.
- Not read: the older distilled/ folder (June baseline, not packaged). Not part of the downloaded page set this draft uses.
- Skipped: the /duo command file and the Python routing helper.

**[dickwu]**
- Read in full: the ui-skills page, SKILL.md, README.md, references/tokens.md, web-build.md, cross-platform.md, hig/liquid-glass.md.
- Read in full in this pass: references/heritage.md, references/code-audit.md, references/hig-lookup.md, references/pt-br-copy.md.
- hig-lookup lists 123 guideline files plus its curated Liquid Glass guide, 124 files in references/hig/. Those pages are Apple's own wording of the same HIG. Three of them changed on Apple's site after justinwetch's 2026-09-12 snapshot, so they were read in full to catch new rules: hig/apple-in-app-purchase.md (2026-09-17; same rules as justinwetch's page), hig/live-activities.md (2026-10-13; adds limited-width layouts, 28 pt circle), hig/widgets.md (2026-10-13; adds Apple HomeView). The other 120 hig/ pages were not read; no rule from them is used here.
- Skipped: dickwu's repository contrast scripts and the pull-hig script named in hig-lookup.

**[emil]**
- Read in full: the ui-skills page and skills/apple-design/SKILL.md (its only file).

**[kemiljk-native]**
- Read in full: the ui-skills page, SKILL.md, ios-design-decisions, ios-accessibility, ios-experience-quality, macos-native-workflows, apple-verification.
- ios-system-integration.md: read in full. The first part, up to the widgets heading, was read earlier; from the widgets heading to the end was read in this pass.

**[wshobson]**
- Read in full: the ui-skills page, SKILL.md, and references hig-patterns, ios-navigation, swiftui-components (mostly SwiftUI code).

**[joe-bell]**
- Read in full: the ui-skills page, SKILL.md, head-and-icons, layout-and-touch, macos-add-to-dock, theme-color-and-status-bar, conformance-checklist.
- Read in full in this pass: install-ux, splash-screens (including its pixel table), ios-26-notes, and ios-devices (the full 22-triple device table the splash page points to).
- Not read in full: overlays-and-keyboard (headings only; its recipes were not read line by line), tailwind-css-v4, maintenance, sources.md. None of these were in this pass's list.

**[kemiljk-aff]**
- Read in full: the ui-skills page and SKILL.md (its only file).
