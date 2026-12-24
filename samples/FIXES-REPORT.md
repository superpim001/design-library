# Bookmark #60 samples: fixes for the 6 known issues

Date: Tue Dec 22, 2026 (ET)
Ask: Jose, 12:15 PM ET, via MOMO: "have Athena fix the known issues on the #60 samples", then "Yeah have her fix it and then let's put it in her arsenal".
Scope: the 6 issues listed in /workspace/notes/athena/bm60-try/REPORT.md section 7, on the two #60 samples only. The originals are untouched. The fixed versions sit beside them in idea1/fixed/ and idea2/fixed/. Nothing went into the design library, skills or GitHub, because MOMO is still confirming what "arsenal" means.

## Summary

| # | item | result |
|---|---|---|
| 1 | idea 1: key letters and strip finger numbers small at phone size | FIXED |
| 2 | idea 1: scrub mp4 was 1280x938, not 16:9 | FIXED, now 1280x720 |
| 3 | idea 1 making-of: ending was a 16:9 band with empty space above and below | FIXED |
| 4 | idea 2: no cutaway, top plate can't separate | NOT FIXED, can't be done without faking it (model limit, details below) |
| 5 | idea 2: state-swap-check.py said "FAIL not-a-blend" | RESOLVED as a sampling mistake. The crossfade is real. Visual unchanged |
| 6 | idea 2 making-of: faint rectangle edge from the still's background | FIXED |

Originals check: sha256 of all 1394 files that were in bm60-try before this round (fixes-compare/before-originals.sha256) re-checked with 1394 OK and 0 changed.

## Item 1: idea 1 labels at phone size

- What was wrong: in the 1280x720 flipbook frames the note letter printed at the bottom of each white key was 20 px (28 px on the lit key), and the small finger number under each note in the bottom strip was 13 px. At 430 px wide that is about 6.7 px and 4.4 px, too small to read comfortably.
- What changed (idea1/fixed/frame.html, 2 lines):
  - key letters: 20 -> 34 px, weight 500 -> 600; lit key 28 -> 38 px, weight 700. Same baseline, same colours.
  - strip finger numbers: 13 -> 22 px, moved 3 px down (y+22 -> y+25) so they stay inside the current-note box and clear of the note letter above.
  - Nothing else in frame.html changed. All 60 frames were re-rendered from the fixed page into idea1/fixed/frames/.
- Isolation check: for every one of the 60 frames I compared the fixed frame with the original. Every changed pixel is inside the key-letter band (y 440..502) or the strip finger band (y 652..682). 0 changed pixels outside those bands.
- Before: idea1/frames/frame-17.png (and the other 59 originals)
- After: idea1/fixed/frames/frame-17.png (60 fixed frames)
- Comparison: fixes-compare/item1-labels-phone.jpg (frame 17 at 430 px, before and after, with 2x zooms of the key letters and the strip)
- Phone proof: idea1/fixed/phone-430.jpg (frames 01, 17, 33, 60 at 430 px), idea1/fixed/phone-430-viewer.jpg (viewer at 430 px)
- Contact sheet: idea1/fixed/contact-sheet.png (12 frames)
- My look: PASS. At 430 px the key letters and the finger numbers are clearly readable. The letters stay inside their keys, clear of the black keys, the lit-key dot and the small C4/C5 marks. The finger numbers stay inside the strip cells and inside the black current-note box. The layout and its character are the same.

## Item 2: idea 1 scrub video to 16:9

- What was wrong: idea1/ode-to-joy-flipbook-scrub.mp4 was 1280x938, because it recorded the viewer page with its header, slider and help text.
- What changed: I recorded the same viewer (idea1/fixed/index.html, unchanged copy, loading the fixed frames) with the same scrub timeline: hold, forward 1 -> 60, back 60 -> 1, forward 1 -> 60, hold. The frame map is identical to the original (same 495 frames, same flipbook frame per video frame). Method: I fitted the viewer into 16:9 by scaling. Each 1280x938 capture was scaled to 982x720 and placed in the centre of a 1280x720 frame, with the side margins filled with the page's own background colour (#f1ece2, sampled from the capture corners). I did not record at a 16:9 viewport, because at 1280 wide the viewer is 938 tall. No 16:9 viewport can fit the whole viewer without shrinking or rearranging it, and that would change the layout.
- Side margins: 149 px each side, same colour as the page, so they read as page margin, not as empty bands.
- Before: idea1/ode-to-joy-flipbook-scrub.mp4 (1280x938, 16.5 s)
- After: idea1/fixed/ode-to-joy-flipbook-scrub-16x9.mp4 (1280x720, 16.5 s, 30 fps, 495 frames, silent)
- Contact sheet: idea1/fixed/scrub-contact-sheet.png (12 moments labelled with video time and flipbook frame)
- Comparison: fixes-compare/item2-scrub-16x9-phone.jpg (8.5 s, before and after)
- My look: PASS. The video is 16:9. It shows the scrub forward, back and forward again, with the "frame NN / 60" counter in the picture and in the readout, and the slider following. The whole viewer is visible, nothing is cut off. The after video also carries the bigger labels from item 1.

## Item 3: idea 1 making-of ending

- What was wrong: from 12.6 s to the end, the replay covered the vertical drawing with the finished frame 17 shown as a 16:9 band (720x405) in the 720x1280 frame, with empty space above and below.
- How idea 2 was fixed earlier: its making-of sets the ending swap to off ("end holds the finished making-of sheet (no letterboxed ending)"), so the finished vertical sheet stays on screen. I looked at its ending first and used the same fix.
- What changed (idea1/fixed/making-of.html, 1 line): the ending swap is off, so the finished vertical drawing (titles, pills, keyboard, hand, note strip) stays and holds to the end, filling the 9:16 frame.
- Isolation check: frames at 2, 6 and 9 s are pixel-identical to the original making-of. Only the ending changed.
- Before: idea1/making-of.mp4 (14.0 s, 720x1280)
- After: idea1/fixed/making-of.mp4 (14.0 s, 720x1280, 200 KB), with making-of-contact.png, making-of-poster.png and phone-430-making-of.jpg
- Comparison: fixes-compare/item3-making-of-ending-phone.jpg (before at 13.5 s, after at 13.5 s, idea 2 ending as reference)
- My look: PASS. The ending holds the finished vertical drawing and there is no 16:9 band. There is still open paper between the keyboard and the hand, the same spacing the drawing had while it was being drawn. It is not an empty band from a letterbox.
- Side effect: the old ending caption "finished frame 17 / 60 · bar 2 · G · finger 5 · from the 60-frame flipbook" went away with the letterboxed ending, the same way the idea 2 fix did. The counter pill in the drawing still reads "frame 17 / 60".

## Item 4: idea 2 cutaway and separating top plate

- What was wrong: the explainer has no cutaway beat, and the top plate cannot lift off the body, because the body is one mesh.
- Inspection of idea2/streamdeck.glb (saved in idea2/fixed/checks/item4/glb-inspection.txt):
  - 64 nodes, 48 meshes. Top-level parts: body, keygrp_00 .. keygrp_14 (15 key groups with icons), stand.
  - The body is one mesh with one primitive and one material.
  - Body: 1978 vertices, 2198 triangles, 1 connected component (vertices welded by position). So the body holds no loose piece that could be split off by connectivity.
  - Body: 0 boundary edges and 0 non-manifold edges, so it is a closed surface.
  - Enclosed volume 163,258 mm3 against a bounding box of 118 x 84 x 17 = 168,504 mm3. A hollow shell would enclose far less, so the body is solid inside.
  - Vertex heights: 0, 15.8, 16.0, 16.11, 16.4, 16.65, 16.84, 16.96, 17.0 mm. That matches the Sand3D source (/workspace/notes/athena/sand3d-test/streamdeck.py): an extruded solid block, a top fillet, and 15 pockets 1.0 mm deep that the keys sit in.
- Conclusion: there is no separate top plate and no interior. A clipping plane would only show a solid cut face, and splitting off a "top plate" would mean inventing a seam and new cut faces that the model does not have. Either one would be faked, so I did neither. Blocker: the body was modelled as one solid extrusion with no shell, no cavity and no separate plate. A real cutaway or a lifting plate needs the model rebuilt in Sand3D as separate parts (for example a hollow lower housing plus a separate top plate). That is a new model, not a split of this one, and I did not do it without a yes.
- What changed: nothing. idea2/fixed/streamdeck.glb is byte-identical to the original and to the Sand3D test copy (sha256 a2c70b8f...). idea2/fixed/index.html is an unchanged copy of idea2/index.html. The on-screen note "CUTAWAY: NOT POSSIBLE · body is one solid mesh, no separate top shell." is still true, so it stays.
- Before: idea2/stills/exploded.png
- After: unchanged, same still
- Comparison: fixes-compare/item4-cutaway-phone.jpg (exploded still, plus the inspection card)
- My look: NOT FIXED (model limit). Reported, not faked.

## Item 5: state-swap-check.py "FAIL not-a-blend"

- What was wrong: the earlier run reported "FAIL not-a-blend" on the state words, although the frames show them crossfading.
- Cause: sampling, not the script and not the visual. The check takes the first frame of the folder as state A and the last frame as state B. The explainer starts on "01 ASSEMBLED" and ends back on "01 ASSEMBLED", so A and B are the same state. Inside the state box, the first and last frames differ only by small encoding noise (|B-A| rms 1.6, max 47 on a few pixels). The projection then treats the long exploded hold as "in-between" with residuals far above the 0.35 limit (for example residual 8.3), and the real crossfade frames get a values around 0.2 with residual about 0.4. So the check fails for a clip that returns to its start state.
- Evidence (idea2/fixed/checks/item5/state-swap-runs.txt), with frames decoded from idea2/renders/streamdeck-explainer.mp4:
  - A. Whole clip, frames 0..329, box 40,430,220,90: FAIL not-a-blend (reproduces the earlier result).
  - B. Separating window, source frames 36..132 (1.20..4.40 s), "01 ASSEMBLED" row box 48,435,202,24: PASS crossfade, 7 in-between frames, blend a = 0.123, 0.261, 0.393, 0.529, 0.661, 0.798, 0.929, residuals 0.008..0.021.
  - C. Same window, "02 EXPLODED" row box 48,465,202,24: PASS crossfade, 7 in-between frames, residuals 0.010..0.017.
  - D. Reassembling window, source frames 240..329 (8.00..10.97 s), "02 EXPLODED" row: PASS crossfade, 7 in-between frames.
  - E. Same window, "01 ASSEMBLED" row: PASS crossfade, 7 in-between frames.
  - Per-frame blend of the "01 ASSEMBLED" row from 1.333 s to 1.700 s: 0, 0, 0, 0.123, 0.261, 0.393, 0.529, 0.661, 0.798, 0.929, 1, 1.
- The small status words "separating…" and "reassembling…" fade in and back out, so they end where they started (no word). The A/B check cannot pass them for the same reason. Measured word strength instead (idea2/fixed/checks/item5/word-strength.txt):
  - "separating…" fade in, 1.433..1.633 s: 0.139, 0.270, 0.398, 0.535, 0.667, 0.798, 0.930 (7 in-between frames). Fade out, 3.967..4.167 s: 0.976, 0.827, 0.702, 0.561, 0.419, 0.284, 0.129.
  - "reassembling…" fade in, 8.233..8.433 s: 0.138, 0.270, 0.402, 0.542, 0.665, 0.800, 0.934. Fade out, 10.000..10.167 s: 0.824, 0.701, 0.561, 0.420, 0.291, 0.126.
- What changed: nothing in the visual or the shared check script. The fix is how the check is run: on each transition window, from one state to the other, instead of on the whole clip.
- Comparison: fixes-compare/item5-state-crossfade-phone.jpg (state rows at frames 42..50, plus the check runs)
- My look: PASS. The state rows and the status words crossfade through 7 in-between frames each. The earlier FAIL came from running the check across a clip that starts and ends on the same state.

## Item 6: idea 2 making-of rectangle edge

- What was wrong: the making-of wiped in stills/assembled.png and checks/index-exploded-nolabels.png. Those stills carry the explainer's radial gradient background, which is darker toward the edges than the making-of sheet paper (#e8e2d6, rgb 232,226,214). So each still showed as a faint rectangle.
- What changed:
  - I rendered background plates from idea2/fixed/index.html with every model mesh hidden (checks/bg-assembled.png at 0.5 s, checks/bg-exploded.png at 4.1 s). The re-render of the stills matches the saved stills everywhere except the state boxes on the left, which are outside the making-of crop.
  - I keyed each still against its plate: pixels that match the plate become transparent, and everything that differs (deck, stand, keys, shadows) keeps its own pixels. Saved as idea2/fixed/stills/assembled-keyed.png and idea2/fixed/stills/exploded-keyed.png.
  - idea2/fixed/making-of.html: 2 lines, the two still paths now point to the keyed stills. Crop, placement, wipe timing and labels are unchanged.
- Edge measurement at 13.5 s: before, the panel inside edge read rgb 231,222,209 on the left and 223,214,199 on the right, against sheet 232,226,214. After, the same points read 232,226,214, the same as the sheet.
- Before: idea2/making-of.mp4 (14.0 s, 720x1280)
- After: idea2/fixed/making-of.mp4 (14.0 s, 720x1280, 234 KB), with making-of-contact.png, making-of-poster.png and phone-430-making-of.jpg
- Comparison: fixes-compare/item6-making-of-edge-phone.jpg (13.5 s before and after) and fixes-compare/item6-corners-zoom-phone.jpg (the 8 panel corners, contrast boosted so the faint edge shows)
- My look: PASS. The rectangle edges are gone in the full frames, the contact sheet and the boosted corner crops. The deck, stand, keys and shadows look the same as before, and the leaders and label chips are unchanged.

## Files

Fixed idea 1 (/workspace/notes/athena/bm60-try/idea1/fixed/):
- frame.html, frames/frame-01.png .. frame-60.png, index.html (unchanged copy), frames-original/ (copy of the original frames)
- contact-sheet.png, phone-430.jpg, phone-430-viewer.jpg
- ode-to-joy-flipbook-scrub-16x9.mp4, scrub-contact-sheet.png
- making-of.html, making-of.mp4, making-of-contact.png, making-of-poster.png, phone-430-making-of.jpg
- checks/ (capture frames, scrub frames, comparison drafts, viewer test output)

Fixed idea 2 (/workspace/notes/athena/bm60-try/idea2/fixed/):
- index.html, streamdeck.glb, streamdeck.glb.js, vendor/, stills/ (unchanged copies; the explainer itself did not change, see item 4)
- stills/assembled-keyed.png, stills/exploded-keyed.png
- making-of.html, making-of.mp4, making-of-contact.png, making-of-poster.png, phone-430-making-of.jpg
- checks/item4/glb-inspection.txt, checks/item5/state-swap-runs.txt, checks/item5/word-strength.txt, checks/bg-*.png, checks/keyed*.png

Comparisons (/workspace/notes/athena/bm60-try/fixes-compare/), all 430 px wide jpgs under 5 MB:
- item1-labels-phone.jpg
- item2-scrub-16x9-phone.jpg
- item3-making-of-ending-phone.jpg
- item4-cutaway-phone.jpg
- item5-state-crossfade-phone.jpg
- item6-making-of-edge-phone.jpg
- item6-corners-zoom-phone.jpg

## Checks run

- I opened every final render, contact sheet, phone jpg and comparison image listed above.
- Frame-jump check at 0.1 s steps: idea 1 fixed making-of, no jump candidates. Idea 2 fixed making-of, no jump candidates. The 16:9 scrub flags many candidates, which are the intended flipbook steps (each step swaps to the next drawn frame, and sampled neighbours are holds). The same stepping is in the original scrub.
- Blank-frame gate: lowest YAVG 188.9 (idea 1 making-of), 207.9 (idea 2 making-of), 204.2 (scrub). No blank frames.
- Viewer test on idea1/fixed/index.html: slider, arrows, Shift+arrows, buttons, wheel, Home/End and clamps all behave as before. No page errors, no external requests.
- state-swap-check.py: run as described in item 5.

## Other issues noticed, not fixed

- Idea 1: the small "C4" / "C5" marks on the keys, the "BAR n" labels, and "small number = finger" are still small at phone size. They were not in the fix list.
- Idea 1 making-of: the drawn key letters and strip finger numbers in the replay are still the old small sizes. The replay is its own drawing, and item 1 only covered the flipbook frames.
- Idea 1 making-of: the old ending caption is gone with the letterboxed ending (see item 3).
- Idea 1 phone viewer: at 430 px the whole 1280 frame is scaled into about 410 px, so labels there are smaller than in the full-frame phone jpg.
- Idea 2 making-of: it still covers the sheet being drawn, not the 3D model being built. That was noted before and is not one of the 6 items.

## Done checklist (/home/box/shared/done-checklists/athena.md)

1. reference named and the piece visibly follows it: PASS. Idea 1 still follows bookmark #60 video 5 (counter and playhead). Idea 2 still follows the engine bench sheet. The fixes did not change the references.
2. contact sheet checked: PASS. idea1/fixed/contact-sheet.png, scrub-contact-sheet.png, both fixed making-of contact sheets, checked by me.
3. matches the plan Jose approved: PASS for items 1, 2, 3, 5 and 6. Item 4 is not fixed because the model does not allow it without faking, so this item is a partial: the approved fix could not be made honestly.
4. rendered locally (headless chrome + ffmpeg), no cloud or paid generator: PASS.
5. known issues listed, not fixed unasked: PASS. Only the 6 listed items were touched. Other issues are listed above.
6. the result went out as a message to jose, not plain text only: NOT YET. This report goes back to the parent, which sends it on.
7. article with visual examples kept in the design library: NOT APPLICABLE. Design-library writes were not allowed this round.

Because item 4 could not be fixed, the round is not fully done on all 6. Five are fixed or resolved, and item 4 is reported with its blocker.

Delete line: none
Tool requests: none
