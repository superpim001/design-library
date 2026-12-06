# web on a phone (checklist)

use before any phone-facing build or critique: iron log, the recipe site, any future web app. mark each item pass, fail, or 'needs a real device'. a desktop browser with a phone-sized window is not a phone, so anything only a phone can show gets that label, not a pass.

(jose yes 2026-12-02 via MOMO, bookmark #55, item 4; height units and extra phone tells jose yes 2026-12-02 via MOMO after the item 10 re-read; low priority, do it before the next phone-facing build)

order:

1. drawers and sheets: use a trusted library for them. which one is the builder's call, not mine.
2. the gesture: track the finger 1:1, dismiss on distance or on velocity, and mark tappable children so a tap doesn't start a drag.
3. the phone tells:
   - hover styles gated by `(hover: hover) and (pointer: fine)`, so a tap doesn't leave a stuck hover.
   - no gray tap flash.
   - heights: dvh for app shells and full-screen sheets, svh for heroes and page sections.
   - inputs at 16 px or more, so the page doesn't zoom in on focus.
   - never disable zoom (`user-scalable=no` and `maximum-scale=1` are out; fix the input size instead).
   - laggy taps: give feedback on pointer-down and set `touch-action: manipulation`.
   - overscroll: `overscroll-behavior: none` on the root, and contain inner scrollers so a pull doesn't refresh the page.
   - `user-select: none` on controls only, never on the body, so a long press doesn't select button text.
   - one `theme-color` per color scheme.
   - content clear of the notch and the home indicator.
4. smoothness with a long list.
5. reduced motion means gentler, not zero.

gesture words match the phone gesture scene in /home/box/agent-data/workflows/code-motion-film/reference.md "Motion craft".

source: emil kowalski UI skills pack, https://github.com/emilkowalski/skills commit f2a50de (MIT), skills: mobile-native (phone tells), fix-layout-shift (svh for heroes and page sections, so a dvh height does not recompute mid-scroll), and its docs at https://aiforui.dev/skills (catalog dated 2026-12-01), written in our own words.
