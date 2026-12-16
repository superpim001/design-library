---
name: clip-captions
description: >-
  Use this when cutting or checking a 9:16 clip for TikTok, Shorts or Reels
  (including paid clipping tests): place captions and on-screen text inside the
  safe band, run caption-safe-zone on the boxes, and check a contact sheet
  before Jose sees it.
---
# short-form captions and safe zones

Covers ui-skills idea 12. Approved by Jose ("Yes, all three", relayed by MOMO 2026-12-16).

It adds to the clipping rules in rules.md (local tools, source notes, cut/keep record, qa critic pass). Those stay.

## rules
1. captions are a layer on top of the film. don't carve out an empty band for them.
2. centre the picture on the true middle of the frame (y = H/2).
3. proposed new band: readable text sits between 13% and 80% of the height.
4. proposed new band: in the lower half, keep text out of the right 140 px (at 1080 wide), where the app buttons are.
5. a big embedded word is rare: at most one on screen at a time, only on a real peak.
6. cut on words, not mid-word.

## safe-zone margins: still open
the margin choice between the old check-safe-areas.mjs margins (11% top, 18% bottom, 12% right) and the new 13-80% band plus the right 140 px lane is still open with Jose. the old margins stay in force until he picks.

## check (superpim001/athena-rule-checks, folder ui/, merged in PR #3 at 62317bc)
`python3 ui/22-caption-safe-zone.py boxes.json` with the caption, text, embed and subject boxes in frame pixels (read them off the render page or a frame). the old check is /workspace/projects/motion/toolchain/scripts/check-safe-areas.mjs. then check the usual contact sheet.

Sources (ui-skills.com review 2026-12-16, Jose: "All 13 (skip decks)"), written in our own words:
https://www.ui-skills.com/skills/heygen-com/captions-overlay, https://www.ui-skills.com/skills/latent-spaces/brag-slim, https://www.ui-skills.com/skills/mengto/html-reel
