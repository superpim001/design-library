# try-it: folio-spill
- reference: reelfolio "folio", public preview https://cdn.reelfolio.io/reelfolio-template-previews/folio-showreel-v2-720.mp4 (3 frames: /workspace/projects/motion/try-it/folio-spill/ref/ref3.png)
- built: a folder at the bottom, 12 demo tiles pop out and spring into a 3x4 grid, hold, then the folder drops away and the tiles fan into a left-scrolling marquee.
- WORKED. timing from motion-design-skill reference/timing-easing-tables.md: stagger row "Wave" 35 ms x 11 = 385 ms total (under its "total stagger MUST stay <500ms" rule); spring row "Standard" stiffness 300 damping 20 (mass 1, ~11% overshoot, slightly above the table's 5-10% "success" overshoot budget). spill starts 0.3 s, hold until 2.6 s, fan 0.8 s ease-in-out cubic, marquee 110 px/s, tiles scale to 1.6 in the row. frame-jump check ran: no jumps.
- didn't: in the marquee the tiles overlap a little (300 px spacing vs 288 px scaled tile plus a few degrees of rotation), so it looks crowded. the top and bottom of the frame are empty during the marquee. the ref is a real folder of screenshots on a light ground; mine is a flat dark folder.
- spent: ~6 tool calls, 6 s render.
- use when: any "a collection opens" moment (unlocking a pack, opening an album, onboarding picks, a portfolio reveal). one example: unlocking a lesson pack. spacing to 330 px first.
- files: /workspace/projects/motion/try-it/folio-spill/index.html · /workspace/projects/motion/try-it/folio-spill/out.mp4 · /workspace/projects/motion/try-it/folio-spill/contact-sheet.png · /workspace/projects/motion/try-it/folio-spill/phone.png
