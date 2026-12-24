---
name: piano-flipbook
description: Use this when a "how to play this piano part" lesson, or any step-by-step lesson, should be a flipbook the viewer steps forward and back with a slider, keys or scroll, with a frame counter.
---
# Piano flipbook (scroll or slider step-through)

DRAFT, not saved as a skill yet. Saving Athena's own skills needs Jose to ask in Athena's own chat.

A lesson drawn as numbered frames by a code page. The viewer's input is the playhead, so they can go forward and back at their own pace. Free and local: HTML/SVG page, headless Chrome, ffmpeg.

Sample (fixed version): `/home/box/shared/design-library/samples/2026-12-22-bm60-piano-flipbook/` (README there). Source idea: bookmark #60, article video 5, the serve flipbook with its "serve frame 46 / 79" counter. Sources: https://x.com/exploraX_/status/2116101264807235628 and https://x.com/i/article/2109578596520017920.

## Steps
1. Plan first. List the steps (for piano: each note, its key, the finger, the bar). Get a yes on the plan before building past a quick test.
2. Write one page that draws any frame from its index, as a pure function of that index. Give each step several frames (the sample uses 4 per note) so a key press eases down instead of jumping.
3. Put on every frame: a counter like `frame NN / 60`, the current step name (like `bar 2 · G · finger 5`), the lit key, and a finger cue.
4. Render every frame to PNG with headless Chrome, then build a contact sheet.
5. Build an offline viewer that shows one frame and steps it with a slider, prev/next buttons, arrow keys, Shift+arrows, Home/End and the scroll wheel. Clamp at the first and last frame. No network requests.
6. Record a scrub video of the viewer going forward, back, then forward again, at 16:9. If the viewer with its controls is taller than 16:9, scale the whole capture to fit and fill the side margins with the page's own background colour.
7. Make a making-of replay (8-20 s, vertical) of the frame being drawn stroke by stroke. End on the finished vertical drawing, not on a 16:9 band with empty space above and below.
8. Check at phone size (about 430 px wide): key letters, finger numbers and the counter must be readable. In the sample the key letters are 34 px and the strip finger numbers 22 px at 1280 wide.
9. Check that the lit key, note, finger and counter agree on every sampled frame, and that the scrub really goes forward, back, forward.
10. Show options, the playable clip, phone-size proof and the contact sheet. List known issues instead of fixing unasked ones.

## Known limits of the sample
- Small "C4"/"C5" marks, "BAR n" labels and "small number = finger" are still small at phone size.
- The fingering is the common beginner right-hand fingering, not checked against a printed score.
- No audio.

## Other uses
Japanese stroke order (one stroke per frame), recipe steps, assembly steps.
