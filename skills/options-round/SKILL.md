---
name: options-round
description: >-
  Use this when Jose needs to pick a direction (a mockup, screen, logo, poster
  or motion piece) or hands over a reference site, image or video to learn from:
  build 3-5 truly different options behind a live picker, or turn the reference
  into a taste canvas first.
---
# options round

Covers ui-skills ideas 4 and 5. Approved by Jose ("Yes, all three", relayed by MOMO 2026-12-16).

It builds on what's already approved: always mock, the worst-case data pass, the three-variant format in piano-coach-ui.md, and 08-options-check.py in athena-rule-checks.

## options behind a live picker (idea 4)
- make 3-5 options. each one changes a named axis and says which: hierarchy, layout, density, interaction or expression. two options that change the same axis the same way count as one.
- use the same real data in every option, clean and worst-case.
- show one at a time, full size, with switcher keys 1-5 and a replay button when it moves. name the pick in the url or file name so Jose can send it back.
- after his pick, merge the best parts of the others only if he asks.
- show on his phone width first. the canvas is the main view, and images are proof.
- check: `python3 08-options-check.py` (fewer than 3 variants blocks).
- don't take design-lab's end step that deletes temp files.

## extract-taste canvas (idea 5)
turn one reference into a canvas with:
1. palette with hex codes (sampled, not guessed)
2. fonts by name, or "not named" if you can't tell
3. type scale actually used (px)
4. the signature moment: the one thing that makes it feel like itself
5. 3-6 numbered rules to copy, each with a crop as proof
6. the source link

it goes in the design library only after Jose says yes.

Sources (ui-skills.com review 2026-12-16, Jose: "All 13 (skip decks)"), written in our own words:
https://www.ui-skills.com/skills/emilkowalski/prototype, https://www.ui-skills.com/skills/0xdesign/design-lab, https://www.ui-skills.com/skills/ibelick/extract-taste
