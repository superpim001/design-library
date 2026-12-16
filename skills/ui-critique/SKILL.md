---
name: ui-critique
description: >-
  Use this when Jose asks what's wrong with, or how to improve, a screen in any
  of his apps or sites (Piano Coach, Vox, Apple Music Stream Deck, Churchfront
  portal, dashboards): run the checks, then write a short change / leave-alone
  list where every finding has proof from the real screen.
---
# ui critique

Covers ui-skills ideas 1, 2, 3, 6, 7, 8. Approved by Jose ("Yes, all three", relayed by MOMO 2026-12-16).

This skill sets the order of work and the checklist. The critique writeup already in rules.md and piano-coach-ui.md stays as written: ship line, ranked findings, coverage line, seen-in-capture / needs-a-real-device label, worst-case data pass, frequency tiers.

## 1. capture (read only)
- run the app the sanctioned way (Piano Coach: control-app start). never edit app code.
- take screenshots at 390 and 320 wide, plus the widths it's really used at (desktop, TV).

## 2. run the checks (superpim001/athena-rule-checks, folder ui/, merged in PR #3 at 62317bc)
```
node ui/17-contrast-check.mjs <url> --json c.json      # AA: 4.5:1 body, 3:1 large
node ui/18-tap-target-check.mjs <url> --json t.json    # 44x44 px
node ui/19-focus-style-check.mjs <url> --json f.json   # Tab shows focus
node ui/20-overflow-check.mjs <url> --shots dir        # 320 + 390, as loaded and with long strings
node ui/23-type-scale-check.mjs <url>                  # nothing under 12px; size count
python3 ui/21-motion-lint.py <app src>                 # motion house rules (see app-motion)
```
a script fail is a lead, not a verdict: open the capture and confirm the fail before it becomes a finding.

## 3. look with the checklist (idea 1, 3, 6)
- hierarchy: one clear first thing per screen. de-emphasize with colour or size, never with weight under 400.
- spacing and type come from one scale (4/8 spacing; 12 14 16 18 20 24 30 36 48 60 72 type). values picked ad hoc are a finding.
- one accent per view. no gradients or glow as the main affordance. no fake metrics, reviews or testimonials.
- removal test: if taking a thing out keeps the meaning and clears the screen, propose removing it.
- reflex choices (stacked glow, particles, beams, fade-up on everything) are findings even when they look "nice".
- phone: rethink the layout, don't shrink it. no sticky hover, no 100vh (use dvh), respect safe-area insets.
- worst-case data: long names, empty list, one item, 0 and 999,999, 200% text.
- empty states give one clear next action. errors sit next to the action.

## 4. write each finding (idea 2, 7)
`P0-P3 | criterion | where (role + name, or place on screen) | proof (capture path + number) | one fix | label`
- P0 broken or unreachable, P1 hurts most people, P2 polish that shows, P3 nice to have.
- label: verified (script + capture), seen in capture, needs a real device, or needs assistive tech.
- pick the cheapest fix that works, in this order: delete it, use the platform default, reuse what the app has, correct a value, add something new.
- end with "improve first": the one change that helps most. never merge two findings into one.
- leave-alone list: what works and must survive the change.

## 5. one design file per app (idea 8)
keep a short DESIGN.md per app with fonts, colour tokens with hex, type sizes, spacing, radii, and do / don't rules. take the values from the running app (the check JSON has them) and write [TBD] for unknowns. it goes to the builder only with Jose's approved items.

## not taken
installs from the sources (accesslint scan tools, taste-skill Stop hook), stagger rules, and anything that deletes files.

Sources (ui-skills.com review 2026-12-16, Jose: "All 13 (skip decks)"), written in our own words:
https://www.ui-skills.com/playbook, https://www.ui-skills.com/skills/s0xdk/refactoring-ui, https://www.ui-skills.com/skills/jakubkrehel/better-ui, https://www.ui-skills.com/skills/ibelick/baseline-ui, https://www.ui-skills.com/skills/ibelick/improve-ui, https://www.ui-skills.com/skills/jakubkrehel/better-interface, https://www.ui-skills.com/skills/mengto/audit-ai-design-slop, https://www.ui-skills.com/skills/pbakaus/critique, https://www.ui-skills.com/skills/mengto/no-ai-design-slop, https://www.ui-skills.com/skills/nutlope/hallmark, https://www.ui-skills.com/skills/leonxlnx/taste-skill (rules only), https://www.ui-skills.com/skills/emilkowalski/break-ui, https://www.ui-skills.com/skills/mrstev3n/balise-content-test, https://www.ui-skills.com/skills/pbakaus/adapt, https://www.ui-skills.com/skills/emilkowalski/mobile-native, https://www.ui-skills.com/skills/accesslint/accessibility-scan, https://www.ui-skills.com/skills/accesslint/audit-and-fix, https://www.ui-skills.com/skills/pbakaus/audit, https://www.ui-skills.com/design-md
