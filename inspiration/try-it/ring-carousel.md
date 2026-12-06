# try-it: ring-carousel
- reference: reelfolio promo 3d ring, /home/box/shared/articles/2026-10-31-xbm-athena-2114964201852883432/media/VIDEO-NOTES.md line 15 ("a 3d ring (carousel) of images rotates on dark")
- built: 10 demo cards on a css 3d ring that makes one full turn in 6 s, front card larger, back cards fade.
- WORKED. perspective 1100px, ring rotateX(-8deg) rotateY(-360*easeInOutCubic(t/6)), each card rotateY(i*36deg) translateZ(300px), whole stage scale(.78) to fit 720 wide. front boost scale 1+0.14*max(0,cos a)^6, opacity 0.3+0.7*(cos a+1)/2. frame-jump check ran: no jumps.
- didn't: back cards show mirrored labels through the gaps (no backface-visibility:hidden on purpose, it reads as a ring); the ring sits in the middle third, so top and bottom of the frame are empty apart from one caption.
- spent: ~5 tool calls, 6 s render.
- use when: any home or showcase screen that picks one of ~6-12 items (products, albums, templates, profiles); drive the angle from swipe. one example: a "next song" spinner.
- files: /workspace/projects/motion/try-it/ring-carousel/index.html · /workspace/projects/motion/try-it/ring-carousel/out.mp4 · /workspace/projects/motion/try-it/ring-carousel/contact-sheet.png · /workspace/projects/motion/try-it/ring-carousel/phone.png
