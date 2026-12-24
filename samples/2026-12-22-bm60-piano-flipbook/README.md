# sample: scroll or slider flipbook, "how to play this piano part" (bookmark #60, idea 1, fixed version)

saved 2026-12-22 on jose's yes, 12:16 PM ET via MOMO: "put the fixed #60 samples in Athena's design library and save them as her skills"

sources:
- post https://x.com/exploraX_/status/2116101264807235628
- article https://x.com/i/article/2109578596520017920 (m0h, "How to Build a 3D Animated Website with Opus 5.5")
- reference copied: article video 5, the serve flipbook ("serve frame 46 / 79"): a frame counter, the viewer's input as the playhead, step names along the bottom.
- review: /workspace/reviews/bm60/REPORT.md (section 8, idea 1)

what it is: the opening of Beethoven's "Ode to Joy", right hand, 15 notes, as 60 frames drawn by a code page (frame.html, 4 frames per note). index.html is an offline viewer: slider, prev/next, arrow keys, Shift+arrows, Home/End and the scroll wheel step forward and back, with a "frame NN / 60" counter, the lit key, a finger cue and a note strip.

files:
- frame.html draws one frame from its index; frames/frame-01..60.png are the fixed 1280x720 frames
- index.html viewer; ode-to-joy-flipbook-scrub-16x9.mp4 (16.5 s, 1280x720) scrubs forward, back, forward
- making-of.mp4 (14 s, 720x1280) stroke-by-stroke replay
- contact-sheet.png, scrub-contact-sheet.png, phone-430.jpg, phone-430-viewer.jpg, making-of-contact.png, phone-430-making-of.jpg
- item1/2/3 before-after comparisons from the fix round
- fixes report: ../FIXES-REPORT.md

fixes in this version: bigger key letters and strip finger numbers (readable at 430 px); scrub video 16:9; making-of ending holds the finished vertical drawing.

known limits, not fixed: small "C4"/"C5" marks, "BAR n" labels and "small number = finger" at phone size; the making-of drawing still has the old small key letters; the making-of lost its ending caption; the fingering is the common beginner right-hand fingering, not checked against a printed score. no audio.
