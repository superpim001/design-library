---
name: app-motion
description: >-
  Use this when reviewing, mocking or specifying motion inside an app screen
  (buttons, sheets, popovers, page changes, app intros): apply the house rules,
  run motion-lint on the code, and replay the motion at a tenth of the speed
  before calling it done.
---
# app motion house rules

Covers ui-skills idea 9. Approved by Jose ("Yes, all three", relayed by MOMO 2026-12-16).

It sits on top of the approved motion frequency tiers, curve choice and motion handoff table in rules.md and piano-coach-ui.md. Those stay as written.

## rules
1. how often it's seen decides if it moves (the frequency tiers). keyboard actions and data being read don't move.
2. ease-out for things entering or leaving. never ease-in on app ui.
3. under 300 ms. modals, drawers, sheets and toasts may go longer; say why.
4. never grow from scale(0). start at 0.9-0.95 with opacity. popovers grow from their trigger.
5. pressed buttons scale to 0.96.
6. one entrance per container. exits go together and are shorter than entrances.
7. name the properties: transform and opacity only, never `transition: all`, no width / height / top / left.
8. motion people trigger fast (toggles, toasts, drags) can be interrupted mid-way.
9. reduced motion gets a short cross-fade, not a global switch-off.
10. before done: replay at a tenth of the speed and look for jumps, double moves and late starts.
11. the locked Piano Coach look (cascade, strike line, early/late/good text) is the product: list it as "locked, kept", don't "fix" it.

## named exception to the 300 ms rule
the Piano Coach early/late/good feedback pop (850 ms) is part of the locked practice look and is exempt from the 300 ms rule (Jose approved, "Yes, all three", relayed by MOMO 2026-12-16). the pop lives in practice/[id]/page.tsx:418 and CascadeView.tsx:376. 21-motion-lint.py still reports it, so read that hit as this exception and don't propose shortening it.

## checks (superpim001/athena-rule-checks, folder ui/, merged in PR #3 at 62317bc)
- `python3 ui/21-motion-lint.py <src or mock folder>`: transition-all, over 300 ms, ease-in, scale(0) block; layout properties are notes.
- existing: /home/box/shared/skills-library/ui-motion-checks (motion-tells-scan, state-swap, radii, technique captions).
- tenth-speed replay: render with code-motion-film-tools at 10x the duration and check the contact sheet.

## not taken
stagger rules from raphaelsalaja/motion (30 ms stagger) and the other stagger sources flagged in the review.

Sources (ui-skills.com review 2026-12-16, Jose: "All 13 (skip decks)"), written in our own words:
https://www.ui-skills.com/skills/emilkowalski/review-animations, https://www.ui-skills.com/skills/emilkowalski/choreograph, https://www.ui-skills.com/skills/kemiljk/dxe-ui-motion-polish, https://www.ui-skills.com/skills/jakubkrehel/better-motion, https://www.ui-skills.com/skills/rossark0/rossark-motion-skill
